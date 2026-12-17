# Quantum Purity Noise Budget

**A weighted collective measurement attains the optimal worst-case purity-testing rate for calibrated independent local unital qubit noise when its signal stays above the maximally mixed background.**

An unknown $`n`$-qubit source is promised to produce either one fixed pure state or the maximally mixed state. Each copy passes through a known tensor product of independent unital qubit channels before the learner receives it. The learner may then retain every copy and perform arbitrary noiseless quantum processing.

Let $`\lambda_{j,i}`$ for $`i=X,Y,Z`$ denote the signed Bloch singular values of the calibrated map at site $`j`$ (diagonalized by local unitary rotations). For $`d=2^n`$ define the collision factor

```math
C=\prod_{j=1}^n\frac{1+\lambda_{j,X}^4+\lambda_{j,Y}^4+\lambda_{j,Z}^4}{4}.
```

If $`C\geq 2/d`$, the [unital minimax theorem](science/unital_collective.md) gives optimal worst-case noisy-copy count $`\Theta_\delta(C^{-1/2})`$ at fixed error $`0\lt\delta\lt1/2`$. A calibrated noise-weighted pair comparison and collective spectral measurement achieve this guarantee uniformly over every pure source. With $`b\geq2`$ copies per coherent block, the test uses $`O_\delta(C^{-1/2}+1/(bC))`$ copies.

Along any sequence of these local unital channels, polynomial-copy learnability is equivalent to

```math
\sum_{j=1}^n\sum_{i=X,Y,Z}(1-\lambda_{j,i}^2)=O(\log n).
```

For depolarization all three values at site $`j`$ equal its retention $`\eta_j`$: the [depolarizing minimax theorem](science/minimax_collective.md) is the specialization $`C=C_n=\prod_j(1+3\eta_j^4)/4`$, and its sharper adaptive-pair comparison is available in its stated homogeneous regime.

