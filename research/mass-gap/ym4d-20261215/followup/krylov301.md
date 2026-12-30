# BK301. Linear thermal pin count for a fixed Wilson loss margin

30 December 2026 UTC. Working argument on [IP292 §1](pins292.md) and the actual slab interpretation of [KS292 §1](slabs292.md). [Exact finite controls](krylov301.py). Same-family work. No independent review.

## 1. One list and one generalized eigenproblem

Use ordinary pure isotropic four-dimensional Wilson SU(2), probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, $0<\beta<\infty$. Take finite periodic spatial side $s\ge4$ and the transfer $T$ on invariant rows with both spatial half weights and integrated time links. Put $R=T/\|T\|$, with eigenvalues $1=\rho_0>\rho_1=\rho\ge\rho_2\ge\cdots\ge0$ counted with multiplicity. This uses the positive semidefinite Wilson crossing and the simple positive finite-volume vacuum. Write $Z_B=\operatorname{Tr}R^B$.

Take $B\ge2$ even, $H\ge Z_B$, $0<\eta<1$, integers $r\ge12H/\eta$, $d\ge1$. Draw $r$ independent rows $X_a$ from $T^B(x,x)\,dx/\operatorname{Tr}T^B$, one row per independent ordinary circle. For $0\le k,l\le d+1$ and $1\le a,b\le r$ use
$$
 G_{ak,bl}=T^{B(1+k+l)}(X_a,X_b),\qquad
 D_{ak,bl}=T^{B(1+k+l)+1}(X_a,X_b).
$$
Let $q$ be the second eigenvalue divided by the first of $G^{-1/2}DG^{-1/2}$ on Gram support, padding with zero if necessary. This is the same ratio for the compression of $R$ to the block Krylov space
$$
 \mathcal V=\operatorname{span}\{T^{B/2+kB}(\cdot,X_a):0\le k\le d+1,\ 1\le a\le r\}.
$$
Indeed $G$ is the Gram and $D$ inserts one $T$ between the same columns. The common scalar $\|T\|$ cancels. The largest slab has $B(2d+3)+1$ steps. There are $O(r^2(d+1))$ distinct pinned integrals. No independent draws are obtained by applying more powers to a pin. Exact draws, exact integration and exact matrix operations are assumed, without a stability estimate.

Set $e\ge0$ by
$$
 e^2=\frac{3H}{\eta r}\le\frac14,\qquad
 \Delta=\frac{e^2}{(1-e)^2 B(2d+1)^2}.
$$
With probability at least $1-\eta$, **simultaneously** at all integer $M\ge B$,
$$
 \boxed{\quad
 \left|\min(1-q^M,1/2)-\min(1-\rho^M,1/2)\right|
 \le\frac{M\Delta}{1-\Delta}.
 \quad}                                                            \tag{1}
$$
If $\rho^B\ge1/2$ one may omit both clips, even for $1\le M<B$.

## 2. Two directions before taking powers

Write $v_x=R^{B/2}(\cdot,x)/\sqrt{R^B(x,x)}$ and $A=(Z_B/r)\sum_a |v_{X_a}\rangle\langle v_{X_a}|$. Gluing gives unit columns and $EA=R^B$. For fixed orthonormal eigenvectors $\phi_i$ at the first two levels and each $\rho_i>0$, independence gives
$$
 E\|A\phi_i/\rho_i^B-\phi_i\|^2=(Z_B/\rho_i^B-1)/r .
$$
Indeed a single unit column projector squares to itself, so the second moment of $Z_B|v_x\rangle\langle v_x|\phi_i$ is $Z_B\rho_i^B$. Use both directions if $\rho^B\ge1/2$, just the first otherwise. By Markov the sum of the selected squared errors is at most $e^2$ except on probability at most $\eta$. These are proof directions only. No overlap of an externally prescribed probe with the second eigenvector enters.

For each selected $i$ let $E_i$ project onto the first $i+1$ vectors. Map each unit combination $u$ of them linearly to $w$ by replacing each $\phi_j$ by $A\phi_j/\rho_j^B$. Then $\|E_i w\|\ge1-e$ and $\|(1-E_i)w\|\le e$. Apply to $w$ the polynomial $F$ evaluated at $R^B/\rho_i^B$, where
$$
 F(x)=x\,U_{2d}(\sqrt x)/(2d+1).
$$
Here $U_n$ is Chebyshev of the second kind. This is a polynomial of degree $d+1$ since $U_{2d}$ is even. The result lies in $\mathcal V$ regardless of the unknown normalization or eigenvalue. For $x\ge1$ one has $F(x)\ge1$ by $U_{2d}(\cosh t)=\sinh((2d+1)t)/\sinh t$ with the limit at zero. For $0\le x\le1$,
$$
 (1-x^{1/B}) F(x)^2\le\frac1{B(2d+1)^2}.                            \tag{2}
$$
Indeed $(1-x)U_{2d}(\sqrt x)^2\le1$ by the sine formula. For $y=x^{1/B}$ each summand of $1+y+\cdots+y^{B-1}$ is at least $x^2$. This is where the extra factor $x$ pays for measuring a one-step deficit at spacing $B$.

The filtered combination retains norm at least $1-e$ in $E_i$. Its Rayleigh numerator for $\rho_i I-R$ there is nonpositive. On the remaining spectrum apply (2) with $x=(\rho_j/\rho_i)^B$, giving total numerator at most $\rho_i e^2/[B(2d+1)^2]$. The linear image has dimension $i+1$. Thus the Ritz levels $\theta_i$ for $R$ satisfy
$$
                (1-\Delta)\rho_i\le\theta_i\le\rho_i
