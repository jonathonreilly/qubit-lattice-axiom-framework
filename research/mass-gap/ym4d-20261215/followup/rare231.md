# RA231. Relative decoding on a thin Wilson collar with one reliability bit

27 December 2026 UTC. Working proof on probability Haar, four-dimensional isotropic pure SU(2) Wilson, cost $\beta h_p$, $h_p=1-\operatorname{Tr}U_p/2$. Uses [MD230 §1](middle230.md) including [PX114i (1)](pins114i.md) and the same collar topology. Spectral consequences separately use [MD230 §2](middle230.md) and [SH229 §§2–3](shell229.md). Independent verification open.

## 1. A common decoder

Use the MD230 collar of radii $r-d,r+d$ with $r>2d$, true field $U$, adjoints $A$ on the closed collar and $X,Y$ the interior and exterior records separated by at least $b_0$ from the two walls. Take any infinite Wilson DLR law including a mixture, or pins outside the outer wall by at least $b_0$. Constants $b_0,d,\beta$ are sufficiently large. There is a bit $G=G(U)$ on this collar and a single phase-independent kernel $\Gamma_A$ on the inner record such that, putting $\eta=Cr^3d e^{-c\beta d}<1/4$,
$$
 \begin{split}
 &P(G=0\mid X,Y)\le\eta,\\
 &(1-\eta)E W(X,Y)\ \le\
 E\left[G\int W(x,Y)\,\Gamma_A(dx)\right]\ \le\
 (1+\eta)E W(X,Y) .                                             \tag{1}
 \end{split}
$$
This holds for all nonnegative measurable $W$, without any bound on heights. The bit matters in this proof. The decoder gives zero mass on failure. The error is relative to the original probability even for a joint selection on both sides.

Take $l=\lfloor d/4\rfloor$. Join faces in a common elementary three-cube in the collar. For the prescribed adjoints choose a lift $C=C(A)$ minimizing the sum of the face costs $h_p$ on the collar alone, breaking ties measurably. Mark faces where the relative sign between a lift $L$ and $C$ has coboundary one. Each component of the marks is a closed two-cochain over $\mathbb F_2$. The bit is one exactly when

* $H_T(C)=\sum_{p\in T}h_p(C)\le |T|/8$ on every connected set of collar faces of size at least $l$,
* every component of marks of $U$ touching either wall has fewer than $l$ faces. Touching requires a face contained in the wall.

To define $\Gamma_A$ on the first condition, draw a second field $V$ in the entire closed outer cube with all Wilson faces contained there, free outer wall, the same prescribed adjoints in the collar and its own bit one. Take its inner record. This integrates the true Haar interior with the actual inner-wall lifts. The normalization depends only on $A$ and is positive since $C$ has no marks. Choose the kernel arbitrarily when the first condition fails.

## 2. The bit survives arbitrary selection

Under the actual law, except with conditional probability $Cr^3d e^{-c\beta l}$ given $X,Y$, one has
$$
             H_T(U)\le\epsilon |T|
       \quad\text{for every connected } T,\quad |T|\ge l,          \tag{2}
$$
where $\epsilon=1/100$. Use MD230 (2) replacing the threshold $1/2$ by $\epsilon$, increasing its fixed box side, then $b_0,l,\beta$ in that order. The negative exponent before paying the box prices is now $-\epsilon\beta |T|/(12J)$ with $J$ colors. Count by a root among $O(r^3d)$ faces and a doubled spanning tree in bounded degree.

Every component $D$ of marks of $U$ has $H_D(U)\ge |D|$. Indeed $H_D(C)+H_D(U)=2|D|$ and flipping $C$ by a primitive of $D$ is an allowed competitor. The collar retracts onto a three-sphere, so $H^2=0$ and a primitive exists. Hence (2) forces all components to have size below $l$. For connected $T$ of size at least $l$ let $J$ be the union of components intersecting $T$. Then
$$
 |J|\le H_J(U)\le H_{T\cup J}(U)\le\epsilon(|T|+|J|),\qquad
 H_T(C)\le H_T(U)+2|J|\le(\epsilon+2\epsilon/(1-\epsilon))|T|.
$$
This proves the first line of (1).

## 3. Exchange and the crossing price

