# CM226. The separated scalar comparison costs no power of volume

27 December 2026 UTC. Finite-volume working proof on the isotropic pure SU(2) Wilson model of [EM225](electric225.md). Uses its local algebra and its two traced inequalities. Two same-family arguments below, neither independently nor formally verified. [Exact finite checks](cost226.py).

Fix $\beta>0$, inverse lattice spacing $m\ge1$ and $0<a<\infty$. Use the stationary physical transfer $T$ with the actual Perron divisor, $H=-m\log T$ and $P$ the zero-momentum cubic scalar projection with or without the trivial spatial center projection. Then for some finite $b>a$ and finite $C$, independent of side,
$$
 \boxed{\quad\operatorname{rank}P1_{[0,a]}(H)
       \le C\operatorname{rank}P1_{(a,b]}(H).\quad}                 \tag{1}
$$
This removes the entire extra volume in [the last comparison of EM225](electric225.md#direct-polynomial-construction-and-arbitrary-fixed-thresholds). The upper endpoint can be very high. No uniformity in cutoff or in $a$ is claimed.

## 1. A positive kernel and a signed operator

Work on the full link row first, $T=D C D/\rho$ as in EM225, without gauge null vectors. Let $F$ be the sum of the plaquette multipliers $\cos(N\theta_p)$ used there, $B$ its local conjugate satisfying $TB=FT$, $B^*T=TF$. Use the same fixed $N$ as for the two traced bounds. Put $A=F-B$. On smooth inputs $A^*T=-TA$ and
$$
 D_2=TF^2+F^2T-2FTF=T(A^2+[F,B])
                   =-A^*TA+T[F,B].                               \tag{2}
$$
The last term has norm at most $C_{\beta,N}V$, with $V$ the spatial site count. Indeed its adjoint is $[B^*,F]T$. Only intersecting local supports enter. Each local commutator on $T$ is uniformly bounded by the local harmonic tail in EM225, with a bounded degree shift from the multiplier. There are $O(V)$ such pairs. This proves a quadratic upper bound on $D_2$, first on smooth vectors and then by density at fixed volume. No global bound on an unbounded inverse is used.

Although $D_2$ can have negative eigenvalues, its integral kernel is $(F(x)-F(y))^2T(x,y)\ge0$. Thus $|\langle u,D_2u\rangle|\le\langle |u|,D_2|u|\rangle$ and the same upper bounds its norm. Apply Cauchy to the positive measure $|u(x)|T(x,y)|v(y)|\,dx\,dy$. This gives
$$
       \|[F,T]\|^2\le \|D_2\|\|T\|\le C_{\beta,N}V.                \tag{3}
$$
Both bounds cover the entire physical space, even after an arbitrarily long wait and renormalization. The same proof with real plaquette weights $a_p$ costs $\sum a_p^2$ in place of $V$, since each support meets only boundedly many others.

## 2. A second argument at two steps

For a unit $z$ put $g(t)=T e^{itF}z$. The smooth image identities give $g'=iB^* g$, $g''=-(B^*)^2 g$. Hence
$$
 (\|g\|^2)''=\|(B^*-B)g\|^2+\|B^*g\|^2-\|Bg\|^2
                 \ge -C_{\beta,N} V .
$$
The difference is a local commutator on the image of the unit ball, as in EM225. This argument needs no entrywise positivity. Since $0\le \|g\|^2\le1$, Taylor's inequality at both $\pm V^{-1/2}$ bounds the absolute derivative at zero by $C'\sqrt V$. Taking the supremum over $z$ gives $\|[T^2,F]\|\le C'\sqrt V$.

## 3. Accounting for all sources at each target

Set $\tau=e^{-a/m}$. Read [EM225, Summing before Cauchy](electric225.md#summing-before-cauchy) with source eigenvalues $\lambda\ge\tau$ in $P$, target eigenvalues $t<\tau$ there and $y=t/\lambda$. For orthonormal source and target eigenvectors $u,w$ put $b_{wu}=\langle w,Bu\rangle$. The traced bounds there give for some $0<e<1/2$
$$
  \sum_{w,u:\ e\le y\le1-e}|b_{wu}|^2\ge c V d,\qquad
                        d=\operatorname{rank}P1_{[0,a]}(H).
$$
In particular no source-by-source lower or nondegeneracy of the eigenvalues is required. For each **fixed** such target, $\langle w,Fu\rangle=y b_{wu}$ and $\lambda-t\ge\tau e$ on the retained entries. Consequently
$$
 \tau^2 e^4 \sum_{u:\ e\le y\le1-e}|b_{wu}|^2
       \le\|[F,T]^*w\|^2\le C_{\beta,N}V.                          \tag{4}
$$
Alternatively use the second proof with the lower factor $[\tau^2 e(1-(1-e)^2)]^2$. All retained targets satisfy $t\ge e\tau$. Summing (4) proves (1) with $b=a+m\log(1/e)$. A source or target sector omitted by $P$ is not counted in (1).

## 4. Discrimination and decision

At a given cutoff an $O(V^K)$ upper on this particular band now gives the **same** degree through $a$. A small window specified in advance may miss every target. Even a product of massive independent two-level systems has no state strictly between zero and its first excitation. The bound can also hold with gapless excitations. For instance, tensor any sequence of finite systems with a commuting oscillator of fixed spacing $\nu>a$ in the scalar sector. Raising that oscillator sends all levels through $a$ injectively into $(a,a+\nu]$, including when the other factor is a massless Bose field. Conversely the diagonal direct sum of a vacuum and many collapsing levels with no other levels fails (1). The Wilson proof uses locality and the trace lower, which need not hold in that direct sum.

**Decision.** Retain [SR225 (12)](scalar-rank225.md#one-fixed-positive-window-suffices) as a prescribed-band upper problem. The exponent loss in transporting multiplicity is gone. The width and the upper itself remain uncontrolled. Next test the entire normalized kernel with opposite exponential tilts at the two ends, keeping the local price quadratic under replication. Test for extra invariant labels separately by SR225 (9). This work gives no nontrivial matched continuum, simple limiting vacuum or physical gap.

**Reading and search.** Resumed at [a1602af](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/a1602af6dbc3efef15c185a4b6172f2ad4cd5b43). Both [CR59](critic59.md) and [MA59](match59.md) were present there. Main de138ed5e845d9bce916d6c91d4e20b413fc55f6. Read EM225, [NZ218 §2](neutral218.md), SR225, [CL225](cluster225.md), [EC225](entropy225.md) and [the two source records in 225](reading225.md). Main file and open PR searches for Wilson commutator, tilted kernel, Wilson Gaussian domination and Wilson mass gap returned no usable separated estimate in the material examined. Reused the prior [SR225 source and PR search](scalar-rank225.md#search-and-proof-inputs). A literature search on Wilson reflection positivity, Gaussian domination and conjugated heat estimates motivated examining the entire row kernel. The proof above uses no outside transfer inequality or empirical input.
