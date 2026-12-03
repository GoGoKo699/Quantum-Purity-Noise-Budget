#!/usr/bin/env python3
"""Verify finite identities for the weighted collective purity test."""
from __future__ import annotations

import itertools
import math

import numpy as np

from verify_noise import haar_moment, local_depolarize


PAULIS = (
    np.eye(2, dtype=complex),
    np.array([[0, 1], [1, 0]], dtype=complex),
    np.array([[0, -1j], [1j, 0]], dtype=complex),
    np.diag([1, -1]).astype(complex),
)
LOCAL_SWAP = np.eye(4)[[0, 2, 1, 3]]
TOLERANCE = 2e-12


def tensor_product(factors) -> np.ndarray:
    product = np.ones((1, 1), dtype=complex)
    for factor in factors:
        product = np.kron(product, factor)
    return product


def pair_kernel(weights: list[float]) -> np.ndarray:
    qubits = len(weights)
    d = 2**qubits
    grouped = tensor_product(
        weight * LOCAL_SWAP + (1 - weight) * np.eye(4) / 2 for weight in weights
    )
    first_copy = list(range(0, 2 * qubits, 2))
    second_copy = list(range(1, 2 * qubits, 2))
    row_order = first_copy + second_copy
    order = row_order + [index + 2 * qubits for index in row_order]
    return grouped.reshape((2,) * (4 * qubits)).transpose(order).reshape(d * d, d * d)


def pauli_sum(vector: np.ndarray, local_weights: list[float]) -> float:
    terms = []
    for labels in itertools.product(range(4), repeat=len(local_weights)):
        observable = tensor_product(PAULIS[label] for label in labels)
        coefficient = np.vdot(vector, observable @ vector)
        weight = math.prod(value for value, label in zip(local_weights, labels) if label)
        terms.append(abs(coefficient) ** 2 * weight)
    return math.fsum(terms)


def averaged_centered_norm(weights: list[float]) -> float:
    qubits = len(weights)
    d = 2**qubits
    two_copy = local_depolarize(haar_moment(d, 2), weights * 2, 2 * qubits)
    swap_indices = np.arange(d * d).reshape(d, d).T.ravel()
    return float(two_copy[np.arange(d * d), swap_indices].sum()) - 1 / d


def run_checks() -> dict:
    rng = np.random.default_rng(20261203)
    cases = 0
    max_residual = 0.0
    centered_cases = 0
    overlap_cases = 0

    for qubits in range(1, 4):
        d = 2**qubits
        profiles = [
            [0.95] * qubits,
            list(np.linspace(0.62, 0.98, qubits)),
            list(np.linspace(0, 1, qubits)),
            [1.0] * qubits,
            [0.0] * qubits,
        ]
        for eta in profiles:
            weights = [retention**2 for retention in eta]
            collision = math.prod((1 + 3 * weight**2) / 4 for weight in weights)
            dual = [(1 - weight**2) / (1 + 3 * weight**2) for weight in weights]
            variance_weights = [
                2 * weight**2 * (1 - weight) / (1 + 3 * weight**2) for weight in weights
            ]
            kernel = pair_kernel(weights)
            assert abs(np.trace(kernel).real / d**2 - 1 / d) < TOLERANCE
            assert abs(np.trace(kernel @ kernel).real / d**2 - collision) < TOLERANCE
            expected_norm = (d**2 * collision - 1) / (d * (d + 1))
            residual = abs(averaged_centered_norm(weights) - expected_norm)
            assert residual < TOLERANCE
            max_residual = max(max_residual, residual)
            centered_cases += 1

            vectors = [
                np.eye(d, dtype=complex)[:, 0],
                (np.eye(d, dtype=complex)[:, 0] + 1j * np.eye(d, dtype=complex)[:, -1])
                / math.sqrt(2),
            ]
            for _ in range(2):
                vector = rng.normal(size=d) + 1j * rng.normal(size=d)
                vectors.append(vector / np.linalg.norm(vector))

            for vector in vectors:
                pure = np.outer(vector, vector.conj())
                received = local_depolarize(pure, eta, qubits)
                round_trip = local_depolarize(received, weights, qubits)
                two_copy = np.kron(received, received)
                mean = np.trace(two_copy @ kernel).real
                second_moment = np.trace(two_copy @ kernel @ kernel).real
                overlap = np.trace(received @ round_trip @ round_trip).real
                residuals = [
                    abs(mean - collision * pauli_sum(vector, dual)),
                    abs(mean - np.trace(received @ round_trip).real),
                    abs(second_moment - collision * pauli_sum(vector, variance_weights)),
                ]

                if qubits <= 2:
                    pair_12 = np.kron(kernel, np.eye(d))
                    pair_13 = pair_12.reshape((d,) * 6).transpose(0, 2, 1, 3, 5, 4)
                    pair_13 = pair_13.reshape((d**3, d**3))
                    actual = np.trace(np.kron(two_copy, received) @ pair_12 @ pair_13).real
                    residuals.append(abs(actual - overlap))
                    overlap_cases += 1

                assert max(residuals) < TOLERANCE
                assert mean >= collision - TOLERANCE
                assert second_moment <= mean + TOLERANCE
                assert overlap <= mean**1.5 + TOLERANCE
                max_residual = max(max_residual, *residuals)
                cases += 1

    return {
        "status": "passed",
        "pure_state_cases": cases,
        "direct_overlapping_pair_cases": overlap_cases,
        "haar_centered_norm_cases": centered_cases,
        "maximum_identity_residual": max_residual,
    }
