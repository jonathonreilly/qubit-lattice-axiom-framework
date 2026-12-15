# Arithmetic tests on a Wilson transfer cut

**Outcome.** A band of order $n^3$ actual neutral states survives a two-error rank test at high accuracy. It also prevents an exact arithmetic collapse of the three Wilson sums in (P4). This gives a lower floor for the error and a rigorous rational approximation scheme. The floor vanishes exponentially in lattice units. The needed upper bound on the defect in physical units remains open.

The arithmetic starting points are OpenAI's December 11 manuscripts in the [December 12 release](https://github.com/openai/math/blob/main/history.md). I use the minor argument from [Arithmetic tensor geometry, §2](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L520) and test the two-point interpretation of the height inequality from [Adelic comparison for tensors and Hodge filtrations, §1](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L387-L452). No unverified transcendence conclusion enters. The new work below concerns one matrix cut and its arithmetic data. It does not establish or rule out a multi-point comparison.

## A band bounded away from both zero and one

Use the notation and hypotheses of the first campaign's [neutral plaquette note](../parts/seed.md). The Wilson spatial torus has side $n\ge4$, $\beta\ge1$, $N=\lfloor n/2\rfloor^3$. Work on excited neutral states in the vacuum representation $L^2(\pi)$. Write $P$ for the normalized physical transfer in this representation. The earlier proof gives real centered singleton functions $F_p=A_p-\mathbb E_\pi A_p$ with
$$
 \|F_p\|\le1,\qquad \|P^{-1/2}F_p\|\le C .
$$
For clarity, the inverse statement follows from (2)–(3) there. Including the constant subtraction,
$\|K^{-1/2}(F_p K u)\|\le C$. Therefore for every physical $v$,
$|\langle v,F_p\rangle_\pi|\le C\|K^{1/2}(u v)\|=C\|P^{1/2}v\|_\pi$.
The spectral theorem gives the claimed inverse domain and bound. These estimates use the original singleton, before any orthogonalization.

Let $F:\mathbb C^N\to L^2(\pi)$ have those columns. The three-slice conditional variance from the earlier note gives
$$
 F^*(1-P^2) F\ \ge\ I_N/4.                                       \tag{A1}
$$
Indeed $\|v\|^2-\|Pv\|^2$ for such a combination is its mean conditional variance on a slice given the preceding slice. Condition further on the following slice and all unselected links of the middle slice. The selected links are independent and the variances of the singleton tests are at least $1/4$. This proves (A1) by total variance without assuming that the tests themselves are uncorrelated.

Choose $0<l<u_0<1$ with $l C^2\le1/16$ and $1-u_0^2\le1/16$. Write $E$ for the spectral projection of $P$ on $[l,u_0]$. The trace of $F^*(1-P^2)(1-E)F$ is at most $N/8$, by summing the two preceding norm bounds over the columns on the low and high parts respectively. On $\ker(EF)$ this matrix is at least $I/4$ in quadratic form. Hence
$$
 \dim E\ge\operatorname{rank}(EF)\ge N/2 .                         \tag{A2}
$$
In particular there are order $n^3$ states in a fixed interval of strictly positive **lattice** energies. Their physical energies diverge under refinement.

## A Wilson consequence for the three ordinary sums

Let $n=4m$ and let $\rho_i$ be the full normalized physical transfer spectrum, including the vacuum. Write $x_i=\rho_i^m$, $M_j=\sum x_i^j$, $b=M_3/M_4$. The defect of (P4) with $H=M_2^2/M_4$ is
$$
 D=\frac{M_2}{M_4}\sum_i x_i^2(1-bx_i)^2 .
$$
For $b\ge2$ the vacuum alone gives $D\ge1$. Otherwise when $u_0^m\le1/4$, every level in (A2) gives at least $l^{2m}/4$. Consequently
$$
 D\ge\min\{1,N l^{2m}/8\}.                                       \tag{A3}
$$
This rules out a uniform superexponential decay of $D$ in the lattice side. It is compatible with the physical criterion. In particular the constant in (A3) is not a continuum lower bound.

