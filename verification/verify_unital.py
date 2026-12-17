#!/usr/bin/env python3
"""Exact coefficient inequalities and finite matrix checks for directional purity testing."""
import itertools
from fractions import Fraction
import numpy as np

paulis = np.array([np.eye(2), [[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]], complex)
rng = np.random.default_rng(20261217)
tol = 5e-11

def diag_lam(p):
    return np.array([1, p[0]+p[1]-p[2]-p[3],
                        p[0]-p[1]+p[2]-p[3],
                        p[0]-p[1]-p[2]+p[3]])

def local_params(lam):
    t = lam**2
    den = sum(t*t)
    v = np.ones(4)
    q = np.ones(4)
    for i in range(1,4):
        k,l = sorted(set(range(1,4))-{i})
        v[i] = (1+t[i]**2-t[k]**2-t[l]**2)/den
        q[i] = 2*t[i]*(t[i]-t[k]*t[l])/den
    return t, den/4, v, q

def exact_grid(N):
    total = negative = 0
    for a in range(N+1):
      for b in range(N-a+1):
        for c in range(N-a-b+1):
          p = [Fraction(z,N) for z in [a,b,c,N-a-b-c]]
          ls = [p[0]+p[i]-sum(p[k] for k in range(1,4) if k != i) for i in range(1,4)]
          ts = [l*l for l in ls]
          for i,x in enumerate(ts):
            y,z = [t for j,t in enumerate(ts) if i != j]
            v = 1+x*x-y*y-z*z
            q = 2*x*(x-y*z)
            assert v >= abs(q), (p,i,v,q)
            negative += (q<0)
            total += 1
    assert negative
    return total,negative

def product(mats):
    out=np.array([[1]],complex)
    for m in mats:
        out=np.kron(out,m)
    return out

def trace(a):
    v = np.trace(a)
    assert abs(v.imag)<tol
    return v.real

def matrix_checks(n, ntrials):
    d=2**n
    indices=list(itertools.product(range(4),repeat=n))
    P=np.array([product(paulis[list(idx)]) for idx in indices])
    for trial in range(ntrials):
        probs=rng.dirichlet(np.ones(4),n)
        if trial == 0:
            probs[0]=[.525,.025,.225,.225] # λ=(.1,.5,.5); t_i<t_j t_k, negative q_i
        if trial == 1:
            probs[0]=[.125,0,0,.875] # signed Pauli eigenvalues
        lams=np.array([diag_lam(p) for p in probs])
        params=[local_params(lam) for lam in lams]
        ts=np.array([p[0] for p in params])
        C=float(np.prod([p[1] for p in params]))
        vs=np.array([p[2] for p in params])
        qs=np.array([p[3] for p in params])
        L=np.array([np.prod([lams[j,i] for j,i in enumerate(idx)]) for idx in indices])
        T=L**2
        V=np.array([np.prod([vs[j,i] for j,i in enumerate(idx)]) for idx in indices])
        Q=np.array([np.prod([qs[j,i] for j,i in enumerate(idx)]) for idx in indices])
        ket=rng.normal(size=d)+1j*rng.normal(size=d); ket/=np.linalg.norm(ket)
        psi=np.outer(ket,ket.conj())
        a=np.array([trace(psi@p) for p in P])
        rho=np.einsum('i,ijk->jk',L*a,P)/d
        # Independently apply the mixture of all physical Pauli strings.
        direct=np.zeros_like(psi)
        for idx,p in zip(indices,P):
            weight=np.prod([probs[j,i] for j,i in enumerate(idx)])
            direct+=weight*(p@psi@p)
        assert np.allclose(rho,direct,rtol=0,atol=tol)
        rho=direct
        pair=np.kron(rho,rho)
        h=sum(t*np.kron(p,p) for t,p in zip(T,P))/d
        mu=trace(h@pair)
        second=trace(h@h@pair)
        assert np.isclose(mu,C*(a*a)@V,atol=tol)
        assert np.isclose(second,C*(a*a)@Q,atol=tol)
        assert mu+tol>=C and second<=mu+tol
        assert np.isclose(trace(h)/d**2,1/d,atol=tol)
        assert np.isclose(trace(h@h)/d**2,C,atol=tol)
        K_rho=np.einsum('i,ijk->jk',T*L*a,P)/d
        ov=trace(rho@K_rho@K_rho)
        assert ov<=mu**1.5+tol
        if n<=2:
            triple=np.kron(pair,rho)
            h12=np.kron(h,np.eye(d))
            h13=sum(t*product([p,np.eye(d),p]) for t,p in zip(T,P))/d
            assert np.isclose(trace(h12@h13@triple),ov,atol=tol)
            assert np.isclose(trace(h13@h12@triple),ov,atol=tol)
    return ntrials

def run_checks():
    total,negative=exact_grid(24)
    trials=sum(matrix_checks(n,ntrials) for n,ntrials in [(1,32),(2,24),(3,8)])
    c_deph=Fraction(337,512)
    c_dep=Fraction(3171,5184)
    assert (1+Fraction(3,4)**4)/2==c_deph
    assert (1+3*Fraction(5,6)**4)/4==c_dep
    assert Fraction(1,2)<c_dep<c_deph
    assert (3+1+2*Fraction(3,4))/6==(3+3*Fraction(5,6))/6==Fraction(11,12)
    return {'exact_local_inequalities': total, 'negative_q_cases': negative,
            'pure_state_matrix_cases': trials, 'explicit_3copy_overlaps': 56,
            'matched_fidelity': '11/12', 'dephasing_factor': str(c_deph),
            'depolarizing_factor': str(c_dep)}


if __name__=='__main__':
    import json
    print(json.dumps(run_checks(),indent=2))
    print('PASS: unital anisotropic minimax variance checks')
