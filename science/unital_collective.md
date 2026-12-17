# Anisotropic unital-qubit acquisition: a uniform minimax purity-testing rate

## Scope and theorem

The [depolarizing theorem T2](minimax_collective.md) supplies the pair-sum variance method and centered Haar converse. The following result extends T2 to general independent calibrated local unital qubit channels while preserving the [fixed unknown repeated-source promise](model.md) and protected arbitrary collective receiver. It neither grants noiseless source access nor assumes source-side encoding.

Let the acquisition channel be a tensor product of independent, calibrated, unital qubit CPTP maps. For each site its real Bloch map has a signed singular value decomposition by proper rotations, so there are known unitary conjugations before and after a Pauli-diagonal channel with signed Bloch eigenvalues $`\lambda_{j,i}`$, $`i=X,Y,Z`$. The input conjugation maps the pure-state promise bijectively and leaves the mixed null invariant; the output conjugation can be inverted by the receiver using the calibration. Thus it suffices to analyze the diagonal channels. Complete positivity is preserved by the unitary changes of basis. The Choi matrix of a trace-preserving unital Pauli-diagonal map is Bell diagonal; its four probabilities are proportional to $`1+\lambda_X+\lambda_Y+\lambda_Z`$ and the three expressions retaining one plus sign and reversing the other two. Their nonnegativity guarantees the physical Pauli mixture used below. Set

```math
t_{j,i}=\lambda_{j,i}^2,\qquad
 C_j=\frac{1+\sum_{i=X,Y,Z}t_{j,i}^2}{4},\qquad
 C=\prod_j C_j,\qquad d=2^n.
```

**Theorem T3.** For fixed per-hypothesis error $`0\lt \delta\lt 1/2`$, if $`C\ge 2/d`$ the minimax noisy-copy count is $`\Theta_\delta(C^{-1/2})`$, uniformly in the channel profile. A receiver holding at most $`b\ge 2`$ copies at once with a quantum reset between blocks achieves $`O_\delta(C^{-1/2}+1/(bC))`$. In the original basis it first applies each known local output-unitary inverse; at two copies it then measures local Bell outcomes. Ideal local gate costs are linear in the input size per pair, not a rate for learning the channel calibration. The receiver is not claimed to attain a matching intermediate-memory lower bound. In fact for any profile with $`V=(d^2 C-1)/(d(d+1))\gt 0`$ the arbitrary-collective lower bound is $`\Omega_\delta(V^{-1/2})`$. At $`V=0`$ the acquisition channel always outputs $`I/d`$ and the task is impossible.

Polynomial worst-case copy complexity along a sequence is equivalent to

```math
\sum_{j=1}^n\sum_{i=X,Y,Z}(1-\lambda_{j,i}^2)=O(\log n).
```

This statement does not require $`C\ge 2/d`$ as an assumption: polynomial scaling places the noise sequence in that regime eventually. Larger noise profiles can have exactly overlapping hypotheses; no all-profile minimax upper bound or classification of identifiability is asserted. Nonunital noise, correlated sites/copies, unknown or drifting filters, noisy downstream measurement and calibration cost are outside this model.

## Constructive upper bound

Let $`a_P=\operatorname{Tr}(\psi P)`$ be the Pauli coefficients of the rotated fixed pure state. Allow a separate weight for each nonidentity local Pauli axis, and identity weight one. If $`w=(w_{j,i})`$, write $`w_P=\prod_j w_{j,P_j}`$, and $`Z(w)=\sum_P a_P^2w_P`$. The pure-projector Pauli identity is

```math
a_P^2=\operatorname{Tr}(\psi P\psi P)=d^{-1}\sum_Q s(P,Q)a_Q^2,
```

where $`s`$ is the Pauli commutation sign. Thus for local $`w_{j,i}=t_{j,i}^2`$,