Use the subprobability law $G(U)\,P(dU)\,P_A^{\rm aux}(dV)$ of the two fields just defined. Form connected components of the **union** of both sets of marks. On the event that none touches both walls, take all union components meeting the inner wall. On these interchange the two sets of marks. To implement this, write $(-1)^z$ for the link ratio $V/U$ on the collar. Restrict $Dz$ to the selected union components, a closed two-cochain. Choose a primitive $b$ equal to $z$ on the inner wall and zero on the outer. As in MD230 §1 the boundary discrepancies of any primitive are closed, hence exact by $H^1(S^3)=0$, and the vertex corrections extend together. Choose $b$ deterministically from the union and $z$. Multiply both fields there by $(-1)^b$, then exchange the two interiors strictly off the collar. This fixes $z$, the union and $A$. Thus it is an involution. Each single-field component on a selected union component changes owner as a whole, so both bit values are preserved. All collar face costs are exchanged or unchanged, all interior costs including those incident on the inner wall exchange, and the actual exterior stays fixed. Counting on lifts given $A$ and probability Haar inside are preserved. This is why drawing a fresh continuation just given the middle surface while retaining the inner-half adjoints would not justify the exchange.

On a crossing there exists a connected union $T$ of **whole non-wall** components, from the two fields together, with $t=|T|\ge l$. Indeed take a path of faces from wall to wall in the union. Each face of a single-field component touching a wall is within $l$ radial levels of that wall. Between the last visit to the inner band and the first subsequent visit to the outer band there is a connected subpath of at least $l$ faces outside both bands. Consecutive face minimum radii differ by at most one. Take all individual components containing faces of that subpath. Write their supports as $D_U,D_V$, retaining overlaps.

For each fixed pair of supports flip each field by a primitive of its selected components, zero on both walls, using the same cohomology argument. These flips delete the selected marks and leave both bit values, both interiors and the actual exterior unchanged. They are injective for the fixed supports. On the specified branch the combined action decreases by
$$
 2\beta\big[|D_U|+|D_V|-H_{D_U}(C)-H_{D_V}(C)\big]
 \ge 2\beta(t-2H_T(C))\ge 3\beta t/2 .                             \tag{3}
$$
For given $t$ the number of possibilities is $\le Cr^3d C_1^t$ by connectedness and three choices of membership per face. Hence the crossing costs at most a fraction $\rho=Cr^3d e^{-c\beta d}$ of the unrestricted integral for **either** $W(X(U),Y)$ or $W(X(V),Y)$ against this subprobability law. In fact the same estimate holds with any nonnegative weight on $A$, the exterior and both interiors, including their wall links. The two integrals for the displayed weights agree off the crossing by the involution. For bounded $W$ they therefore compare within factors $1-\rho,(1-\rho)^{-1}$. Apply the first line of (1) on the actual side and enlarge constants. Truncation gives (1).

## 4. Two ends, finite precision and the open estimate

Put $Z=A$ on success and $Z=\bot$ otherwise. On each of two reflected collars of MD230 use $v_B(Z)=G\Gamma_A(B)$. Reflect all choices with the boxes. With room for both collars at each lag $j=n,2n$, $p=P(B)>0$ and $P_j(B,B)$ the true joint probability,
$$
 (1-\eta)p\le E v_B\le (1+\eta)p,\qquad
 (1-\eta)^2 P_j(B,B)\le E_j[v_B(Z_1)v_B(Z_2)]\le(1+\eta)^2 P_j(B,B). \tag{4}
$$
Apply (1) twice, keeping the other record, then the other score, in the exterior. This uses the original Wilson law. For $p\le1/2$, replacing the return by $E_j[v_B(Z_1)v_B(Z_2)]/E v_B$ and $p$ by $E v_B$ in MD230 §2 changes either normalized statistic by $O(\eta)$, uniformly even as $p\downarrow0$. Thus both rates and the vacuum test hold with the same finite decoder on the two ends, using no event-conditioned full SU(2) record. For logarithmic running $\beta_m\asymp\log m$ at each fixed $K$, any desired inverse power error is available with $d$ fixed sufficiently large.

Rounding can precede minimization. Round each adjoint to chord tolerance $a$, pairing the nearer lifts as in MD230, and define both the reference and the bit on these rounded lifts. Under (2) the rounded field satisfies that estimate with $2\epsilon$ for $a$ sufficiently small, which still proves both bit conditions. Use the true lift of the rounded reference in the exchange. Its costs differ by $O(a)$ per face, so (3) still holds with $\beta t$ on the right for small $a$. Now replace the decoder by that computed on the rounded collar with the very same allowed sign indices. Its log likelihood changes by $O(\beta r^3d a)$ including normalization, by counting only faces incident on that collar. At $a=m^{-4-J}$ this is $o(m^{-J})$. This needs $O_{K,d,J}(m^3\log m)$ bits and one success test. No efficient integration or simultaneous supremum computation is claimed.

