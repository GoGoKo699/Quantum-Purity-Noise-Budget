# Optimal collective copy complexity from a weighted SWAP measurement

Independent noise can make the purity signal exponentially small. The [logarithmic budget theorem](threshold.md) gives the polynomial-copy boundary for every heterogeneous profile. Here a weighted measurement on many copies determines the optimal copy scale when the signal remains a fixed factor above its null value. Both errors are bounded separately, uniformly over the fixed unknown pure source.

The [unital extension T3](unital_collective.md) treats axis-dependent calibrated local channels, including negative second-moment coefficients, while the present derivation remains specialized to depolarization.

## Model and statement

Use the [source interface](model.md). Write $`d=2^n`$, $`\tau=I/d`$, and $`\mathcal N=\bigotimes_j\mathcal D_{\eta_j}`$ with known retentions $`0\leq\eta_j\leq1`$. The learner receives independent applications of $`\mathcal N`$ to repeated copies of either $`\tau`$ or one arbitrary pure state $`\psi`$. Set

```math
t_j=\eta_j^2,\qquad
C_n=\prod_{j=1}^n\frac{1+3t_j^2}{4},\qquad
V_n=\frac{d^2 C_n-1}{d(d+1)}.
```

**Theorem T2.** Fix $`0\lt\delta\lt1/2`$. If $`C_n\geq 2/d`$, the minimum fixed maximum number of noisy copies for minimax error $`\delta`$ is $`\Theta_\delta(C_n^{-1/2})`$, with constants uniform over all such heterogeneous profiles. With at most $`b\geq2`$ copies held coherently at once and a quantum reset between blocks, a weighted test uses

```math
O_\delta\big(C_n^{-1/2}+(bC_n)^{-1}\big)
```

copies. For every profile with $`V_n\gt0`$, the lower bound alone holds in the form $`\Omega_\delta(V_n^{-1/2})`$.