$$
by min-max for the selected levels. The upper holds for all levels. If both were selected, $\rho(1-\Delta)\le q\le\rho/(1-\Delta)$. Powers on $[0,1]$ are $M$-Lipschitz. If only the vacuum was selected, $q\le\rho/(1-\Delta)$ still holds, and $\rho^M<1/2$ for $M\ge B$. Only an upward error in the ratio can then affect the clipped reading. This proves (1) without a spectral separation between the second and third levels.

## 3. Why the pin count cannot be reduced in general

Use the positive-transfer construction in [DT300 §3](det300.md). Fix integer $K\to\infty$, $n=K^3$, $\kappa=K^{-4}$ and masses $p=(a,a,b,\ldots,b)$ with $a=1/K$, $b=(1-2a)/(n-2)$. Put
$$
 A_*=(1-\kappa)\operatorname{diag}p+\kappa|\sqrt p\rangle\langle\sqrt p|,
 \qquad T=A_*^{1/B}.
$$
The root has strictly positive entries by the rank-one inverse and fractional-power integral of DT300. The period-$B$ row masses are $p$, and $Z_B=1/\|A_*\|\sim K$ by the norm perturbation at most $2\kappa$. The difference of the first two coordinate vectors has eigenvalue $(1-\kappa)a$ for $A_*$. Thus $\rho^B\to1$.

For $r=o(K)$ the probability of missing both heavy coordinates is at least $1-2r/K\to1$. On that event all the columns are symmetric in the first two coordinates, even if more powers are supplied. On this symmetric space the operator $A_*$ has at most three distinct levels. It preserves the plane of the two group constants and acts by $(1-\kappa)b$ on the light differences. A polynomial in $A_*$ of degree at most two isolates its simple Perron level from any sampled column, since that column has positive Perron overlap. The space in §1 contains that image for $d\ge1$. Every other symmetric level is at most $b+2\kappa$ by min-max on the symmetric restriction. Hence $q^B\le(b+2\kappa)/[(1-\kappa)a]=O(K^{-2})$. The clipped error at $M=B$ tends to $1/2$. This is a lower for this common pin span on positive transfers. It does not assert a Wilson sampling lower or a limitation on all uses of the pinned kernel.

## 4. Consequence, sources and decision

At fixed confidence take $r=\lceil12H/\eta\rceil$, even $B\sim M/\log M$, $d\sim(\log M)^{3/4}$. The error is $O((\log M)^{-1/2})$, the maximum slab width $O(M/(\log M)^{1/4})$. For $M/m\to A>0$, $\beta_m\asymp\log m$, even $s\ge2M$, one can take $\log H=C s^3\log(1+\beta) B^{-p}$ under the even-cube estimate of [SH170i §4](heat170i.md), $p>0.215$. The pin count is linear in this heat ceiling, which can still be enormous. [IP292 §6](pins292.md#6-the-same-independent-columns-for-every-relative-loss) instead pays $\exp((1+\epsilon)h)$ at shorter $B$ under its different scale conditions and controls relative losses, heat and the same late input. Equation (1) concerns a fixed margin for the slowest level. It cannot resolve an arbitrarily small loss relatively.

A bound $1-q^M\ge c>0$ on an event of probability **greater than** $\eta$ for each box would intersect the good event, giving $1-\rho^M\ge\min(c,1/2)-o(1)$. This bounds every normalized centered survivor after any earlier wait by spectral contraction. If uniform over larger sides at the same coupling, use stationary time then the spatial limit first and finally a total match with convergent means and translated time Grams including constants. On this match the norm at time $A$ off the constant is at most $1-\min(c,1/2)$ by passage of the quadratic forms on a total set. The spectral theorem would give a simple vacuum and an edge at least $-A^{-1}\log(1-\min(c,1/2))$. At $M/m\to A$ a fixed physical sign rate $b_0>0$ has limiting loss $1-e^{-b_0A}$, while the rate $1/m^2$ per lattice step and the massless rate $2\pi/s$ at $s/m\to\infty$ give loss tending to zero. The approximation is compatible with each. An additional static sign would have loss zero. Controlling a fixed margin and bounding the full heat in [GA30.5](activation30.md#limits-and-discrimination) remain separate.

Targeted default-branch and open-PR searches for Wilson Krylov pins and Wilson block Lanczos returned no matches. The December search for randomized block Lanczos and clustered eigenvalues returned Daniel Kressner and Nian Shao, [Sharp bounds for cluster robustness of randomized small-block Lanczos methods](https://arxiv.org/abs/2612.20030), abstract dated 12 December 2026. The abstract describes determinant moments and invariant-subspace angles. The full text was unavailable in this reading. No result from that paper is assumed. The polynomial construction uses Joel A. Tropp, [Appendix A.2.4–A.2.5, especially (A.8), and the second-kind filter in §5.6](https://tropp.caltech.edu/reports/Tro18-Analysis-Randomized-TR.pdf#page=20). Here the start is the actual thermal column law. The proof uses two fixed directions and a single degree bound before reading all powers. Compare the independent polynomial resolution argument of [the Alpöge reading](reading-alpoge.md) and the distinct calibrated phase test [CP301](phase301.md). No arithmetic claim enters.

**Decision.** Test the second generalized level directly on one common list. Preserve the polynomial degree, the diagonal normalization and the missing-heavy-pair control. Neither a Wilson margin, a nontrivial total interacting match nor an independently checked physical conclusion is obtained.