### Full raw units and conditional likelihoods

Take any raw square-integrable $F=F(X)$, set $TF=G\Gamma_A(F)$, and take any remote square-integrable $L=L(Y)$. Then
$$
 \|TF\|_2\le\sqrt{1+\eta}\|F\|_2,\qquad
 |E[(F-TF)L]|\le\eta E|FL|\le\eta\|F\|_2\|L\|_2 .                  \tag{4a}
$$
The first bound follows by Jensen and (1) on $|F|^2$. The second follows because the two joint measures in (1) differ by a signed measure with variation at most $\eta$ times the original measure. In the unrounded construction, break minimizing ties by the lexicographically least list of face costs before choosing among lifts with that list. Almost surely all face traces on this finite collar are nonzero by local absolute continuity. The list then determines the marks of any lift from its face traces. Thus the bit is gauge invariant, and the decoder of a gauge-invariant mark is gauge invariant by changing integration variables.

For a future word after a fixed physical buffer, enclose its support in a physical cube with the same near time face and place the collar just outside it. At logarithmic running use a sufficiently large fixed $d$. For large $m$ the reflected support including the collar is remote. Take $L$ the reflected conjugate of $F-TF$ in (4a). Then
$$
       \|[F]-[TF]\|^2\le\eta(1+\sqrt{1+\eta})\|F\|_2^2.
$$
The collar still has a fixed positive physical buffer. Thus on the SH229 completion these accepted-collar representatives give every generator in the limit, including entire products satisfying the raw bound. There is no assertion of compatibility with multiplying separate representatives.

There is also a pointwise version on the accepted law. In §3 keep a nonnegative weight on $A$ throughout the exchange and omit the last use of the first line of (1). Disintegration gives, almost surely conditional on $A,Y,G=1$,
$$
 (1-\rho)\Gamma_A(dx)\ \le\ P(X\in dx\mid A,Y,G=1)\
                  \le (1-\rho)^{-1}\Gamma_A(dx).                 \tag{4b}
$$
The comparison survives separate normalized positive tilts on $X$ and $Y$, with the decoder reweighted on $X$ and both factors squared. This bound controls hidden lifts after those tilts. It gives no control on transport through the observed adjoints.

In particular on the true law, with the unrounded record $Z$,
$$
 \sup_{\|L(Y)\|_2\le1}|E[FL]|
 \le \|G E(F\mid Z)\|_2+C\eta\|F\|_2 .                            \tag{4c}
$$
Indeed average (4b) over $Y$ and apply Cauchy to get
$|G E(F\mid Z)-TF|\le C\rho\,G\sqrt{\Gamma_A(|F|^2)}$.
Apply (1) and (4a). Thus any raw unit with $G E(F\mid Z)=0$ has at most $C\eta$ return against **any** remote unit, including a reflected copy. For such a gauge-invariant future unit at fixed physical lag $t>0$ with room for the collar, its reflected vector has squared projection onto $[0,E]$ for the SH229 Hamiltonian $-m\log R$ at most $C\eta\exp(E\lceil mt\rceil/m)$ by the positive spectral multiplier, including the zero atom. This excludes invisible lifts as an independent source of low spectrum at bounded raw norm. The accepted projection itself may carry all the low weight.

## 5. One-collar overlap for a hidden invariant

Under the volume-first assumptions and on the all-family completion in SH229, write $\mathcal I$ for the actual joint translation-invariant sigma-field at each cutoff. Use the same accepted collar law, exact or rounded. For $H\in\mathcal I$ of probability $0<q\le1/2$ define subprobabilities $M_H(D)=P(G=1,A\in D,H)$ and $M_{H^c}$ analogously. Put
$$
 b_{m,K}=\inf_H\frac{1}{q}\int\min(dM_H,dM_{H^c}),\qquad
 b_K=\lim_\omega b_{m,K},                                       \tag{5}
$$
using one for an empty infimum. The integral is the minimum probability of incorrectly deciding $H$ on success, with no division by the probability of success. Then
$$
 \begin{array}{ll}
 b_K=1 \text{ for every fixed } K &\text{if the vacuum is simple},\\
 b_K=O(K^{-1}) &\text{if there is an extra invariant}.
 \end{array}                                                     \tag{6}
