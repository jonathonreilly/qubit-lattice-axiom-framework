# GB296. A lower bound on the full finite-volume Wilson gap from thin rectangles

30 December 2026 UTC. Working argument for the supplied model. [Finite diagnostics](glue296.py). The estimate is **not uniform in volume**. No empirical premise, independent verification or continuum identification.

Use isotropic four-dimensional pure SU(2), probability Haar and positive face cost $H_p=\beta h_p=\beta |1-X_p|^2/2$, with unit quaternions and Euclidean chord. Write $d=\lceil\beta^{1/3}\rceil$, $V=s^3$, $N=3V$. Take $\beta\ge2$, even periodic spatial side $s\ge32d\log(2\beta)$. If $P$ is the true stationary Markov transfer on invariant readings and $\rho_1$ its top ratio off the constant, there is an absolute $C$ such that
$$
             1-\rho_1\ \ge\ \exp[-C V\beta^{1/6}].                 \tag{1}
$$
Thus for *every* centered unit, including any normalized survivor after any wait, the squared loss at $M$ more steps is at least $1-(1-\exp[-C V\beta^{1/6}])^{2M}$. Compared with the $\beta V$ exponent of [FT291 §2](finite291.md), the proof replaces the full row diameter by a path through gauges chosen separately on two endpoints. The exceptional mass is measured against the square of the state. No matrix element of that state against a preferred probe is assumed.

Write $S=\sum_{p\ {\rm spatial}}H_p$. On row Haar space define
$$
 T_0(X,Y)=e^{-S(X)/2-S(Y)/2-\beta\sum_e|X_e-Y_e|^2/2},
 \quad T=T_0\Pi,\quad R=T/\lambda ,
 \quad \lambda=\|T\|,
$$
where $\Pi$ averages all vertex gauges on a row. $T_0$ commutes with $\Pi$ and is positive semidefinite by expanding the exponential of the dot product in tensor powers. The continuous strictly positive kernel of $T$ gives a simple positive top eigenfunction $\Omega$ of unit norm by compactness, replacement by absolute values and strict increase for sign changes. Use $\pi=\Omega^2 dX$, $P f=\Omega^{-1}R(\Omega f)$. At fixed side and coupling take infinite time first. The transfer includes both half weights and all temporal integrations. Even periodic traces give ordinary Wilson integrals before this limit.

## 1. A thin rectangle under an arbitrary slow-state tilt

Put $d=\lceil\beta^{1/3}\rceil$. Take even spatial side $s\ge32d\log(2\beta)$ and $\beta\ge2$. In one row let $W$ be the holonomy around a $1\times r$ coordinate rectangle, $1\le r\le4d$. For **every** unit $v$ in the spectral band $P\ge1/2$ of the ordinary invariant probability transfer, including the vacuum, and every $u>0$,
$$
 \int_{\{|1-W|>u\}}|v|^2\,d\pi\le C e^{-c\beta u^2/r},
 \qquad
 \int |1-W|^{16}|v|^2\,d\pi\le C(r/\beta)^8.                       \tag{1a}
$$
Here $|1-W|$ is Euclidean chord in the unit quaternions. The $r=1$ case also bounds all moments through order eight of $H_p=\beta|1-W|^2/2$. The proof repeats a rare event before taking a norm. A bound just on its stationary probability would allow a rare input to concentrate there.

Use an ordinary torus of even original time length $l\ge8$ and repeat the rectangle at each of the $l$ times. Read its long spatial axis as transfer direction. Write $T$ for the **unprojected**, unnormalized transfer in this orientation, the crossing $\prod_e e^{-\beta|x_e-y_e|^2/2}$ between the two tangential half weights. It commutes with simultaneous vertex gauge transformations. With $\Pi$ the full gauge projection in this orientation the partition is $Z=\operatorname{Tr}(\Pi T^s)$. Successive frame changes along the new transfer direction set all crossing links to identity except at a seam of independent Haar gauges. Choose the seam outside the $r$ bonds of the rectangles. The repeated chords now equal $|x_i(0)-x_i(r)|$, with $x_i$ one raw transverse quaternion link per original time $i$. This uses bi-invariance and places all $l$ marks on the same interval.

