# BT226. How a scalar bond average acts on the entire slow subspace

27 December 2026 UTC. Same-family working proof on the ordinary isotropic four-dimensional pure SU(2) Wilson transfer. Independent verification remains open. This uses [SA219p (5)](skew219p.md) and a cell argument suggested by [VT226](tower226.md). The new estimate (1) is in operator norm on **all** linear combinations of the incoming levels. It does not require their overlaps with a local vacuum probe to be appreciable.

## 1. Statement

Fix $0<\beta<\infty$, probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, and periodic spatial cubes of volume $V=s^3$. Take stationary infinite time first. Use $T=D C D/\rho$ on full row Haar space, with both spatial half weights, the temporal-gauge convolution and the actual Perron divisor as in [NZ218 §2](neutral218.md). The strictly positive full kernel has invariant Perron unit vector $\Omega$ by uniqueness. On gauge invariants this is precisely the physical transfer with temporal links integrated. Work in its translation-invariant sector $\mathcal S$, optionally imposing the signed spatial permutations and the trivial spatial center character. Use the same sector for every projection and count below.

Take a real time-bond-even gauge-invariant mark $H$ of SA219p (5), with the signed permutation average if imposed. Write $T_H=B T=T B^*$ for its insertion with the **same** divisor and take
$$
 A=V^{-1}\sum_x B_x,\qquad X=(A+A^*)/2,\qquad J=(A-A^*)/2
$$
using all spatial translates. The one-bond formula uses a finite harmonic replacement of convolution on finitely many links. Its inverse convolution sees only finitely many degrees there and all disjoint half weights cancel. Thus $B$ is bounded with fixed finite support. For a mark made even by reflection from $B_0 T=T R_0$, take $B=(B_0+R_0^*)/2$. These insertions preserve gauge invariance, and $A,X,J$ preserve $\mathcal S$. Indeed each local contractible insertion commutes on physical states with a simultaneous center flip at both ends by placing the representing seam away from its support. Different placements differ by vertex gauges. All estimates hold for large enough sides with constants depending on the fixed mark and coupling.

Set $S=I-T$, $D_u(f)=\langle f(X)u,S f(X)u\rangle$, and
$$
 0<E\le1,\qquad r=\operatorname{rank}_{\mathcal S}1_{[0,E]}(-\log T),
 \qquad R=\sqrt{VE}/r .
$$
The vacuum is included and zero transfer has infinite energy. The count is finite. For $0\le q\le E$, $0<\delta\le1$ and $0<d\le1$,
$$
 \boxed{\displaystyle
 \|1_{(\delta,1]}(S) X 1_{[0,q]}(S)\|
 \le d+C\left(\frac{q+V^{-1}\exp(-c d R)}{\delta}\right)^{1/2}.}       \tag{1}
$$
In fact for every unit vector $u$ in the incoming subspace there is a real $1$-Lipschitz $f$, which may depend on $u$, with
$$
   |f(x)-x|\le d\quad(x\in\mathbb R),\qquad
   D_u(f)\le C(q+V^{-1}\exp(-c d R)).                               \tag{2}
$$
For $A$ in (1) add $C\sqrt{q+1/V}$. The claim concerns a fixed local mark averaged over space. It supplies neither an upper on $r$ nor a decay estimate on all local vectors.

## 2. A tilted operator and spectral intervals

Since $A T=T A^*$,
$$
 [X,T]=-JT-TJ,\qquad
 \|e^{tX}J e^{-tX}-J\|\le C |t|/V\quad (|t|\le c_0 V).