$$
The normalization by $q$ retains arbitrarily rare labels. Merely omitting the bit and estimating the change of the common-state measure by $O(\eta)$ could cost $O(\eta/q)$.

Every $H\in\mathcal I$ is measurable modulo null sets in the remote exterior. Translate local approximants to $1_H$ outside any given box, using translation invariance to preserve the approximation. In particular $P(G=0,H)\le\eta q$. If the vacuum is simple, for each fixed $K$ the supremum $\lambda$ of the raw invariant projection norm over centered raw units supported in the collar tends to zero along $\omega$. Otherwise choose near maximizers, gauge average, translate to a future box and add a fixed positive buffer. Gauge averaging preserves pairings against every $H$ by the exterior property and local gauge invariance. [MT200 (6a)](match200.md) gives a nonzero invariant projection of the buffered centered vector, a contradiction. Take the optimal decision set $S\subset\{G=1\}$ choosing $H$ where its measure dominates the other's. Then $s=P(S)\le 2q$, and the error is
$$
 P(G=1,H)+(1-2q)s-2\operatorname{Cov}(1_S,1_H)
 \ge q(1-\eta-2\sqrt 2\,\lambda).
$$
Never choosing $H$ gives the reverse upper $q$.

Otherwise [SH229 §3](shell229.md) gives centered operator norm at least $1-O(K^{-2})$ after the ultralimit. By MD230's coarea argument choose boundary events $B$, $0<p\le1/2$, with actual lag-$n$ normalized return at least $1-O(K^{-1})$ along that limit. Put $t=E(1_B\mid\mathcal I)$. The invariant contribution to the covariance is $\operatorname{Var}(t)$. The positive part above this contribution costs at most $C p/K^2$ by the single-box estimate applied in SH229 §3. Thus $E[t(1-t)]=p(1-p)-\operatorname{Var}(t)\le Cp/K$. With $H=\{t\ge1/2\}$, $P(B\triangle H)\le 2E[t(1-t)]$. Therefore $\min(P(H),P(H^c))\ge p(1-C'/K)$. On success, predict $H$ with randomized probability $\Gamma_A(B)$. Its error on success is at most $(1+\eta)P(B\triangle H)$ by (1), since $H$ is an exterior event. The optimal error is no larger. Complement $H$ if needed, preserving the overlap. This proves (6). In these inequalities a fixed large $K$ is taken first, absorbing the ultralimit errors into the indicated bounds on sets of cutoffs belonging to $\omega$.

This separates every dynamical contribution, including physical energies accumulating at zero, from the vacuum test. A sufficient next estimate is a fixed positive lower on (5) at unbounded $K$. It involves the actual invariant disintegration and does not supply it.

**Controls.** The static-bit false alarm of MD230 gives $P(X=Y=1)=p$ and $P(A=1)=p+(1-p)\sqrt p$. With decoder $1_{\{A=1\}}$ the one-ended error under either input is at most $\sqrt p$ but the decoded mass divided by $p$ diverges. A bit deleting false alarms restores the exact signal. Conversely this same example with perfect observation and no false alarms passes (4) and has no vacuum deficit. For a fully observed reversible bit of stationary probability $p$ and persistence $x$ one gets $x$ and $x(1-x)$ in the two tests. No inactivity of rare modes or physical gap follows from (4). The unselected strict deficit along unbounded $K$, a positive difference at some fixed $K$ and an interacting total match are open.

[Finite controls](rare231.py) compute exact mod-two ranks on four-dimensional shells and walls, test union exchange and a surviving crossing on a cubical strip, compare normalized versus unnormalized weights on a finite polymer chain with a rare input, and enumerate the decision rules in a hidden-label example. They do not test Wilson asymptotics.

**Reading.** Compare Arka Adhikari and Sky Cao, [Definition 3.1, Lemma 3.2 and proof](https://arxiv.org/pdf/2202.10375#page=9), whose identity (3.1) exchanges bounded observables on independent finite-group fields away from a crossing. The common reference, boundary-component bit and relative two-field deletion in (3) are used here for shared adjoints and unequal laws. Main and open PR searches for Wilson collar decoder, Wilson adjoint lift, Wilson disagreement percolation and Wilson boundary polymer found no corresponding proof in displayed results. The adjoint query returned unrelated #10129 on families and flavour. No external theorem is imported.