## What a modular error can hide

Take any real finite matrix $B$ of operator norm at most one with at least $r$ singular values at least $\alpha>0$. For example, compress $P^t$ to an orthonormal basis of the band (A2), with $r=\lceil N/2\rceil$, $\alpha=l^t$. This basis is a theoretical test, with no assertion of arithmetic access to its coordinates. Suppose
$$
 B=Z+G+E',\quad Z\in 2^{-b_0}\mathbb Z,\quad G\in 2^q\mathbb Z
 \quad\text{entrywise},\qquad
 \|E'\|_F\le\epsilon\alpha\sqrt r,
$$
where $b_0\ge0,q\ge1$ are integers and $0\le\epsilon<1$. Then
$$
 \operatorname{rank} Z\ge
 (1-\epsilon^2)r\,
 \frac{q-\log_2(1+\epsilon\alpha/\sqrt{1-\epsilon^2})}{q+b_0}.     \tag{A4}
$$
To see this put $s=\operatorname{rank}(Z+G)$. On at least $r-s$ orthogonal directions in the indicated singular subspace the error acts as $B$, hence $s\ge(1-\epsilon^2)r$. A nonzero $s$-minor of $Z+G$ has absolute value at most $(1+\epsilon\alpha\sqrt{r/s})^s$ by the arithmetic-geometric mean of squared singular values. Here a square submatrix of $B$ has Frobenius norm at most $\sqrt s$. If $R=\operatorname{rank}Z\le s$, the same minor is a multiple of $2^{q(s-R)-b_0R}$ by row expansion. More than $R$ rows of $Z$ give zero. Comparison proves (A4), with the negative right side and $R>s$ cases automatic. This adapts the cited shared-index proof without assuming the Wilson cut equals an identity.

For powers of order $n$, the sufficient precision in this application is exponentially fine. In fact on this very band the zero matrix already approximates the transfer in operator norm to error $u_0^t$. Using this band to force a cost at fixed absolute error would be incorrect.

## Rational arithmetic on the original Wilson variables

Here is a separate construction requiring no spectral coordinates. Use one common approximation in $Z_j=Z(jm;n^3)$, $j=2,3,4$, and normalize every face by its value at the identity. Fix integer precision $s\ge1$, $P_{\max}=6n^4$, and set
$$
 d=\left\lceil 8(\beta+s+\log_2(2P_{\max}))\right\rceil,\quad B_0=2d+4.
$$
In $e^{\beta(\mathrm{tr} U/2-1)}$ truncate the Taylor series in $\mathrm{tr}U$ after degree $d$. Round each coefficient $e^{-\beta}(\beta/2)^j/j!$ down to a nonnegative multiple of $2^{-B_0}$. The relative error is at most
$$
 e^\beta 2^{-d}+ e^{2\beta}2^{d+1-B_0}\le 2^{-s-2}/P_{\max}.
$$
Indeed $j!\ge(j/e)^j$ and $d\ge2e\beta$ bound the tail, and $|\mathrm{tr} U|\le2$ bounds the rounding error. Thus the polynomial is positive pointwise. Its character coefficients are nonnegative by the tensor-power decomposition. Every log partition function changes by at most $2^{-s}$, and the two log combinations $\log H$ and $\log(Z_2 Z_4/Z_3^2)$ change by at most $3\cdot2^{-s}$ and $4\cdot2^{-s}$ respectively. This is an existence estimate at the tuned coupling. Exact selection of the displayed floors would require comparison access to that coupling. Nonnegative dyadics within twice the stated grid error work as well, with the spare factor two in the log estimate.

The rational approximations are explicitly height bounded. Set
$$
 L=\operatorname{lcm}(1,\ldots,3d+1),\qquad
 U=2^{6 B_0 n^3}L^{4 n^3}.
