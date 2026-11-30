# An occupation margin controls the Markov length

Exponential covariance locality and strict positivity on each finite region already hold in the [instability example](instability-theorem.md). The missing condition is a uniform distance between the one-particle occupation spectrum and the entropy singularities at zero and one. For a fermionic Gaussian state with that margin, the conditional mutual information (CMI) decays exponentially across any separating buffer. A solvable local preparation shows that the largest possible decay length grows as the inverse square root of the margin.

## The covariance-margin theorem

Consider a number-conserving fermionic Gaussian state on a metric graph with finitely many modes per site. Mode indices inherit their site distances $`d(i,j)`$. Write $`C`$ for its Hermitian one-particle covariance and assume

```math
\begin{gathered}
\delta I\leq C\leq(1-\delta)I,\qquad 0<\delta<\tfrac12,\\
J_0=\sup_i\sum_j|C_{ij}|e^{\mu d(i,j)}<\infty,\qquad
J_2=\sup_i\sum_j|C_{ij}|d(i,j)^2e^{\mu d(i,j)}<\infty
\end{gathered}
```

for some $`\mu>0`$. The inequalities apply on the full one-particle space, or uniformly on finite systems. Infinite-volume entropies below are those of finite CAR restrictions. Let $`A,B,C_{\mathrm r}`$ be pairwise disjoint finite regions, $`r=d(A,C_{\mathrm r})>0`$, and $`N_X`$ the number of modes in $`X`$. Set

```math
\eta=\min\{\mu,\sqrt{\delta/J_2}\},
```

with $`\eta=\mu`$ if $`J_2=0`$. Then

```math
\boxed{
I(A:C_{\mathrm r}\mid B)
\le
\frac{16(J_0+1/2)^2}{\delta}
\bigl[1+\log(1/\delta)\bigr]\,
\min\{N_A,N_{C_{\mathrm r}}\}\,e^{-2\eta r}.
}
```

The same inequality holds for disconnected regions. The prefactor is independent of the number of modes in $`B`$. Every finite marginal may be faithful even when no positive $`\delta`$ exists. The theorem instead assumes a uniform gap for the one-particle covariance. At fixed locality constants it gives a Markov length bounded by $`O(\delta^{-1/2})`$.

### From entropy to a resolvent between the endpoints

For $`t>0`$, let $`D_t(H)=H+tI`$. The elementary identity

```math
h(x)=-x\log x-(1-x)\log(1-x)
=\int_0^\infty
\left[\log(1+x/t)+\log(1+(1-x)/t)-\log(1+1/t)\right]dt
```

holds on $`[0,1]`$. On its interior, differentiating the right side gives $`\log((1-x)/x)`$. Its value at $`x=0`$ is zero. The scalar integral is convergent at both endpoints. Apply it to the eigenvalues of each finite covariance compression. Terms proportional to region size cancel in the CMI. Thus CMI is a sum of two integrals of log-determinant differences, one for $`H=C`$ and one for $`H=I-C`$. In each integral, the difference at $`t`$ is

```math
\log
\frac{\det D_t(H)_{AB}\,\det D_t(H)_{BC_{\mathrm r}}}
{\det D_t(H)_B\,\det D_t(H)_{ABC_{\mathrm r}}}.
```

A determinant of an empty compression is one. For $`R=[D_t(H)_{ABC_{\mathrm r}}]^{-1}`$, Jacobi's complementary-minor identity makes this expression

```math
\log\frac{\det R_A\,\det R_{C_{\mathrm r}}}{\det R_{AC_{\mathrm r}}}
=-\log\det(I-Y^\dagger Y),
\qquad
Y=R_{C_{\mathrm r}}^{-1/2}R_{C_{\mathrm r},A}R_A^{-1/2}.
```

The off-diagonal resolvent block is the only term connecting the endpoints. The matrix obtained by normalizing $`R_{AC_{\mathrm r}}`$ by its two diagonal blocks is bounded below by $`\kappa I`$, where $`\kappa=(t+\delta)/(t+1-\delta)`$. This follows from $`R\geq (t+1-\delta)^{-1}I`$ and $`R_A,R_{C_{\mathrm r}}\leq(t+\delta)^{-1}I`$. The eigenvalues on each nonzero singular-vector pair of $`Y`$ are $`1\pm s(Y)`$. Consequently $`1-s(Y)^2\geq\kappa`$, and

```math
-\log\det(I-Y^\dagger Y)
\leq [1+\log(1/\kappa)]\,\min\{N_A,N_{C_{\mathrm r}}\}\,\|Y\|^2 .
```

Indeed the secant slope of $`-\log(1-u)`$ on $`0\leq u\leq1-\kappa`$ is bounded by $`1+\log(1/\kappa)`$. This comparison also shows that each log-determinant integrand is nonnegative.

### Exponential resolvent decay with a square-root rate