For each $i$ choose one signed real coordinate of $x_i$ and let $f$ be their sum. For a real $a>0$ let $A_a=e^{af} T e^{-af}$ with multiplication at the two ends. On the event that every chord exceeds $u$, for some choice of coordinates and signs $f(0)-f(r)>lu/2$. Exponential Markov and a union bound thus cost $8^l e^{-alu/2}$ times the largest normalized trace
$$
                   \operatorname{Tr}(A_a^r T^{s-r}\Pi)/Z .
$$

Let $Q$ average all vertex gauges except at the at most $2l$ endpoints of those links. Multiplication by $f$ commutes with $Q$. The trace equals that of $(Q A_a Q)^r(\Pi T\Pi)^{s-r}$, with the same divisor, since $Q\Pi=\Pi$ and the untilted transfer commutes with both projections. A Gaussian Gram identity gives
$$
              A_a=e^{l a^2/(2\beta)} T^{1/2} U T^{1/2},
              \qquad \|U\|\le1 .
$$
Indeed in ambient Euclidean coordinates write $af(x)=b\cdot x$, $|b|^2=l a^2$. Removing the scalar prefactor from the tilted crossing gives $\exp(-\beta|x-b/\beta-y|^2/2)$, with both original half weights unchanged. The translated and untranslated Gaussian features have the same diagonal Gram operator $T$ by translation invariance. The Gaussian kernel is positive semidefinite, for example by the exponential power series after extracting its one-point factors. Polar decomposition of the two feature maps gives the factorization. Compare [GT226 §2](gram226.md) for the ambient Gram construction. Consequently by Schatten Hölder
$$
 \|Q A_a Q\|_s\le e^{l a^2/(2\beta)}
                    (\operatorname{Tr} Q T^s)^{1/s},
 \qquad
 \operatorname{Tr}(A_a^r T^{s-r}\Pi)/Z
        \le e^{l r a^2/(2\beta)}
              \left(\frac{\operatorname{Tr} Q T^s}{Z}\right)^{r/s}.
$$
The first bound uses the two outside $2s$ norms. The second uses $s$ factors with only $r$ partially projected. Keeping the exponent $r/s$ is essential.

To compare the two traces, use their positive seam integrals. In the full one restrict the omitted vertex gauges to chord balls of radius $1/\beta$ about identity. This costs at most $(C\beta)^{6l}$ in inverse Haar probability by the three-dimensional ball volume. Relative to setting these gauges to identity, only the crossing links incident at those vertices can change their seam weights, at most $12l$ links. The chord change per transformed link is at most $2/\beta$, so the total log cost is at most $C l$. The tangential half weight is gauge invariant. Therefore $\operatorname{Tr}Q T^s/Z\le\exp(C l\log(2\beta))$. This comparison is made before integrating over the other gauges, with no independence assumption on the sampled row.

Choose $a=\beta u/(2r)$. Since $r\log(2\beta)/s\le1/8$, the probability of the repeated event is at most
$$
                       \exp(C l-l\beta u^2/(8r)).
$$
Return to the original time direction and put $E=1_{\{|1-W|>u\}}$ as an invariant multiplication operator. That probability is $\operatorname{Tr}((E P E)^l)/\operatorname{Tr}(P^l)$ by cyclicity and the actual Perron conjugation. Take $l$th roots through even periods tending to infinity at fixed side and coupling. The denominator root tends to one and the numerator root to $\|E P E\|$. Since $0\le P\le I$, $\|E P\|^2=\|E P^2 E\|\le\|E P E\|$. Write $v=P w$ with $\|w\|\le2$ by spectral calculus on the entire band. Then $\|E v\|^2\le4\|E P E\|$, proving the first inequality. Integrating the tail against $16u^{15}\,du$ proves the second.

## 2. A gauge built from overlapping boxes

Partition each coordinate circle into intervals with integer vertex counts in $[d,2d)$, absorbing the remainder into the last interval. Let $C_j$ be the product boxes and $U_j$ their closed $d$-neighborhoods in maximum distance. These have bounded overlap and lift to ordinary boxes. Put $\eta_j(v)=(1-\operatorname{dist}_\infty(v,C_j)/d)_+$. Every vertex has a coefficient one, and every edge meeting a positive coefficient lies wholly inside its $U_j$.