$$
For the second statement expand the exponential of the commutator. In an order $n$ nested commutator there are $V$ choices for the initial term of $J$. The next translate must meet a preceding support, giving at most $C k$ choices at step $k$ by locality on the full tensor space. All factors have bounded norms before division by $V$, and each bracket costs at most twice the product of norms. Thus $\|\operatorname{ad}_X^n(J)\|\le C(C'/V)^n n!$. Choose $c_0 C'\le1/2$ and sum. Restriction follows after this estimate.

Put $G(t)=e^{tX}T e^{-tX}$ and $J(t)=e^{tX}J e^{-tX}$. Then $G'=-J(t)G-GJ(t)$. Multiplication on the left and right by $e^{tJ}$ cancels the two constant $J$ terms and preserves norm since $J$ is skew-adjoint. Integrate the norm inequality in either direction from $\|G(0)\|=1$ to obtain
$$
     \|e^{tX}T e^{-tX}\|\le e^{C t^2/V}\quad(|t|\le c_0 V).          \tag{3}
$$
For two ordered intervals of $X$ a distance $a$ apart the norm of their off-diagonal block of $T$ is at most $\exp(-cVa^2)$. Insert the tilt between their spectral projections, choosing the sign and $|t|=c_1Va$ for a small fixed $c_1$. Since $\|X\|\le C$, the required range is available whenever both intervals meet the spectrum. This argument uses no sign for matrix entries in the spectral representation of $X$.

Also $\|[A,A^*]\|\le C/V$ by the same support count. For the incoming $u$, $\|Au-TA^*u\|\le Cq$. Hence
$$
 \|(I-T)A^*u\|^2\le\|A^*u\|^2-\|T A^*u\|^2
                         \le C(1/V+q).
$$
This gives $\|(A-X)u\|\le C\sqrt{1/V+q}$.

There is also a direct comparison with the **actual** row multiplier $M$ by the first-row conditional mean of the empirical bond mark $Z$ in VT226. In stationary coordinates $ATu=E[Z u(Y_1)\mid Y_0]$. Thus
$$
 \|(A-M)u\|\le\|A\|q+\|H\|_\infty\sqrt{2q}.
$$
Indeed apply conditional Jensen to $Z(u(Y_1)-u(Y_0))$ and use $E|u(Y_1)-u(Y_0)|^2=2\langle u,Su\rangle$. Consequently the bound (1) for the actual multiplier has the same extra order as for $A$. This uses the conditional law, without assuming that the local bond operator is multiplication.

## 3. A local estimate on the value line

For any $h\ge V^{-1/2}$ take cells $I_i=[ih,(i+1)h)$ for all integers $i$. For continuous real piecewise linear $f$ put $l_i=\operatorname{Lip}_{I_i}(f)$ and $\pi_i(u)=\|1_{I_i}(X)u\|^2$. There are fixed $C,\gamma>0$ for which
$$
 \begin{split}
 D_u(f)
 & =\operatorname{Re}\langle f(X)^2u,S u\rangle
       +\tfrac12\langle u,[f(X),[f(X),T]]u\rangle,\\
 \left|\langle u,[f(X),[f(X),T]]u\rangle\right|
 &\le {C\over V}\sum_i l_i^2\sum_j e^{-\gamma|i-j|}\pi_j(u).       \tag{4}
 \end{split}
$$
The first identity follows by expansion. To see the second, subdivide every cell into $\lceil h\sqrt V\rceil$ equal bins of width between $1/(2\sqrt V)$ and $1/\sqrt V$. Number them consecutively on the line. For bins $a,b$ write $k=|a-b|$, and let $P_a,P_b$ be their spectral projections. Equation (3) gives $\|P_a T P_b\|\le C e^{-c k^2}$. On the union of the bins subtract a single constant from $f$ so the two sup norms are bounded by
$(k+1)V^{-1/2}\max_i l_i$ with $i$ ranging over the cells between the two bins, inclusive. Subtraction leaves the commutator unchanged. Its block is therefore bounded by $CV^{-1}(k+1)^2 e^{-c k^2}$ times the sum of $l_i^2$ over those cells. Pair with $P_a u,P_b u$ and bound the product of their norms by half the sum of squares. For fixed $a,i$, if the cell containing $a$ is $I_j$, then $k\ge |i-j|$ in every contributing term. Summing the Gaussian tail proves (4). This estimate controls jumps across a cell even if there is no spectral mass in that cell.

## 4. How many cells can support a slow vector?

Use $h=M/\sqrt{VE}$ with a sufficiently large fixed $M$. If $q>0$ set $v=Su/q$ and otherwise set $v=0$. Both $u$ and $v$ have norm at most one. For a fixed large $K$ set
$$
 \eta_i=\sum_j e^{-\gamma|i-j|}
       \left(\pi_j(u)+K^2(q/E)^2\pi_j(v)\right).
$$
Call a cell good when $\pi_i(u)\ge\epsilon\eta_i$. Here $\epsilon>0$ is a sufficiently small fixed constant chosen first. Each $\eta_i$ is positive and the set of good cells is finite. For good $i$ take $b_i$ equal to one on the closed cell, tapering linearly across its two neighbors and zero elsewhere. In (4) the double commutator costs at most $CE\eta_i/M^2$. The first term in absolute value is at most
$$
   q\left(\sum_{|j-i|\le1}\pi_j(u)\sum_{|k-i|\le1}\pi_k(v)\right)^{1/2}
                    \le CE\eta_i/K .
$$
Thus $D_u(b_i)\le(E/8)\|b_i(X)u\|^2$ by choosing $M,K$ large after $\epsilon$, since the squared norm is at least $\epsilon\eta_i$.

Within each residue class modulo four, normalize these vectors. They are orthogonal, and the supports for indices differing by $4k$ are separated by at least $k h$ for $k\ge1$. Their off-diagonal $S$ form therefore has absolute row sums at most $2\sum_{k\ge1}\exp(-c M^2 k^2/E)\le E/8$ after increasing $M$. This bound holds on the whole span by the row sum bound for a symmetric matrix. Its maximal Rayleigh quotient is at most $E/4<1-e^{-E}$. Min-max implies that the good set $G$ has at most $4r$ members.

For $N_nG$ the set within $n$ integer steps of $G$ we claim
$$
      \sum_{i\notin N_nG}\eta_i\le C(e^{-c n}+(q/E)^2).             \tag{5}
$$
Indeed let $W_{ij}=e^{-\gamma|i-j|}$. As nonnegative sequences,
$$
  \eta\le W(\mathbf1_G\pi(u))+\epsilon W\eta
                            +K^2(q/E)^2 W\pi(v).
$$
Choose $\epsilon$ so $\epsilon\sum_k e^{-\gamma|k|/2}\le1/2$. Iterate in first norm. The kernel $\sum_{j\ge0}\epsilon^j W^{j+1}$ has a uniformly bounded column sum even weighted by $\exp(\gamma |i-k|/2)$ from the starting index $k$ to the final $i$, by the triangle inequality. This proves (5), including when $G$ is empty.

If $dR\ge 32M$, take $n=\lfloor d R/(32 M)\rfloor$. The union of the cells in $N_nG$ has length at most $4r(2n+1)h\le d$. Let $f(0)=0$ with derivative zero on this union and one elsewhere. Then $|f(x)-x|\le d$. Equation (4) and (5) give
$$
 D_u(f)\le Cq+C V^{-1}\left(e^{-c d R}+(q/E)^2\right).
$$
Here $\|f(X)\|\le\|X\|$ and $VE\ge1$, so $V^{-1}(q/E)^2\le q$. If $dR<32M$, take $f(x)=x$ and apply (4) with $\sum\pi_i(u)=1$. Adjusting constants proves (2) throughout. Projecting $f(X)u$ above $\delta$ costs at most $\sqrt{D_u(f)/\delta}$. Taking a supremum proves (1).

## 5. Consequences for the vacuum and the cutoff

For the vacuum, $A\Omega$ in stationary coordinates is exactly the conditional expectation on the first row of the empirical bond mark, by $T_H=B T$ and $T\Omega=\Omega$. Thus the inputs of [VL220x §1](lag220x.md), including [VC220x (1)](critic220x.md), identify its limiting centered squared norm with $\operatorname{Var}_\rho(\xi(H))$ where here $\rho$ denotes the ergodic decomposition of the limiting law. Use those identification inputs only in this section. Take any $E_s\in(0,1]$ along the same spatial sequence with $R_s=\sqrt{V E_s}/r_s(E_s)\to\infty$. For $0<\delta_s<1$ with $\log^+(1/(V\delta_s))=o(R_s)$, first keep $d>0$ fixed in (1) with $q=0$ and then let $d\downarrow0$. With the finite simple Perron eigenvalue removed one gets
$$
 \lim_s\|1_{(0,\delta_s]}(I-T)A\Omega\|^2
                  =\operatorname{Var}_\rho(\xi(H)).                \tag{6}
$$
For detecting the entire vacuum use the determining family and invariant-space identification of VL220x and [NZ218 §2](neutral218.md). For the signed permutations use also [SR225 §6](scalar-rank225.md), including the limiting coordinate-swap input [QR129i (1)](rigidity129i.md). These are hypotheses of the application. No time-ergodic restriction is made.

If a scalar coordinate has positive limiting variance, $X\Omega$ also has centered norm bounded below since $\|(A-X)\Omega\|=O(V^{-1/2})$. In (2) choose $d$ below half that lower bound. The centered $f(X)\Omega$ gives, for every large side and every $0<E\le1$,
$$
  g_s=1-\lambda_2(T|_{\mathcal S})
   \le {C\over V}\exp\{-c\sqrt{VE}/r_s(E)\}.                        \tag{7}
$$
Equivalently put $L_s=1+\log^+(1/(Vg_s))$. Then $r_s(E)\ge c\sqrt{VE}/L_s$ and, in decreasing order with multiplicity,
$$
   -\log\lambda_j(T|_{\mathcal S})
       \le C j^2 L_s^2/V \qquad(1\le j\le c\sqrt V/L_s).
$$
This follows by setting $E=(jL_s/(c\sqrt V))^2$ and includes $g_s=o(1/V)$. A fixed number of linearly independent limiting invariant coordinates, including the constant, give the same upper as (7) for that numbered eigenvalue by Gram convergence, a sufficiently small common $d$, and Cauchy in the positive form of $S$. Conversely $R_s\to\infty$ and $L_s=o(R_s)$ exclude a nonconstant invariant under the cited inputs. The uniform operator statement (1) needs none of these limiting inputs.

As in [VT226](tower226.md), at fixed integer inverse spacing $m$ set $E=2M_*/m\le1$ with a common $M_*>0$. The rank and logarithmic conditions just stated would also exclude positive local energies in $(0,M_*)$ by [SR225 (1)](scalar-rank225.md) with two copies, since the latter would force order $V$ levels through $E$ in lattice units. Only after these spatial limits may one pass through cutoffs $\beta_m\asymp\log m$ on an unbounded sequence. A nontrivial total match of the same laws with converging centered norms, vacuum and fixed physical time pairings and strongly continuous limiting time would pass this common bound by density and the spectral theorem. No such match, rank or logarithmic estimate is proved here.

## 6. Controls and reading

A scalar slow sign tensored with a massive system can have $r_s(E)=2$ below the first massive level and a nonsimple limiting vacuum. A symmetric sign transition with second ratio $1-e^{-V}$ obeys (7) and defeats the logarithmic condition. A sign with loss $1/V$ and the same coordinate spectrum would violate (3) since an off-diagonal block at fixed distance would have norm $1/(2V)$ instead of exponential smallness. In a massless Bose comparison with dispersion $2(\sum_i\sin^2(p_i/2))^{1/2}$ and the zero oscillator omitted, opposite momenta near zero already give order $V$ positive scalar levels through every fixed $E>0$ after averaging over signed permutations. The rank hypothesis then fails. None of these is a Wilson construction. The [finite check](bond226.py) tests the operator algebra on a nondiagonal product transfer and the two sign comparisons.

Read the current goal, active part and index at the a1602af6 research state, and the cited working arguments. Main rules and settings consulted. Main code queries for multiplicity commutators, Wilson semiconvexity and Buchholz energy transfer returned no paths. Open-PR queries on multiplicity commutators and Buchholz energy returned #10131 and no energy result, respectively. Literature screening included Hal Tasaki, [Long-range order, “tower” of states, and symmetry breaking in lattice quantum systems](https://arxiv.org/pdf/1807.05847), Theorem 3.1, and Thierry Coulhon and Adam Sikora, [Gaussian heat kernel upper bounds via Phragmén-Lindelöf theorem](https://arxiv.org/abs/math/0609429). Tasaki uses charged trial states and continuous symmetry. Here the level count is in one scalar sector and requires a condition on the second ratio to give a growing tower. The off-diagonal estimate was derived directly in (3). No theorem from these comparisons is used. No priority or standing claim.