Use the diagonal weight $`W_{ii}=e^{\eta d(i,A)}`$ on the finite region $`ABC_{\mathrm r}`$. The Hermitian part of $`W D_t(H) W^{-1}`$ differs from $`D_t(H)`$ by multiplying its $`ij`$ entry by

```math
\cosh\bigl(\eta[d(i,A)-d(j,A)]\bigr)-1 .
```

The distance to $`A`$ is 1-Lipschitz. Together with $`\cosh x-1\leq x^2e^{|x|}/2`$, this bounds the absolute row and column sums of the difference by $`\eta^2 J_2/2`$. Its operator norm obeys the same bound. In particular,

```math
\mathrm{Re}\bigl(W D_t(H) W^{-1}\bigr)\geq(t+\delta/2)I,
\qquad
\|W R W^{-1}\|\leq (t+\delta/2)^{-1}.
```

This use of the Hermitian part yields a quadratic loss in $`\eta`$. The remaining resolvent factor needed for an integrable bound at large $`t`$ follows from

```math
R=\frac{1}{t+1/2}\bigl[I+R(I/2-H)\bigr].
```

The block from $`A`$ to $`C_{\mathrm r}`$ of the identity vanishes, $`W`$ equals one on $`A`$, and $`W\geq e^{\eta r}I`$ on $`C_{\mathrm r}`$. The weighted norm of $`I/2-H`$ is at most $`J_0+1/2`$ by the row and column sum bound. Also $`\|R_X^{-1/2}\|\leq\sqrt{t+1-\delta}`$ for either endpoint. Hence

```math
\|Y\|\leq
\frac{2(J_0+1/2)e^{-\eta r}}{t+\delta/2}.
```