```math
d^{-1}Z(t^2)=C Z(v),
 \qquad
 v_{j,i}=\frac{1+t_{j,i}^2-t_{j,k}^2-t_{j,\ell}^2}
 {1+t_{j,X}^2+t_{j,Y}^2+t_{j,Z}^2},
 \quad \{i,k,\ell\}=\{X,Y,Z\}.
```

Here $`v_{j,i}\ge0`$ because $`t_{j,i}^2=\lambda_{j,i}^4`$ are the Pauli eigenvalues of a fourth power of a Pauli channel. Its four Pauli-error probabilities are nonnegative, including the numerator of each $`v_{j,i}`$ divided by four.

On two received copies let the local kernel be

```math
h_j=\frac12(I+\sum_i t_{j,i}\,\sigma_i\otimes\sigma_i),
 \qquad h=\bigotimes_j h_j.
```

For $`\rho=\mathcal N(\psi)`$, the mean is $`\mu=\operatorname{Tr}[h\rho^{\otimes2}]=d^{-1}Z(t^2)=CZ(v)\ge C`$. Under the mixed null $`\mu_0=1/d`$. All local terms of $`h_j`$ commute and the simultaneous eigenbasis is the Bell basis, so the two-copy kernel can be measured by local Bell measurements with a classical product of signed weighted outcomes. The per-axis calibration weights differ from the isotropic partial-SWAP kernel, but still require no additional coherent input registers.

For the second moment, products of distinct axes obey $`(\sigma_i\otimes\sigma_i)(\sigma_k\otimes\sigma_k)=-\sigma_\ell\otimes\sigma_\ell`$. Squaring $`h_j`$ therefore gives the identity coefficient $`C_j`$ and coefficient $`(t_{j,i}-t_{j,k}t_{j,\ell})/2`$ on axis $`i`$. Contracting against the received state supplies the second-moment formula

```math
\operatorname{Tr}(h^2\rho^{\otimes2})=CZ(q),\qquad
 q_{j,i}=\frac{2t_{j,i}(t_{j,i}-t_{j,k}t_{j,\ell})}
 {1+t_{j,X}^2+t_{j,Y}^2+t_{j,Z}^2}.
```

Importantly, anisotropy can make a $`q_{j,i}`$ negative; a proof that presumes positivity of these coefficients is invalid.

### New local inequality

Every Pauli CPTP channel is a mixture of Pauli conjugations. Accordingly the squared eigenvalues $`a=t_{j,i},b=t_{j,k},c=t_{j,\ell}`$ are the three Fourier moments of the double-composition Pauli-error law, since composition convolves the probabilities. They are nonnegative; $`b+c\le 1+a`$ and the Gram determinant $`1-a^2-b^2-c^2+2abc`$ is nonnegative. For the latter, choose characters with product the third character: the Gram matrix of the constant and two character functions is

```math
\begin{pmatrix}1&a&b\\ a&1&c\\ b&c&1\end{pmatrix}\succeq0 .
```

If $`a\ge bc`$, this determinant gives

```math
2a(a-bc)\le 1+a^2-b^2-c^2 .
```

If $`a\lt bc`$, maximize the convex quadratic $`b^2+c^2+2abc`$ for fixed $`0\le a\le1`$ on $`0\le b,c\le 1`$, $`b+c\le1+a`$. The vertices $`(0,0),(1,0),(0,1),(1,a),(a,1)`$ give maximum $`1+3a^2`$. Thus

```math
2a(bc-a)\le 1+a^2-b^2-c^2.
```

Together,

```math
|q_{j,i}|\le v_{j,i}
```

for every physical channel, including singular and signed eigenvalue cases. For every Pauli string the absolute value of its product of $`q`$ weights is bounded by the corresponding product of $`v`$ weights, and every $`a_P^2\ge0`$. Hence $`CZ(q)\le CZ(|q|)\le CZ(v)=\mu`$. Under the null the second moment is exactly $`C`$.

### Overlaps and finite-copy decision