In each $U_j$ use the tree transports $G_{jv}$ along paths in fixed coordinate order $x,y,z$ from the lower corner $(x_0,y_0,z_0)$ and write $D_{je}=|G_{jv}X_e-G_{jw}|$ on $e=vw$. For an $x$ edge the tree loop sweeps an $xz$ strip at $y$ from $z$ to $z_0$, then an $xy$ strip at $z_0$ from $y$ to $y_0$. For a $y$ edge it sweeps a $yz$ strip at $x$ from $z$ to $z_0$. All $z$ edges are tree edges. The chord is at most the sum of the chords of these at most two thin rectangles by cancellation of the common boundary, conjugation and the triangle inequality. This is where we retain their actual products in place of adding the magnitudes of their elementary faces.

Use the **same** set
$$
 E=\left\{S\le K V,\quad
      \sum_{j,e\subset U_j} D_{je}^{16}\le K V(d/\beta)^8\right\}.
$$
Each tree chord is gauge invariant. Section 1, including $r=1$, and bounded overlap give $\|1_{E^c} f\|_\pi^2\le1/100$ for every unit in the band $P\ge1/2$ by taking $K$ a sufficiently large absolute constant. This includes the constant unit. No spatial independence is needed.

On **every** $X\in E$ we claim there is a vertex gauge $g$ with
$$
                  \sum_e |1-X_e^g|^4\le C_K V/d^4 ,
      \qquad  X_{vw}^g=g_v X_{vw}g_w^{-1}.                              \tag{2}
$$
All the randomness in this section is auxiliary at a fixed row.

For $e=vw$ set
$$
 \sigma_e^2=\sum_j|\eta_j(v)G_{jv}X_e-\eta_j(w)G_{jw}|^2,\qquad
 F_v=\sum_j\eta_j(v)a_j G_{jv},
$$
with zero terms outside the boxes and independent $a_j$ uniform in the **solid** Euclidean unit ball in four dimensions. Bounded overlap gives $|F_v X_e-F_w|\le C\sigma_e$ for every choice. At each fixed vertex $\Pr(|F_v|\le 2u)\le (2u)^4$ by conditioning off the coefficient one.

For each $C_i$ use a cube $Q_i$ starting at its lower corner of dyadic vertex side $D$ with $2d\le D<4d$. This contains all positive edges starting in $C_i$. Write
$$
 B_i=1+d\sum_{e\subset Q_i}\sigma_e^4,\qquad
 W_i=\bigcup_{j:U_j\cap Q_i\ne\varnothing}U_j.