**Equal average fidelity can conceal exponentially different copy counts.** Consider per-site dephasing with Bloch spectrum $`(3/4,3/4,1)`$ and depolarization with spectrum $`(5/6,5/6,5/6)`$. Both have average gate fidelity $`11/12`$ relative to the identity, but the factors in $`C`$ are respectively $`337/512`$ and $`1057/1728`$. Both exceed $`1/2`$, so the rate theorem gives an [exponential ratio of optimal copy costs](science/unital_collective.md#matched-average-gate-fidelity-can-conceal-exponentially-different-copy-budgets) between the channels despite their identical average fidelity.

## The logarithmic budget

For the depolarizing specialization, with site-dependent retention parameters $`0\le\eta_{n,i}\le1`$, define

```math
\begin{aligned}
\mathcal N_n&=\bigotimes_{i=1}^{n}\mathcal D_{\eta_{n,i}},\\
\mathcal D_\eta(X)&=\eta X+(1-\eta)\mathrm{Tr}(X)I/2,\\
B_n&=\sum_{i=1}^{n}(1-\eta_{n,i}^{2}).
\end{aligned}
```

At any fixed error tolerance $`0\lt \delta\lt 1/2`$, the worst-case copy complexity satisfies

```math
\boxed{
\text{Polynomial-copy learnability}
\quad\Longleftrightarrow\quad
B_n=O(\log n).
}
```

Equivalently, the expected number of locally replaced sites per copy in the channel's replacement realization, $`\Lambda_n=\sum_i(1-\eta_{n,i})`$, must be $`O(\log n)`$, because $`\Lambda_n\le B_n\le2\Lambda_n`$. In the homogeneous case this is $`n(1-\eta_n)=O(\log n)`$.

## Results

| Result | Content | Proof |
|---|---|---|
| **Collective channel converse** | A finite-copy bound for every acquisition channel through its Petz round trip, allowing arbitrary joint measurements of all received copies | [Channel bound, C1](science/channel_bound.md) |
| **Constructive test** | A uniform output-purity floor for every pure input, resolved by two-copy SWAP measurements with an explicit error bound | [Constructive test, U1](science/constructive_test.md) |
| **Logarithmic noise threshold** | A necessary and sufficient criterion for polynomial copy complexity under heterogeneous local depolarization, with a polynomial-gate sufficient procedure | [Threshold, T1](science/threshold.md) |
| **Optimal depolarizing rate** | Matching minimax copy bounds at $`C_n\geq 2/d`$ and a tested weighted measurement for any coherent block size | [Optimal rate, T2](science/minimax_collective.md) |
| **Calibrated unital rate** | Matching minimax rate and logarithmic noise threshold for arbitrary site-dependent unital qubit channels; signed variance control and matched-fidelity exponential separation | [Unital rate, T3](science/unital_collective.md) |

For depolarization, the lower bound gives exponential sample cost for any fixed nonzero local noise rate on a positive fraction of sites. A logarithmic total budget remains learnable, even if a logarithmic number of sites are completely depolarized. The positive procedure uses two $`n`$-qubit registers and $`O(n)`$ gates per pair test.

For subextensive budgets $`B_n=o(n)`$, the collision-factor condition eventually holds, so T2 gives the optimal rate even when some sites are completely depolarized. For fixed homogeneous retention with $`(1+3\eta^4)/4\geq 2^{-1/2}`$, the optimal adaptive two-copy cost is $`\Theta_\delta(C_n^{-1})`$, compared with $`\Theta_\delta(C_n^{-1/2})`$ with unrestricted collective measurements. Some larger noise profiles make the two source promises overlap exactly.

## Read the science

Start with the [source model and precise claims](science/model.md). The [channel bound](science/channel_bound.md) proves the unrestricted converse; the [constructive test](science/constructive_test.md) establishes the achievable purity signal; the [threshold theorem](science/threshold.md) combines them. [Worked channels](science/examples.md) show nonunital outputs, partial traces and exact failures of identifiability. The [resource interpretation](science/interpretation.md) explains what unlimited downstream computation can and cannot change.

| To inspect | Read |
|---|---|
| Source access, error criterion and asymptotic quantifiers | [Operational model](science/model.md) |
| Haar moments, Petz normalization and the all-copy bound | [Channel converse](science/channel_bound.md) |
| Output-purity floor, concentration and Bell measurement implementation | [Constructive test](science/constructive_test.md) |
| Unequal noise rates, logarithmic threshold and extensive-noise limits | [Noise budget](science/threshold.md) |
| Weighted pair swaps, Pauli duality and the matching depolarizing copy bounds | [Optimal collective rate](science/minimax_collective.md) |
| Calibrated unital channels, directional weights and physical positivity | [Unital collective rate](science/unital_collective.md) |
| Identity, replacement, partial trace, amplitude damping and dephasing | [Examples](science/examples.md) |
| Memory, gates, source preparation and changed access models | [Interpretation](science/interpretation.md) |
| Inherited ingredients and closest existing results | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |
| Finite reproduction and its limits | [Verification](verification/README.md) |

[The LLM reading guide](llms.txt) maps questions to their authoritative scientific files.

## Study the project

The educational anchor is John Watrous, *The Theory of Quantum Information* (2018). The [source-to-project bridge](learning/WATROUS_BRIDGE.md) selects the relevant sections, translates the notation and explains how state discrimination and Haar moments lead into the channel converse and the constructive test. The bridge supplies the project-specific steps without requiring the whole book as a prerequisite.

The [30-milestone map](learning/MILESTONES.md) follows the scientific dependencies in two phases. **Twelve background milestones** build from states and channels to the clean collective testing problem. **Eighteen narrative milestones** connect the noise-normalization argument, the attainable purity signal, the logarithmic threshold, the optimal weighted test and its unital-qubit extension. Each milestone states a central question, an understanding target, dependencies, a conceptual connection and precise source pointers.

## Relation to established results

The pure-versus-maximally-mixed learning problem, Haar moment identities, Petz recovery and SWAP purity estimation are established ingredients. Closest precedents include [noisy adaptive two-copy learning](references/RELATED_WORK.md#cgk2026), [arbitrary-memory bounds for entanglement-breaking noise](references/RELATED_WORK.md#bhalerao2026), and [collective indistinguishability of reduced Haar states](references/RELATED_WORK.md#bansal2025).

[Collective Purity Advantage](references/RELATED_WORK.md#collective-purity-advantage) introduced the weighted observable and centered Haar-radius argument for the homogeneous Haar-average problem. Here pure-state Pauli duality controls the observable for each fixed pure source; the unital extension uses complete positivity to control signed anisotropic second-moment coefficients. The [source-by-source comparison](references/RELATED_WORK.md) records the common proof ingredients and the difference in guarantees.

## Reproduce the finite checks

From the repository root, using Python 3.12:

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

The suite directly constructs finite Haar moments and noisy density matrices. The existing suite checks 48 local-depolarization moment cases, 84 purity-floor cases, 25 amplitude-damping cases and 5 model-boundary examples. The weighted collective verifier adds 60 pure-state cases, including 40 explicit overlapping-pair calculations, and 15 centered Haar norm checks. The unital verifier checks 8,775 rational local coefficient inequalities (including 1,164 negative-coefficient cases) and 64 pure-state matrix cases with 56 explicit overlap checks. The matrix calculations use double-precision arithmetic with explicit tolerances; the local coefficient tests use exact rational arithmetic. Universal and asymptotic statements are established by the written proofs.

## Scope

The same unknown pure state is repeated, and noise instances are independent across copies. The channel acts before learner access; perfect processing afterward is already allowed. Source encoding before noise, environment records, protected source families or correlated noise change the problem. Haar averaging supplies the hard prior for the converse. The depolarizing pair SWAP threshold test can use an adequate budget bound. The anisotropic weighted measurement needs the local channel calibration, including output axes. No minimax upper bound is claimed for the general unital family when its collision factor lies below $`2/d`$; some such profiles are unidentifiable. Nonunital channels remain covered by the separately scoped general converse, not by T3.

An exponential quantum sample lower bound does not determine the best quantum-to-classical sample-complexity ratio. The result concerns a specific quantum-data source promise and its acquisition cost.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