In the rotated diagonal model let $`\mathcal K=\mathcal N^2`$ have Pauli eigenvalues $`t_P`$. Then $`\operatorname{Tr}_2[h(I\otimes\rho)]=\mathcal K(\rho)`$. Both overlapping pair orderings have expectation $`\operatorname{Tr}[\rho\mathcal K(\rho)^2]`$. Writing $`\rho_P=\operatorname{Tr}(\rho P)`$, one has $`\sum_P t_P^2\rho_P^2\le\sum_P t_P\rho_P^2`$, and hence $`\operatorname{Tr}\mathcal K(\rho)^2\le\mu`$. Positivity gives the useful overlap bound directly: $`\mathcal K(\rho)^2\preceq\|\mathcal K(\rho)\|_\infty\mathcal K(\rho)`$, so the overlapping expectation is at most $`\mu^{3/2}`$. Under the null this covariance is zero after subtracting $`\mu_0^2`$.

For $`L\ge 2`$, measure the pair-sum Hermitian observable $`U_L=\binom L2^{-1}\sum_{a\lt b}h_{ab}`$. Following the existing T2 proof, two terms with disjoint copy supports have expectation equal to the product of their means. Each pair overlaps $`2(L-2)`$ other pairs. Therefore

```math
\operatorname{Var}_0(U_L)=\frac{2(C-d^{-2})}{L(L-1)}, \qquad
 \operatorname{Var}_\psi(U_L)\le
 \frac{2\mu}{L(L-1)}+\frac{4(L-2)\mu^{3/2}}{L(L-1)}.
```

When $`C\ge2/d`$, threshold $`3C/4`$ is at least $`C/4`$ above the null mean and at least $`\mu/4`$ below each alternative mean. The same Chebyshev calculation as T2 gives two error bounds $`32/[L(L-1)C]`$ and $`32/[L(L-1)C]+64/(L\sqrt C)`$. Thus $`L=O_\delta(C^{-1/2})`$ copies suffice. For the block limit use $`L=\min\{b,\max(2,\lceil C^{-1/2}\rceil)\}`$, average outcomes from independent blocks, and apply these same variance bounds divided by the number of blocks. The resulting copy bound is $`O_\delta(C^{-1/2}+1/(bC))`$. For $`L\gt 2`$, the spectral measurement is ideal collective processing rather than a claimed low-gate-count circuit. Storage is $`Ln`$ for the copies; gate count, wall time and calibration precision are separate costs.

## Converse

The existing T2 centered-Haar argument uses only self-adjoint $`\mathcal K=\mathcal N^2`$ with eigenvalues $`t_P\in[0,1]`$ in the diagonal model, nonnegative collision kernel $`d\operatorname{Tr}[\psi\mathcal K(\phi)]`$, and the centered radius

```math
\mathbb E_\phi\|\mathcal K(\phi)-I/d\|_2^2
 =\frac{1}{d(d+1)}\sum_{P\ne I}t_P^2=V.
```

Indeed, the equality follows from the two-copy Haar identity $`\mathbb E a_P^2=1/(d+1)`$ on nonidentity Pauli strings. To see the claim directly, let $`G`$ be the set on which $`D_\phi=\mathcal K(\phi)-I/d`$ has Hilbert--Schmidt norm at most $`\sqrt{V/\epsilon}`$; Haar mass $`p\ge1-\epsilon`$. For $`\phi\in G`$ and independent Haar $`\psi`$, put $`z=d\operatorname{Tr}(\psi D_\phi)`$. The permutation-cycle expansion gives

```math
\mathbb E_\psi z^k = \frac{k!d^k}{(d)_k}h_k,
```

where $`h_k`$ is the coefficient of $`s^k`$ in $`\exp[\sum_{\ell\ge2}\operatorname{Tr}(D_\phi^\ell)s^\ell/\ell]`$, since $`\operatorname{Tr}D_\phi=0`$. For $`x=m\sqrt{V/\epsilon}\lt 1`$, absolute coefficient bounds $`|\operatorname{Tr}D_\phi^\ell|\le\|D_\phi\|_2^\ell`$ imply $`\mathbb E e^{mz}\le e^{-x}/(1-x)`$. The noisy $`m`$-copy average $`M_m`$ over the conditioned prior on $`G`$ has collision quantity relative to $`\tau^{\otimes m}=(I/d)^{\otimes m}`$