$$
The bumps change by at most $1/d$ on each edge. With $\sum'$ taken over the bounded number of boxes $U_j$ meeting $Q_i$ and all their internal edges, Hölder gives
$$
 B_i\le C(1+d\textstyle\sum' D_{je}^4),\qquad
 B_i^4\le C(1+d^{13}\textstyle\sum' D_{je}^{16}).
$$
Indeed there are $O(d^3)$ terms per sum. Since the $W_i$ still have bounded overlap,
$$
            \sum_i B_i^4\le C(V/d^3+K d^{13}V(d/\beta)^8)
                             \le C_K V/d^3 .
$$

**Avoid small denominators before normalizing.** For any dyadic subcube $Q\subset Q_i$ of vertex side $l$, the oscillation of $|F_v|$ is at most
$$
                    C(l\sum_{e\subset Q}\sigma_e^4)^{1/4}.
$$
Indeed the mean absolute difference over all ordered vertex pairs is at most $C l^{-2}\sum_{e\subset Q}\sigma_e$, since each edge lies on at most $l^4$ coordinate-order paths. Use Hölder. The difference of a child mean from its parent mean is at most eight times this mean pair difference. Sum to any singleton, bounding the fourth-power sums by that on $Q$ and summing $l^{1/4}$ geometrically. This proves the needed discrete Morrey estimate.

For $0<u\le1$, subdivide deterministically while that oscillation **bound** exceeds $u$. At side $l$ the number subdivided is at most
$$
               C\min\{(d/l)^3,\ (l/d)B_i/u^4\}.
$$
The second count sums over disjoint internal edge sets. Summing dyadically on the two sides of $l/d=u B_i^{-1/4}$ gives at most $C B_i^{3/4}u^{-3}$ leaves, since each split adds seven. Pick one fixed vertex per leaf. If the minimum of $|F_v|$ in $Q_i$ is below $u$, one selected vertex has norm below $2u$. Its union bound over the leaves is $C B_i^{3/4}u$.

Choose $u_i=c B_i^{-3/4}$. These failure events share auxiliary variables with at most an absolute $\Delta$ others, by the interval lengths and support radii. Use the elementary local lemma of Paul Erdős and László Lovász as in [LP292 §3](paths292.md). For completeness, put $x=1/(2(\Delta+1))$ and choose $c>0$ small enough that each probability is at most $x(1-x)^\Delta$. Condition on avoiding any other events. The conditional failure probability is at most $x$ by induction on the number conditioned away. First retain only the nonneighbors, jointly independent of this failure. The probability of also avoiding the at most $\Delta$ neighbors is at least $(1-x)^\Delta$ by multiplying the shorter conditional bounds. Dividing by this probability suffices. Positivity of each conditioning follows by the same multiplication, starting with the empty list. Thus one choice avoids all failures.

Set $g_v=F_v/|F_v|$ for that choice. Normalization costs at most $2/|F_v|$ times $|F_v X_e-F_w|$ on an edge starting at $v$. Consequently
$$
 \sum_e|1-X_e^g|^4
 \le C\sum_i u_i^{-4}\sum_{e\subset Q_i}\sigma_e^4
 \le C d^{-1}\sum_i B_i^4\le C_K V/d^4.
$$
This proves (2). Only existence for each fixed input is used. A separate inverse fourth moment of a four-dimensional ball at zero would diverge.

## 3. A common bridge without a logarithmic cost per interior slice

For each $X\in E$ use (2) and write $X_e^g=\exp A_e$ with shortest imaginary quaternion logarithms, either direction along a fixed axis at $-1$. Thus
$$
      \sum_e |A_e|^4\le C V/d^4,\qquad
      \sum_e |A_e|^2\le C V/d^2.
$$
At $0\le z\le1$ use the row $X(z)_e=\exp(z A_e)$. For a face, the second derivative of the ordered product is bounded in norm by $(\sum_{e\in p}|A_e|)^2$, by the product rule including reversed edges. Subtract the straight chord between its values at zero and one. This gives
$$
 |1-X(z)_p|\le |1-X_p^g|+C\sum_{e\in p}|A_e|^2,
 \qquad S(X(z))\le C V .
$$
Use (2), $\beta/d^4\le 1$ and the action bound in $E$. In $b=\lceil\beta^{1/6}\rceil$ steps at equal parameter increments connect the gauged row to identity, then reverse the analogous path for any $Y\in E$. Each step has kinetic cost at most $C\beta b^{-2} V/d^2\le C V$.

Put $k=2b$. The kernel $T^k=T_0^k\Pi$ is separately invariant in each endpoint. Evaluate between the chosen gauges, integrating a terminal gauge within chord $\beta^{-1/2}$ of one at every vertex, **once**. Independently restrict each of the $k-1$ intermediate rows to the same link radii about its prescribed values. Perturbations still cost at most $C V$ per step by the triangle inequality on each face. Thus
$$
 T^k(X,Y)\ge e^{-C k V}(c\beta^{-3/2})^{N(k-1)+V}.
$$
Since $T\le1$ pointwise, $\|\Omega\|_\infty\le1/\lambda$. Also
$$
        (c\beta^{-3/2})^N\le\lambda\le(C\beta^{-3/2})^N .
$$
For the lower use the normalized indicator of the product ball about identity in $T_0$. Its positive top is invariant by uniqueness, hence agrees with that of $T$. For the upper integrate the kinetic kernel. Both estimates use Haar polar density proportional to $\sin^2\theta$. The powers of $\lambda$ cancel the intermediate Haar cost, and
$$
 \frac{P^k(X,dY)}{\pi(dY)}
    =\frac{T^k(X,Y)}{\lambda^k\Omega(X)\Omega(Y)}
    \ge e^{-C b V} \qquad (X,Y\in E).                              \tag{3}
$$
The endpoint $O(V\log(2\beta))$ cost fits in the exponent. Restricting a new gauge ball at every bond would lose a logarithm. This pointwise integral lower needs no measurable simultaneous gauge selection.

For a centered band unit $f$, half the double integral of $|f(X)-f(Y)|^2$ over $E^2$ against $\pi\otimes\pi$ is
$$
     \pi(E)\|1_E f\|^2-|\textstyle\int_E f\,d\pi|^2
           \ge(99/100)^2-(1/100)^2 .
$$
Use (3) in the true Dirichlet form of $I-P^k$. This gives (1) by $I-P^k\le k(I-P)$ and spectral decomposition at $1/2$. No minorization is needed outside $E$.

## 4. Consequence for the heat and tests of the range

On [KS292 (3)](slabs292.md) the open slabs of KS292 (1) can now use $J=b$ with a sufficiently large **absolute** list parameter $A$. The same relative errors and heat errors of KS292 (2) hold, including every duration. Put $N'=N+\log\beta$, $\delta=e^{-AN'}$ and $\eta=\sqrt\delta$. At this depth the leakage in KS292 (4) is $\zeta=2(2\delta/\eta)^b\le e^{-AN'b/4}$. With $g_*=e^{-C V b}$ from (1) choose $A$ so that both $12\zeta/g_*^2$ and $8\lceil e^{AN'/16}\rceil\zeta/g_*$ are below $e^{-2N'}$. All lower-tail terms there are unchanged. The list can still be exponentially large in $V$.

There is a scale obstruction under the deterministic hypotheses on $E$. Take $\beta=d^3$, $s$ a sufficiently large multiple of $d$ and every positive link in the first two directions equal respectively to $\exp(i/d),\exp(j/d)$ for perpendicular imaginary units, with third direction identity. Each nontrivial face has $h_p=2\sin^4(1/d)$. A $1$ by $r$ strip has chord at most $2\sin(1/d)$ by the quaternion commutator formula. Thus $E$ holds for fixed sufficiently large $K$. Every translated $d$ by $d$ square in the first two axes has chord $2\sin^2(1)$. In any gauge this is bounded by the sum of its $4d$ edge chords. Raise to the fourth power by Hölder and sum over all $V$ translates. Each participating edge occurs $2d$ times, giving $\sum_e|1-X_e^g|^4\ge c V/d^4$. This obstructs a better power in (2) for all such rows, without proving a lower on the cost of arbitrary bridges or typicality of these configurations.

On $\beta\asymp\log m$, $M/m\to A_*>0$ this finite-volume loss bound vanishes when space goes to infinity at fixed cutoff, and even along $s\ge c_0m$ it tends to zero. A gapless sign of lattice energy $2\pi/s$, a gapped sign of energy $1/m$ and a near-static sign of energy $s^{-2}$ all satisfy the scale of (1) there. The first and last can retain arbitrarily close to full norm after every wait. A static independent factor violates (1) at finite side, yet the near-static sequence can supply one in a limit. Tensoring $r$ independent Wilson systems retains the same true top excited ratio by spectral products, whereas multiplying the bridge lower on $E^r$ spends $C r b V$ and the mass retained need not be uniform in $r$. Replication at $r=\lceil\sqrt M\rceil$ does not pay this bill.

**Decision.** Stop using the maximum kinetic diameter to protect a rare normalized unit at finite side. Test the coherent square holonomies above by estimating wider rectangles under the squared slow-state tilt. [JP176i (1)](paths176i.md) and [GT176i (1)](gauss176i.md) previously gave periodic moments and tails including width one. Section 1 gives a direct proof for the needed geometry and converts to band norm. The checks cover strip boundaries, congestion and periodic support. Main and open PR searches for Wilson spatial gauge interpolation, spectral gap and overlapping gauge boxes returned no matching result. Oliver Odusanya, [Theorem 2.1](https://yangmills.dev/papers/yang_mills_mass_gap.pdf#page=2), states fixed-size positivity. We use no claimed continuum conclusions. Keep [GA30.5](activation30.md#limits-and-discrimination) at physical periods and [ZE296](zeros296.md). No positive physical lower edge, simple unselected limiting vacuum, total interacting construction or extension to all gauge groups follows.