$$
Then $\widehat Z_j=A_j/U^{jm}$ for positive integers $A_j\le e^{2^{-s}}U^{jm}$. To check this, write an $SU(2)$ element with first row $(z,w)$ and second row $(-\bar w,\bar z)$. Monomial expansion has integer coefficients apart from the dyadics. Each link occurs with total degree at most $6d$. Its Haar integral vanishes unless both phase powers match. Since $|z|^2$ is uniform on $[0,1]$, surviving moments are
$$
 \int |z|^{2i}|w|^{2j}=\frac{1}{(i+j+1)\binom{i+j}i}.
$$
The denominator divides $L$ by [Bakir Farhi's identity](https://arxiv.org/abs/0906.2295), or directly by Legendre's formula. For each prime power $p^a$ the difference
$\lfloor(i+j+1)/p^a\rfloor-\lfloor i/p^a\rfloor-\lfloor j/p^a\rfloor$
is zero or one and vanishes above $i+j+1$. There are $4n^3$ links per layer. The logarithm of $\operatorname{lcm}(1,\ldots,k)$ is $O(k)$, since the quotient by the lcm through $\lceil k/2\rceil$ divides $\binom{k}{\lfloor k/2\rfloor}$ by the same prime-power argument. Thus the unreduced integers have $O(n^4(\beta+s+\log n))$ bits. This estimate controls storage of the final ratios. Direct monomial enumeration can take exponential work.

The comparison survives in the polynomial transfer. Form its symmetric transfer with square roots of the positive approximate spatial weights. Entrywise comparison of one step, including temporal gauge integration, bounds the absolute kernel difference by $O(2^{-s}/n)$ times the original kernel, since a step accounts for $6n^3$ face weights. The same relative operator norm bound holds by testing the original positive kernel on the absolute values of two unit vectors. Top eigenvalues therefore have the same relative bound, and normalized transfer operators differ in norm by $O(2^{-s}/n)$. Both preserve the neutral invariant sector. Eigenvalue comparison gives (A2) on $[l/2,(1+u_0)/2]$ for sufficiently large $n$, and hence (A3) with these weakened endpoints. The use of spatial square roots introduces no irrational factors in a closed word because adjacent half weights multiply back together.

In particular the exact integer
$$
 W=A_2 A_4-A_3^2
$$
is strictly positive at large $n$, and $\widehat D=A_2 W/A_4^2$. A proposal to force a zero determinant by making $W$ divisible by more than its archimedean size therefore fails on these actual approximants. If $2^q\mid W$, one gets $\widehat D\ge A_2 2^q/A_4^2$. This is the opposite direction to (P4).

### Absolute precision at polynomial bit length

Let $T$ be the exact symmetric one-step transfer with every face normalized to one at the identity and temporal gauges integrated. Its kernel is at most one. Its top eigenvalue satisfies
$$
 \lambda_T\ge\langle 1,T1\rangle\ge
 h=e^{-48n^3}\big(8\beta^{-3/2}/(3\pi^3)\big)^{7n^3}.
$$
Indeed restrict all $7n^3$ links of the two spatial slices and intervening temporal layer to class angle at most $1/\sqrt\beta$. The probability bound per link follows from $\sin\theta\ge 2\theta/\pi$ up to angle one. Each plaquette angle is at most $4/\sqrt\beta$ by the triangle inequality, so the normalized weight is at least $e^{-8}$, with $6n^3$ total face exponents including both spatial halves. Hence $M_2\le\|T\|_{\rm HS}^2/\lambda_T^2\le h^{-2}$ and $H\le h^{-4}$.

Write $x=\log(Z_2 Z_4/Z_3^2)\ge0$, so that $D=H(1-e^{-x})$. The same holds on the approximation by positivity of the transfer spectrum. Since $1-e^{-x}$ has derivative bounded by one on this range, the above log errors give
$$
 |\widehat D-D|\le H(e^{3\delta}-1+4\delta)\le12h^{-4}\delta,\qquad
 \delta=2^{-s}\le1/2.
$$
Thus $s=p+\lceil\log_2(12h^{-4})\rceil$ suffices for absolute error $2^{-p}$ using final integers of bit length $O(n^4(\beta+p+n^3(1+\log\beta)))$. The precision estimate requires neither a gap nor a thermal bound. It gives no efficient evaluation algorithm.

## What the two-point adelic comparison says

For a nonzero rational matrix $B$ at points distance $w>0$ apart, let $r$ be its rank. Use $\lambda>0$ for the parameter of the cited adelic theorem, $\mathcal H$ for its geometric functional, and $P_v$ for the local functionals. The two inequalities in part (3) of that theorem here follow just from the arithmetic-geometric mean, a power mean bound, and the product formula for a single minor.

Indeed write $w_\infty=w+\lambda/2$, $w_\ell=w$ at primes $\ell$. Let $a_{\infty,i}$ be the nonzero singular values and $a_{\ell,i}$ the $\ell$-adic absolute values of the nonzero Smith entries after clearing denominators and scaling back. The direct sum and scalar rules force
$$
 \mathcal H(B)=w\log r,\qquad
 P_v(B)=w_v\log\sum_{i=1}^r a_{v,i}^{\lambda/w_v}.
$$
The first identity follows by invertible changes of bases over $\mathbb Q$. At infinity orthogonal changes and their inverses have norm one. At finite places the unimodular changes and their inverses have norm at most one. Padding by zeros can be undone by coordinate projection. Thus every functional in the stated supports has these same values.

At infinity the power mean bound with exponent $\lambda/w_\infty<2$ gives $P_\infty\le\mathcal H+\lambda\log\|B\|_F$. At finite places the maximum entry norm equals $\max_i a_{\ell,i}$, giving the other local upper bounds. For any nonzero order-$r$ minor $\Delta$, one has $|\Delta|_v\le\prod_i a_{v,i}$ at every place by applying the same diagonalizations to the $r$th exterior power. Consequently
$$
 \sum_v(P_v(B)-\mathcal H(B))
 \ge \tfrac\lambda2\log r+
 \frac{\lambda}{r}\sum_v\log\prod_i a_{v,i}
 \ge \tfrac\lambda2\log r+
 \frac{\lambda}{r}\sum_v\log|\Delta|_v
 =\tfrac\lambda2\log r.
$$
The first inequality is the arithmetic-geometric mean. The sums have finite support. This strengthens the required nonnegative lower bound for every matrix, with equality in the displayed bound for identities. A Wilson application of these two inequalities on a single flattening still needs additional information about that matrix.

## A test of all finite places

There is a further obstruction to using just the finite-place data. For even $k\to\infty$ let $d=k^2$, lattice spacing $1/k$, and set
$$
 A_p=\begin{pmatrix}d^2&dp\\dp&d^2+p^2\end{pmatrix},
 \qquad p=1\ \text{or}\ k+1 .
$$
These are strictly entrywise positive, symmetric positive definite integer transfers. At **every** positive integer time $t$, both powers have Smith form $\operatorname{diag}(1,d^{4t})$. Indeed their determinants are $d^{4t}$, and modulo any prime dividing $d$ the bottom-right entry of the power is $p^{2t}\ne0$. Thus all finite-place elementary divisors agree, including all congruence ranks. By the preceding calculation every finite $P_\ell$ and the geometric functional $\mathcal H$ agree at every distance and parameter.

The eigenvalues are $d^2\exp(\pm2\operatorname{arsinh}(p/(2d)))$. The normalized physical excitation energies $4k\operatorname{arsinh}(p/(2d))$ tend to zero and two, respectively. With $m=d/4$, the second normalized eigenvalue at time $m$ tends to $e^{-1/2}$ and zero, respectively. Hence (P4)'s $D$ tends to a strictly positive constant in the first example and to zero in the second. Even the leading growth of logarithmic height agrees, since the archimedean Frobenius log norms are $2t\log d+O(t/k+1)$ and finite maximum norms are one. Exact real norms differ.

This tests a proposed inference from modular invariants, global rank and leading height alone. These two-state systems neither obey the Wilson action nor construct a continuum field theory. The example leaves open any argument using additional locality or subleading archimedean data. The first unproved step is still an upper bound on the absolute thermal defect at a matched physical length.