The weighted observable and the centered Haar-moment converse originate in [Collective Purity Advantage](../references/RELATED_WORK.md#collective-purity-advantage). Its achievability averages over a Haar source at homogeneous noise. The proof here bounds the weighted observable's variance for **every** pure state using Pauli duality, allowing site-dependent rates and a single minimax threshold.

## A uniform mean from Pauli duality

Let $`\mathcal P_n=\{I,X,Y,Z\}^{\otimes n}`$, and define $`a_P=\mathrm{Tr}(\psi P)`$. For a vector $`u`$, write $`u_P=\prod_{j:P_j\ne I}u_j`$ and $`Z(u)=\sum_{P\in\mathcal P_n}a_P^2 u_P`$. For $`P,Q\in\mathcal P_n`$, let $`s(P,Q)\in\{-1,1\}`$ be the sign in $`PQP=s(P,Q)Q`$. The Pauli expansion of a rank-one projector shows

```math
a_P^2=\mathrm{Tr}(\psi P\psi P)
=\frac{1}{d}\sum_{Q\in\mathcal P_n}s(P,Q)a_Q^2.
```

In the weighted sum over $`P`$, a local identity factor in $`Q`$ gives $`1+3u_j`$. A nonidentity factor gives $`1-u_j`$, since one nonidentity Pauli commutes and two anticommute. This yields the pure-state [MacWilliams identity](../references/RELATED_WORK.md#shor-laflamme)

```math
Z(u)=\prod_{j=1}^n\frac{1+3u_j}{2}\,Z(u^\perp),
\qquad u^\perp_j=\frac{1-u_j}{1+3u_j}.
```

On two received copies, let $`F_j`$ swap the qubits at site $`j`$ across the copies and measure the weighted kernel

```math
h=\bigotimes_{j=1}^n\left(t_j F_j+\frac{1-t_j}{2}I\right)
=\frac1d\sum_{P\in\mathcal P_n}t_P P\otimes P.
```

For $`\rho=\mathcal N(\psi)`$ set $`\mu=\mathrm{Tr}(h\rho^{\otimes 2})`$. The received Pauli coefficients are $`\eta_P a_P`$. With componentwise squaring and $`v_j=(1-t_j^2)/(1+3t_j^2)`$, the mean becomes

```math
\mu=\frac{Z(t^2)}d=C_n Z(v)\geq C_n.
```

The last inequality uses $`v_j\geq0`$ and the identity term of $`Z`$. Under the null the mean is $`\mu_0=1/d`$. The gap is uniform over entangled and product inputs alike.

## A uniform variance bound

Squaring the local factor of $`h`$ gives an identity coefficient $`(1+3t_j^2)/4`$ and coefficient $`t_j(1-t_j)/2`$ on the sum of the three nonidentity terms $`P_j\otimes P_j`$. Therefore

```math
\mathrm{Tr}(h^2\rho^{\otimes2})=C_n Z(q),
\qquad
q_j=\frac{2t_j^2(1-t_j)}{1+3t_j^2}.
```

For $`0\leq t_j\leq1`$, the inequality $`2t_j^2\leq1+t_j`$ gives $`0\leq q_j\leq v_j`$. The nonnegative coefficients of $`Z`$ imply $`C_n Z(q)\leq\mu`$. Under the null the second moment is exactly $`C_n`$.

For two pair terms sharing a copy, let $`\mathcal K=\mathcal N^2`$. Partial trace gives $`\mathrm{Tr}_2[h(I\otimes\rho)]=\mathcal K(\rho)`$. Both orderings of $`h_{12}h_{13}`$ then have the real expectation $`\mathrm{Tr}[\rho\,\mathcal K(\rho)^2]`$. The eigenvalues of $`\mathcal K`$ in the Pauli basis lie in $`[0,1]`$, so

```math
\mathrm{Tr}[\mathcal K(\rho)^2]\leq
\mathrm{Tr}[\rho\,\mathcal K(\rho)]=\mu.
```

Positivity and the operator norm thus give $`\mathrm{Tr}[\rho\,\mathcal K(\rho)^2]\leq\mu^{3/2}`$. This covariance vanishes after subtracting $`\mu_0^2`$ under $`H_0`$ because $`\mathcal K(\tau)=\tau`$.

Measure the Hermitian observable $`U_L=\binom L2^{-1}\sum_{a\lt b}h_{ab}`$ on $`L\geq 2`$ copies. This is one joint spectral measurement on overlapping pairs, a degree-two [quantum U-statistic](../references/RELATED_WORK.md#quantum-ustatistics). Its first two moments follow by expanding the observable square. Disjoint pairs are independent under each fixed source, and a pair shares one copy with $`2(L-2)`$ other pairs. The resulting bounds are

```math
\begin{aligned}
\mathrm{Var}_0(U_L)&=\frac{2(C_n-d^{-2})}{L(L-1)},\\
\mathrm{Var}_\psi(U_L)&\leq
\frac{2\mu}{L(L-1)}+\frac{4(L-2)\mu^{3/2}}{L(L-1)}.
\end{aligned}
```

## One decision rule at every coherent block size

Take the decision threshold $`3C_n/4`$. Under the null the threshold is at least $`C_n/4`$ above the mean, and under any pure source it is at least $`\mu/4`$ below the mean. For one block of $`L`$ copies the preceding variance bound and Chebyshev's inequality give error bounds

```math
\Pr_0(\text{pure})\leq\frac{32}{L(L-1)C_n},
\qquad
\sup_\psi\Pr_\psi(\text{mixed})\leq
\frac{32}{L(L-1)C_n}+\frac{64}{L\sqrt{C_n}}.
```

Holding $`L=O_\delta(C_n^{-1/2})`$ copies gives the unrestricted upper bound. To cap coherent memory at $`b`$ copies, use $`L=\min\{b,\max(2,\lceil C_n^{-1/2}\rceil)\}`$ and average the outcomes from $`r`$ independent blocks. Conditional on each fixed source the acquisition noise and measurement outcomes are independent across blocks. Dividing both variance bounds by $`r`$ gives error $`\delta`$ with

```math
r=\left\lceil\frac{1}{\delta}\left[
\frac{32}{L(L-1)C_n}+\frac{64}{L\sqrt{C_n}}
\right]\right\rceil.
```

Counting all $`rL`$ acquired copies proves the claimed bound. At $`L=2`$, local Bell measurements resolve every $`F_j`$ and hence $`h`$, using $`O(n)`$ gates per pair. For $`L\gt2`$, the spectral measurement uses $`Ln`$ input qubits per block in the ideal collective measurement model. The kernel factorizes into weighted local swaps, and the [companion measurement-resource construction](https://github.com/GoGoKo699/Collective-Purity-Advantage/blob/05730a0509b3f83e544b2709fa9fe685339e011d/science/measurement_resources.md) describes the homogeneous implementation. Here the resource theorem is about acquired copies and coherent input block size. It does not bound wall-clock time or establish a gate-count advantage.

## Converse from centered Haar moments

For $`\phi`$ Haar pure, define $`D_\phi=\mathcal K(\phi)-I/d`$. Each nonidentity Pauli has $`\mathbb E_\phi a_P^2=1/(d+1)`$ by the two-copy Haar identity. Pauli orthogonality gives

```math
\mathbb E_\phi\|D_\phi\|_2^2
=\frac{1}{d(d+1)}\sum_{P\ne I}t_P^2=V_n,
```

where $`\|\cdot\|_2`$ is the Hilbert–Schmidt norm. For a number $`0\lt\varepsilon\lt1`$, condition the prior on the set $`G`$ of pure states with $`\|D_\phi\|_2\leq\sqrt{V_n/\varepsilon}`$. Markov's inequality gives its Haar mass $`p\geq1-\varepsilon`$.

For fixed $`\phi\in G`$ and unconditioned Haar $`\psi`$, put $`z=d\mathrm{Tr}(\psi D_\phi)`$. The permutation-cycle expansion of the Haar moment gives $`\mathbb E z^k=k!d^k h_k/(d)_k`$, where $`(d)_k=d(d+1)\cdots(d+k-1)`$ and $`h_k`$ is the coefficient of $`s^k`$ in

```math
\exp\left(\sum_{\ell\geq2}\frac{\mathrm{Tr}(D_\phi^\ell)}{\ell}s^\ell\right).
```

There is no linear term because $`\mathrm{Tr}D_\phi=0`$. Taking absolute coefficient bounds and using $`|\mathrm{Tr}(D_\phi^\ell)|\leq\|D_\phi\|_2^\ell`$ for $`\ell\geq2`$ gives

```math
\mathbb E_\psi e^{mz}\leq
\exp\left(\sum_{\ell\geq2}\frac{x^\ell}{\ell}\right)
=\frac{e^{-x}}{1-x},\qquad
x=m\sqrt{V_n/\varepsilon}\lt1.
```

For all pure $`\psi,\phi`$, the kernel $`1+z=d\mathrm{Tr}[\psi\mathcal K(\phi)]`$ is nonnegative. The all-copy collision identity from the [channel bound](channel_bound.md#2-exact-collision-identity) is valid for any prior, including the restricted prior on $`G`$. If $`M_m`$ is its noisy $`m`$-copy mixture, then

```math
1+\chi^2_{1/2}(M_m\|\tau^{\otimes m})
=\mathbb E_{\psi,\phi\mid G}(1+z)^m
\leq\frac{1}{p}\frac{e^{-x}}{1-x}.
```

For each conditional $`\phi`$, one factor of $`1/p`$ comes from enlarging the inner integral to all $`\psi`$ and using $`(1+z)^m\leq e^{mz}`$. The outer $`\phi`$ integral remains a probability average.

Choose $`\varepsilon`$ and a fixed positive upper bound on $`x`$ small enough that half the square root of the resulting collision bound on $`\chi^2_{1/2}`$ is below $`1-2\delta`$. The [trace-distance bound](channel_bound.md#theorem-c1-finite-moment-and-copy-bounds) then rules out any test with each error at most $`\delta`$, since such a test distinguishes the null from the mixture with probability gap at least $`1-2\delta`$. This proves the stated lower bound for $`V_n\gt0`$. On the upper-bound regime $`V_n\leq C_n`$, so the lower and upper scales match. If $`V_n=0`$, all retentions vanish and the acquisition output is always $`\tau`$.

## Consequences and boundaries

- For any sequence with $`B_n=\sum_j(1-\eta_j^2)=o(n)`$, the product bound $`C_n\geq4^{-2B_n}`$ eventually gives $`C_n\geq2/d`$. If also $`B_n\to\infty`$ and $`\sum_j(1-\eta_j^2)^2=o(B_n)`$, then $`\log M_n(\delta)=(3/4+o(1))B_n`$ with natural logarithms. This follows by expanding $`-\frac{1}{2}\log C_n=\frac34 B_n+O(\sum_j(1-\eta_j^2)^2)`$.
- For fixed homogeneous retention $`\eta\gt3^{-1/4}`$, the optimal collective copy complexity is $`\Theta_\delta([2/\sqrt{1+3\eta^4}]^n)`$. When moreover $`(1+3\eta^4)/4\geq2^{-1/2}`$, the [Cotler–Gong–Kannan adaptive two-copy lower bound](../references/RELATED_WORK.md#cgk2026) is $`\Omega(C_n^{-1})`$. The $`b=2`$ construction matches it at fixed error. This compares two coherent-memory models for exactly the same unencoded, noisy source and does not assert matching lower bounds for intermediate block sizes.
- The all-profile theorem [T1](threshold.md#theorem-t1-polynomial-learnability-if-and-only-if-the-budget-is-logarithmic) and its simpler known-budget testing procedure remain applicable. T2 uses the individual rates to choose a weighted measurement and its threshold. Stronger noise with $`C_n\lt2/d`$ can require a different argument or make the hypotheses overlap. The companion's homogeneous Haar-average law is a distinct guarantee in that region.
