# SE301. A Wilson test that detects exchanged endpoints

30 December 2026 UTC. Working derivation on the supplied isotropic four-dimensional pure SU(2) Wilson lattice. Uses [HS300 §§2,5](switch300.md), [the terminal comparison](sources300.md#1-the-exact-cost-on-the-normalized-wilson-transfer) and the local transfer construction of [NZ218 §2 (2)–(3)](neutral218.md). The argument below spells out the finite-cylinder version needed here. [Exact finite controls](separate301.py). Same-family work, with independent and formal verification open.

## 1. What fails when the entire terminal signal is kept

Fix $0<\beta<\infty$ and an integer $M\ge1$. Use probability Haar and action $\beta(1-\operatorname{Tr} U_p/2)$ once per positive face. Take stationary time on the periodic spatial cube of side $s$ first, then $s\to\infty$. Denote the stationary rows by $X_j$, their law by $\pi$, and the physical Perron transition by $P$. Take an independent copy $Y$. For any real gauge-invariant centered unit $f\in L^2(\pi)$ tilt the pair by
$$
 w=\tfrac12(f(X_0)-f(Y_0))^2 .
$$
This is a probability tilt. Given any reading $B$, retain the two starts and the ordered pair $B(X_M),B(Y_M)$. Let $\mathcal A_s(f,B)$ be the affinity $\int\sqrt{d\mu\,d\nu}$ of this law and its terminal exchange. Equivalently, with $\kappa_x$ the law of $B(X_M)$ given $X_0=x$,
$$
 \mathcal A_s(f,B)=\int w(x,y)
       \left(\int\sqrt{d\kappa_x\,d\kappa_y}\right)^2 d\pi(x)d\pi(y).
$$
The square comes from the two independent conditional samples. The interiors have already been integrated out.

Let $F_i$ be the half trace of an elementary spatial $xy$ plaquette translated $i$ steps along $z$. Put $N=\lfloor s/4\rfloor$ and $B_s=(F_0,\ldots,F_N)$. Then
$$
 \boxed{\displaystyle\sup_f \mathcal A_s(f,B_s)\longrightarrow0.}       \tag{1}
$$
By conditional Cauchy the same holds retaining full terminal rows or gauge orbits. It applies to every normalized survivor after any wait. Section 5 proves a separate assertion for the single scalar $B=f$. Near every prescribed row unit, real analytic invariant units exist for which the scalar affinity goes to zero. This includes arbitrarily small leakage from a prescribed nonempty slow band. Exact membership in that band is a distinct restriction.

## 2. Distinguishing a paired row from an independent one

Write $S$ for the spatial action, $D=e^{-S/2}$, and
$$
 C(x,y)=\prod_e e^{\beta(x_e\cdot y_e-1)},\qquad T_0=D C D,\qquad R=T_0/\lambda ,
$$
using real quaternion coordinates on each positive spatial link. As in HS300, the physical transfer integrates time links by the commuting gauge projection. The strictly positive kernel has a simple positive normalized top vector $\Omega$, invariant by symmetry, with eigenvalue $\lambda$. The exponential series is a positive Gram expansion, so $0\le R\le I$. The physical row law is $\pi=\Omega^2 dx$, and $P$ on invariants is conjugate to $R$ there. For products of invariant row marks one may use the stationary Markov law of the unprojected kernel $R(x,y)\Omega(y)/\Omega(x)$ relative to Haar. Starting from the right, each intermediate reading remains invariant, so all the gauge projections act as identities. In particular the two laws agree on all quantities below involving invariant marks. This argument uses open stationary paths only.

Put
$$
 L_i=(F_i-F_{i+1})/2,\quad
 Z(x,y)=N^{-1}\sum_{i=0}^{N-1} L_i(x)L_i(y),\qquad
 d=\beta^4e^{-168\beta}/2048,\quad b=d^M .
$$
We will prove both estimates
$$
 \sup_{|a_i|\le1}E_\pi\left|N^{-1}\sum_i a_i L_i\right|^2\le 2/N,
 \qquad
 \Pr\{Z(X_0,X_M)<b/2\}\longrightarrow0 .                             \tag{2}
$$
Neither requires a rate of clustering, ergodicity or a chosen phase.

For the first estimate close time at a large finite period and read $z$ as transfer direction. In that transfer $F_0$ is a real invariant single-row multiplier. The ordinary trace with the gauge projection retained gives $G(j)=E F_0 F_j$ as the sum of
$|(F_0)_{pq}|^2\lambda_p^{s-j}\lambda_q^j$ divided by the partition function, in a physical eigenbasis of this transfer. Its eigenvalues are nonnegative. Pair $p,q$ with $q,p$. The result is convex in integer $j$ and nonincreasing up to $s/2$, including by continuity at zero eigenvalues. This survives the stationary-time limit. Thus $K(j)=E L_0 L_j=(2G(j)-G(j-1)-G(j+1))/4\le0$ for $1\le j<N$. The absolute values there sum to at most $(G(0)-G(1))/4\le1/2$ by telescoping. Since $K(0)\le1$, each absolute row sum in the $N$ by $N$ second moment matrix is at most two. This proves the first bound. The spatial difference removes any constant component of the plaquette.

## 3. A strict positive time correlation under slow nonnegative weights

Work on the stationary unprojected path in §2. Suppose $g=g_s$ is an invariant nonnegative row unit with $E|g(X_1)-g(X_0)|^2=o(1)$. Uniformly in $i$ we claim
$$
 E[g(X_0)g(X_M)L_i(X_0)L_i(X_M)]\ \ge\ b-o(1).                       \tag{3}
$$
Take the eight links $I$ of the two plaquettes in $L_i$, and let $O$ be the other row links. Write $h=E_\pi[g\mid X_O]$. Given the preceding and following rows and $X_O$, the remaining conditional density on $I$ is proportional to $e^{-S(X_0)} C(X_{-1},X_0) C(X_0,X_1)$. At most $32$ spatial plaquettes and $16$ crossing terms vary, each with action range at most $2\beta$. Thus the density lies between $e^{-96\beta}$ and $e^{96\beta}$ against probability Haar, and so does its mixture given $X_O$. For fixed neighboring rows use $g(X_1)$ as predictor in the latter law, whose optimal constant is $h(X_O)$. Comparing the two densities and averaging gives
$$
 \|g-h\|_{L^2(\pi)}^2\le e^{192\beta} E|g(X_0)-g(X_1)|^2=o(1).
$$

As operators on the eight links,
$$
 C_I\succeq e^{-8\beta}\frac{\beta^4}{32}|L_i\rangle\langle L_i| .
$$
Indeed keep the terms of degree one on each link of either single plaquette and degree zero on the remaining four in the exponential Gram expansion. In the resulting list of monomials, a plaquette half trace has $4^3=64$ coefficients equal to $1$ or $-1$, since three quaternion basis factors determine the unique fourth giving a real product. Inversion just changes signs. The two lists are disjoint, so the coefficient norm squared for $L_i$ is $32$. Apply Cauchy. Also $\int_I L_i^2=1/8$ by the two independent Haar holonomies and variance $1/4$ of a real coordinate.

Let $\psi=D\Omega=e^{-S}C\psi/\lambda$. At each fixed exterior the ratio of any two values of $\psi$ is at most $e^{80\beta}$ by the $32$ spatial plaquettes and eight factors of this single crossing. Consequently
$\int_I\psi L_i^2\ge e^{-80\beta}\int_I\psi/8$.
Tensor the operator lower with $C_O\succeq0$. Then use the entrywise positivity of $C_O$ and $h\ge0$ for the two fiber integrals. This yields
$$
 \begin{aligned}
 \langle \Omega h L_i,R\,\Omega h L_i\rangle
 &\ge \frac{d}{\lambda}
     \left\langle h\int_I\psi,\ C_O\, h\int_I\psi\right\rangle\\
 &\ge d\langle\Omega h,R\,\Omega h\rangle .
 \end{aligned}
$$
The second step uses the pointwise upper $C_I(x_I,y_I)\le1$ inside a nonnegative integral. Replacing $h$ by $g$ costs $o(1)$ by contraction and $|L_i|\le1$. The last row pairing with $g$ tends to one by slowness. Thus the first moment of $R$ on $\Omega g L_i$ is at least $d-o(1)$. The vector has squared norm at most one. Complete its spectral measure to a probability by placing any deficit at zero, and use Jensen for the $M$th power to prove (3).

## 4. Why a small paired score would itself give a slow weight

Write $Z=Z(X_0,X_M)$ and $U$ for time translation of raw path observables. At the fixed parameters here
$$
                      E|UZ-Z|^2=o(1).                               \tag{4}
$$
We give the details because a lower on the mean of $Z$ alone would not prove (2).

For each fixed $\eta>0$, use the local compression [NZ218 §2 (2)](neutral218.md) in the time direction on the word $L_i(X_0)L_i(X_M)$ with one empty bond appended. With all kernels normalized by the actual Perron power, the marked kernel on $M+1$ bonds equals $R^M B_i R$ up to pointwise error $\eta R^{M+1}$, where $B_i R=R A_i$. Both operators have bounded norm and fixed local support at fixed $\beta,M,\eta$. For two sufficiently separated translates on those same bonds the replacement is $R^M B_i B_j R$ with the same error allowance.

Here is the construction for these words. Process row multipliers from left to right, including the identities between the two ends. If $H$ is the current local operator, take a fixed enlarged link list $J$ supporting $D^{-1}H D$. Distant factors cancel, since only plaquettes incident to the active links enter the conjugation. Approximate the continuous kernel $(D^{-1}H D) C_J$ by a finite polynomial kernel $Q$ on the two copies of $J$ to pointwise error $\epsilon C_J$, possible by polynomial density and the positive minimum of $C_J$. The continuity holds initially and persists under local multipliers and the finite harmonic integrations below. Put
$$
 B=D Q C_J^{-1} D^{-1},\qquad A=D^{-1} C_J^{-1}Q D.
$$
Inverses act only on finite polynomial spaces. Indeed the integral of $e^{\beta x\cdot y}$ over one Haar $y$ is a smooth function of $|x|^2$ near the sphere. Differentiating $p$ times in $x$ inserts the corresponding degree-$p$ monomial in $\beta y$ and gives a polynomial of degree at most $p$ on $|x|=1$. Hence convolution preserves spaces of bounded degree on each link, and the monomial Gram expansion is strictly positive there. Both finite operations are bounded. They satisfy $BR=RA$ and $|(H-B)R|\le\epsilon R$ after canceling the spectator kernels. Transfer $A$ to the next multiplier and keep $B$ at the last step. For separated words the enlarged lists at each step are disjoint, so the simultaneous kernel ratios factor. At each step choose the error small enough for both the one-word bound and the product bound, using the finite suprema of the two current kernel ratios. Earlier bonds are already bare and the later original multipliers are bounded by one. Summing the errors gives the asserted replacements. No inverse of the gauge projection is taken.

Use bars for the averages of $A_i,B_i$ over the $N$ translates. Disjoint supports give $\|[\bar B^*,\bar A-\bar B]\|\le C_\eta/N$. Since $\bar B R=R\bar A$ and $R\Omega=\Omega$,
$$
 \langle\Omega,[\bar B^*,\bar A-\bar B]\Omega\rangle
 =\langle R\bar A\Omega,(I-R)\bar A\Omega\rangle+
   \langle (I-R)\bar B^*\Omega,\bar B^*\Omega\rangle .
$$
Both terms are nonnegative. For $k=M+1,M+2$, the approximants to $E Z^2$ and $E Z\,U^k Z$ are respectively
$\langle\Omega,\bar B^2\Omega\rangle$ and
$\langle\Omega,\bar B R^k\bar B\Omega\rangle$.
For the first expectation the nearby pairs cost $O_\eta(1/N)$ by boundedness. For the second the two occupied slabs have disjoint bonds. Their pointwise kernel errors compose, costing $O(\eta)$ for $0<\eta<1$. The difference of approximants is at most $C_{\eta,M}/\sqrt N$ by Cauchy and $(1-r^k)^2\le k(1-r)$ on $[0,1]$. First send $s\to\infty$ and then $\eta\downarrow0$. Stationarity gives vanishing squared differences for these two consecutive shifts, hence (4) by the triangle inequality.

Given $X_0$ the backward and forward length-$M$ scores are independent with the same law by reversibility and symmetry of $Z(x,y)$. Thus
$$
 2 E\operatorname{Var}(Z\mid X_0)=E|Z-U^{-M} Z|^2=o(1).
$$
In particular $u(X_0)=E[Z\mid X_0]$ approximates $Z$ in second norm and is slow by (4). It is invariant by equivariance of the kernel. If the second bound of (2) failed on a subsequence, $\Pr(u\le5b/8)$ would be bounded below there after further extraction. Take the function of $u$ equal to one through $5b/8$, zero from $3b/4$ and linear in between. Normalize it to a nonnegative row unit $g$. Its normalization divisor stays bounded below. This is a slow weight, so averaging (3) gives
$$
 b-o(1)\le E[g(X_0)g(X_M)Z]=E[g(X_0)^2 u(X_0)]+o(1)\le3b/4+o(1).
$$
Here $\|g(X_M)-g(X_0)\|_2=o(1)$ since $M$ is fixed. This contradiction proves (2) on the original stationary law.

## 5. Rare states, coding and prior waits

Use the event that the larger of the two scores pairing each start to its displayed terminal exceeds $b/4$. The tilted probability measure is dominated by the sum of the two probability measures with densities $f(X_0)^2$ and $f(Y_0)^2$. Each leaves one ordinary independent path. With faithful pairing that path alone passes with probability tending to one by (2). With exchanged terminals each score contains an independent ordinary row paired with an arbitrary other row, so (2) bounds its second moment by $2/N$ under each dominating law. For the test event $E$, two applications of Cauchy give
$$
 \mathcal A_s(f,B_s)\le \sqrt{\mu(E^c)}+\sqrt{\nu(E)}
 \le \sqrt{2\Pr\{Z(X_0,X_M)<b/2\}}+\sqrt{128/(Nb^2)} .
$$
All errors are uniform in $f$, proving (1).

More generally let $B$ permit decoding a vector in $[-1,1]^N$ within $b/16$ in maximum norm of the $L_i$ on an ordinary row with probability $1-o(1)$. The same vanishing holds with $B$ in place of $B_s$, even if the two starts are also reduced to their $B$ readings. Indeed the faithful ordinary score changes by at most $b/8$ on successful decoding of both ends. On exchange, condition on the other path and apply the arbitrary-coefficient bound in (2) to the true ordinary row paired with any decoded vector from that other path. Replacing the ordinary row by its decoding changes this score by at most $b/16$ except on the ordinary failure event. Thus no small probability under the rare-state tilt is inferred from ordinary small probability.

For any sequence of centered invariant real units $f_{0,s}$ and any positive tolerances $\epsilon_s\downarrow0$ there are centered invariant polynomial units $f_s$ satisfying
$$
       \|f_s-f_{0,s}\|_2<\epsilon_s,\qquad
                    \mathcal A_s(f_s,f_s)\longrightarrow0 .           \tag{5}
$$
For continuous targets one can demand the same approximation in sup norm. First approximate an arbitrary target by a centered normalized continuous invariant function in second norm by density and gauge averaging. For the continuous function, partition its bounded range into finitely many intervals of width below $\delta$ and the ranges of all $L_i$ into intervals of width below $b/16$. Use boundaries of zero marginal mass in the interiors. Shrink the resulting cells to disjoint compact invariant cores of total mass at least $1-1/s$ by removing narrow neighborhoods of those boundaries. On each nonempty core prescribe a distinct real code within $2\delta$ of the continuous target everywhere on that core. Extend the change of value continuously with the same bound by the bounded extension theorem on the compact metric gauge quotient. Approximate this new function uniformly by a real polynomial in link coordinates to error below $\delta$ and below a third of the minimum code separation when there are multiple codes. Haar averaging over vertex gauges preserves polynomiality and the error. Center and normalize, choosing $\delta$ sufficiently small at each finite side for the desired approximation. Invert this final known affine change and decode by nearest code. This meets the ordinary decoding condition, proving (5). No common polynomial degree or numerical precision is asserted.

At each side the Rayleigh quotient at any power changes by at most $2\epsilon_s$. Distance to any subspace containing the target is below $\epsilon_s$. For **any prescribed finite earlier wait** $t_s$, one can also obtain the decoding property on a normalized survivor as close as desired in second norm to the target. The physical $P^{t_s}$ on centered invariants has dense range by self-adjointness and injectivity. Indeed $C$ has trivial kernel by the monomial expansion and polynomial density, and $D,\Omega$ are strictly positive on each fixed compact row. Approximate the coded unit by such a survivor in second norm, choosing the error so the probability of losing the strictly positive decoding margin on the cores is at most $1/s$ by Chebyshev. Normalize the input first and renormalize its nonzero output, which does not change the resulting direction. This allows arbitrarily small surviving norm before the final normalization. There is no claim for a fixed input at every wait.

## 6. Discrimination and decision

* For $n$ independent stationary fair signs of interval ratio $0<r<1$, the normalized sum with coefficients $3^{-j}$ is an injective scalar eigenfunction. Opposite signs have squared conditional affinity $1-r^2$. Averaging the product with the squared starting difference removes the off-diagonal terms by simultaneous sign flips within each pair of corresponding coordinates. Each diagonal term selects opposite starts at one coordinate. The result is $(1-r^2)(1-r^2/2)^{n-1}$, which vanishes even for fixed $r>1/2$ and a uniform physical gap. The first sign alone gives $1-r^2$. These readings are unchanged in direction by any prior wait.
* A refresh bit with either stationary mass arbitrarily small and interval ratio tending to one has vanishing weighted exchange affinity even reading the bit alone. On opposite starts the two probability vectors tend to disjoint point masses uniformly in that mass. A sign with interval ratio $e^{-2\pi M/s}$ has the same failure in the large-box massless limit. At $\beta=0$ Wilson rows refresh independently and the strict constant $d$ vanishes, as required.
* At each fixed inverse spacing $m$, the result applies to any finite $M=M_m$ and positive coupling, hence to a space-first sequence followed by $M_m/m\to A>0$. The constants and local approximants depend on $M,\beta$. There is no simultaneous estimate on $s=2M$, no conclusion on exact slow-band scalar readings in Wilson theory, and no resolution of [GA30.5](activation30.md#limits-and-discrimination), interacting matching, unselected vacuum simplicity or a positive physical edge.

**Decision.** A full terminal exchange cannot give a uniform positive affinity in this order of limits. Even the single exact value of a real analytic reading can preserve this obstruction under arbitrarily small norm perturbations. Test a prescribed finite coarsening that still detects rare surviving signals, or use an argument exploiting exact spectral support. The test here separates the endpoint pairings irrespective of a gap.

Targeted default-branch and open-PR queries for Wilson exchange affinity, endpoint covariance and empirical plaquette, plus literature queries on Wilson transfer, temporal plaquette lower bounds and endpoint exchange, yielded no matching separation proof among the results inspected. No external claim or empirical premise is used. The transfer approximation above adapts NZ218, with the stationary commutator replacing its finite-period sum. Compare the distinct selection arguments of [VL220x §§1,3](lag220x.md). No priority claim.