```math
1+\chi^2(M_m\Vert\tau^{\otimes m})
 =\mathbb E_{\psi,\phi\mid G}(1+z)^m\le p^{-1}e^{-x}/(1-x).
```

Here $`1+z\ge0`$ by positivity; enlarging just the inner integral to the full Haar prior yields the single factor $`1/p`$. For any fixed $`\delta\lt 1/2`$, taking $`\epsilon`$ then $`x`$ sufficiently small makes the half-trace distance at most $`\frac12\sqrt{\chi^2}`$ strictly below $`1-2\delta`$. The mixed null and average alternative then cannot be distinguished at the required worst-case error. This forces $`m=\Omega_\delta(V^{-1/2})`$, with constants independent of the channels and $`n`$. For $`C\ge2/d`$, $`V\le C`$ gives the matching lower bound. If $`V=0`$, all nonidentity Pauli coefficients of the output vanish.

For each site $`C_j\in[1/4,1]`$, and with $`B_j=\sum_i(1-t_{j,i})`$,

```math
1-C_j=\frac14\sum_i(1-t_{j,i}^2)\in[B_j/4,B_j/2],\qquad 1-C_j\le -\log C_j\le4(1-C_j).
```

Summing gives $`-\log C`$ between constant multiples of $`\sum_jB_j`$. If this sum is $`O(\log n)`$, then $`C\ge n^{-O(1)}`$, eventually exceeds $`2/d`$, and the attaining construction has polynomial copy complexity. Conversely polynomial worst-case copy complexity implies $`V\ge n^{-O(1)}`$ by the lower bound (or is impossible at $`V=0`$). Since $`V\le C`$, this implies $`C\ge n^{-O(1)}`$, hence the stated logarithmic noise-budget condition.

## Matched average gate fidelity can conceal exponentially different copy budgets

A concrete calibrated pair at every site is (i) dephasing with Bloch eigenvalues $`(3/4,3/4,1)`$ and (ii) depolarization with $`(5/6,5/6,5/6)`$. Both Pauli channels are CPTP and have average gate fidelity relative to identity $`(3+\sum_i\lambda_i)/6=11/12`$. But their per-site collision factors are respectively

```math
c_{\rm deph}=\frac{337}{512},\qquad
 c_{\rm dep}=\frac{1057}{1728},
```

with $`1/2\lt c_{\rm dep}\lt c_{\rm deph}\lt 1`$. For enough sites both $`c^n\ge2/2^n`$. At fixed error their optimal sample complexity ratio (depolarization divided by dephasing) is $`\Theta_\delta((c_{\rm deph}/c_{\rm dep})^{n/2})`$. This reflects a consequence of the directional noise spectrum at *matched* average fidelity, rather than a comparison between a stronger and weaker mean noise strength. Both copy counts are exponential; it is not a quantum-vs-classical or gate-complexity advantage. More generally the equal mean eigenvalue of these positive diagonal channel profiles does not determine the fourth-power sum.

## Source comparison

The pair-sum observable and centered Haar argument originate in the homogeneous Haar-average companion [Collective Purity Advantage](../references/RELATED_WORK.md#collective-purity-advantage), and T2 already obtains their worst-case depolarizing form. The new step here is the signed anisotropic coefficient inequality from complete positivity. The [source comparison](../references/RELATED_WORK.md#unital-extension) separates this extension from established adaptive two-copy lower bounds and the inherited Pauli, symmetry and U-statistic methods. The [finite checks](../verification/README.md) test rational channel examples including negative coefficients and direct overlap identities; the theorem is established by the proof rather than by the finite enumeration.