Insert this bound into both integrals, use $`\log(1/\kappa)\leq\log(1/\delta)`$, and integrate $`(t+\delta/2)^{-2}`$ to obtain the theorem. Every estimate is uniform in the enclosing volume because it is proved directly on finite compressions of the same covariance. The fermionic entropy conventions for disconnected regions are those in [Locality and CMI](locality-and-cmi.md#fermionic-entropy-conventions).

## What local Gaussian noise preserves

A number-conserving Gaussian channel acts as $`C\mapsto XCX^\dagger+Y`$, with $`0\leq Y\leq I-XX^\dagger`$. The two positive operators $`C'`$ and $`I-C'`$ each dominate $`\delta XX^\dagger`$. A circuit of $`D`$ local layers whose one-particle factors have smallest singular value at least $`\nu>0`$ therefore preserves a margin of at least $`\delta\nu^{2D}`$. In the unital case $`Y=(I-XX^\dagger)/2`$, it preserves the original $`\delta`$ even without a lower singular-value bound. Indeed $`C'-I/2=X(C-I/2)X^\dagger`$ and $`\|X\|\leq1`$. A finite number of layers of bounded range also preserves exponential locality of the covariance.

In particular, the [correlated finite-temperature SSH input](interpretation.md#a-finite-temperature-comparison-in-the-same-model) retains the margin $`\delta_\beta=[1+e^{\beta(m+1)}]^{-1}`$ under the same circuit that generates algebraic CMI from its zero-temperature input. Its covariance locality can be chosen uniformly as $`\beta`$ grows. On a sufficiently small fixed complex strip around real momentum, the analytic continuation of the positive band energy has real part bounded away from zero. The band projectors are analytic there, and the two Fermi factors are uniformly bounded for $`\beta\geq0`$ on a smaller closed strip. The finite-range noise multiplier preserves this bound. Thus the theorem gives a length upper bound of order $`e^{\beta(m+1)/2}`$ for fixed SSH and noise parameters. The exact low-temperature length of this particular output is open here.

## An exact cutoff in a locally preparable family

A different one-dimensional Gaussian state gives the sharp margin dependence, with one mode per site and

```math
C_\delta=\delta I+bL_{\mathbb Z},
\qquad b=(1-2\delta)/4,\qquad
(L_{\mathbb Z})_{ij}=2\mathbf{1}_{i=j}-\mathbf{1}_{|i-j|=1}.
```

Take $`0\leq\delta<1/2`$. The covariance has diagonal $`1/2`$, nearest-neighbor entries $`-b`$, and occupation spectrum $`[\delta,1-\delta]`$. To prepare it, use two modes per site, one for each adjacent bond. On each bond prepare one fermion in the antisymmetric combination of its two assigned modes. Mix the left and right modes at each site on a balanced beam splitter and keep the symmetric output. The retained covariance is $`C_0`$. A final local beam splitter with a fresh maximally mixed environment mode attenuates the occupied-mode deviation from $`1/2`$ by $`1-2\delta`$, giving $`C_\delta`$. These fixed-depth steps use nearest-neighbor or on-site operations and discard only the unused modes. The one-particle range and the locality constants stay bounded at $`\delta=0`$.

Use the same five-block geometry as in the [instability theorem](instability-theorem.md). The center is $`A`$, its two neighbors form $`B`$, and the outer blocks form $`C_{\mathrm r}`$. Each block has length $`L`$. For this nearest-neighbor covariance, disconnected interval components separated by a missing site have block-diagonal compressions. Writing $`S_n`$ for one interval's entropy, the CMI is

```math
I_L(\delta)=S_{3L}+2S_{2L}-2S_L-S_{5L}.
```

For the $`n`$-site compression of $`C_\delta+tI`$, the determinant satisfies the two-step Dirichlet recurrence with characteristic roots $`b e^{\pm\lambda(t)}`$,

```math
\lambda(t)=\mathrm{arcosh}\!\bigl(1+(t+\delta)/(2b)\bigr),\qquad
D_n(t)=b^n e^{n\lambda(t)}
\frac{1-e^{-2(n+1)\lambda(t)}}{1-e^{-2\lambda(t)}} .
```

This follows from $`D_0=1`$, $`D_1=t+1/2`$ and $`D_n=(t+1/2)D_{n-1}-b^2D_{n-2}`$. Staggered signs conjugate $`C_\delta`$ to $`I-C_\delta`$ on the line. The two entropy integrals are therefore identical. The terms constant and linear in $`n`$ drop out. Define $`f(x)=\log(1-e^{-2x})`$ and

```math
G_L(x)=f((3+1/L)x)+2f((2+1/L)x)
        -2f((1+1/L)x)-f((5+1/L)x).
```

The resulting exact integral is

```math
I_L(\delta)=\frac{4b}{L}
  \int_{L\lambda(0)}^\infty \sinh(x/L)G_L(x)\,dx .
```

For $`x>0`$, its positivity is termwise in the logarithmic series. The term at index $`k\geq1`$ contains $`u=e^{-2kx}`$ and the factor $`2-2u-u^2+u^4=(1-u)^2(u^2+2u+2)`$. At fixed $`\delta>0`$, $`\lambda_0=\lambda(0)>0`$, so the integrand in the variable $`\lambda=x/L`$ has $`G_L(L\lambda)=2e^{-2(L+1)\lambda}[1+O(e^{-2L\lambda_0})]`$ uniformly on $`[\lambda_0,\infty)`$. Integrating this leading term gives

```math
I_L(\delta)\sim
\frac{4b\sinh\lambda_0}{L+1}\,e^{-2(L+1)\lambda_0}.
```

The exact exponential rate in this geometry is $`2\lambda_0`$ per unit buffer length. Since $`\lambda_0\sim\sqrt{\delta/b}`$ at small positive $`\delta`$, this rules out a uniformly shorter order of decay length for the theorem's class, even allowing polynomial size prefactors. For this covariance the weighted Hermitian-part bound can also be used with the exact norm loss $`2b(\cosh\eta-1)`$, which is strictly smaller than $`\delta`$ for every $`\eta<\lambda_0`$. Thus the infimum over admissible decay lengths of this family is $`1/(2\lambda_0)`$.

In the joint limit $`L\to\infty`$ and $`L\sqrt{\delta/b}\to s\geq0`$, $`b\to b_0=1/4`$ and

```math
L^2 I_L(\delta)\ \longrightarrow\
\mathcal F(s)=4b_0\int_s^\infty x
  \left[f(3x)+2f(2x)-2f(x)-f(5x)\right]\,dx .
```

Here $`L\sinh(x/L)\leq xe^x`$ and $`0\leq G_L(x)\leq-2f(x)`$, giving an integrable majorant even at $`s=0`$. Expanding $`f`$ in its logarithmic series gives $`\mathcal F(0)=b_0\zeta(3)\,643/450`$. At large $`s`$, the leading term of the bracket is $`2e^{-2x}`$, so $`\mathcal F(s)\sim4b_0(s+1/2)e^{-2s}`$. The geometry factor at $`s=0`$ agrees with the instability theorem's five-block geometry. Its coefficient is that of $`C_\delta`$, a different state from the noisy SSH construction.

## Relation to earlier results

[Newsom and Levin](../references/README.md#nl) establish the dark-mode instability and exponential recovery when the occupation edge is lifted in their scalar example. [Negari et al.](../references/README.md#negari-gaussian) give a general $`O(r^{-1})`$ CMI estimate from exponential mutual-information clustering for fixed endpoint shapes. The covariance-margin theorem adds a sufficient, quantitative condition for exponential CMI and the local tridiagonal family identifies its optimal length dependence. Exponential inverse decay for banded positive matrices is classical [matrix analysis](../references/README.md#demko). The step here is the entropy reduction to endpoint blocks of the compressed resolvents, with constants uniform over the buffer.

The result concerns the stated fermionic Gaussian framework. The comparison with finite-temperature SSH input uses its exact Gaussian covariance, and the bound on its length does not determine the corresponding length of a generic interacting thermal state.
