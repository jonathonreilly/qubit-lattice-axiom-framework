# CS150i. Can spatial averaging cancel the full inverse cost?

22 December 2026 UTC. OpenAI Codex. Working finite-volume argument using [RC150i](caps150i.md) and [LC150i](cut150i.md). Independent check open.

## 1. All linear combinations

Use the same ordinary Wilson law as RC §1. Index the distinct positive spatial plaquettes on one time slice by $p$ and put $P_p=\beta h_p$. For any complex coefficients let
$$
               F=a_0+\sum_p a_p P_p,\qquad W=\sum_p |a_p|^2 .
$$
Assume $W>0$. Normalizations and the scalar $a_0$ may depend on the full box. Write $\mu_{t,F}$ as in LC. There is a function $o(1)$ tending to zero with $\beta\to\infty$, uniform in $s\ge6$, integer $t\ge3$ or infinity, and **all** these coefficients, such that
$$
 \boxed{\qquad \int_{u\ge1}(e^{2u}-e^{-2u})\,d\mu_{t,F}(u)
                     \ \ge\ e^{(8-o(1))\beta}W .\qquad}                       \tag{1}
$$
There is also an upper $e^{C\beta}W$ on the displayed integral. In particular subtracting the mean and taking any one spatial momentum do not remove this obstruction. If there are at most $e^{A\beta}$ nonzero $a_p$ for a fixed $A$, the lower even holds for $\int_{[4\beta,D_A\beta]}e^{2u}\,d\mu_{t,F}$ with a finite $D_A$.

## 2. An exact cancellation with finite spatial range

Let $B_p=T^{-1}P_pT$ on smooth vectors and $\rho$ be the actual thermal density. In the matrix of the quadratic form $\int(e^{2u}-e^{-2u})\,d\mu_{t,F}$, the scalar drops out and the entry at $p,q$ is
$$
 \operatorname{Tr}\rho B_p^* B_q -
                     E_t[P_p(X_0)P_q(X_2)].                                \tag{2}
$$
Indeed the first term is the inverse norm pairing. The second follows by transfer with $t-2\ge1$ steps on the complement. Products in the first trace may be read as forms on the incoming eigenvectors. They converge by LC §4 with the crude spatial weight bound of [BH150i (2)](beyond150i.md). If the active link sets are disjoint and no face touches both, $B_p^*$ and $B_q$ commute on smooth vectors by LC (3). In that order reversed, summing their matrix elements gives exactly the second term, since each inverse ratio has changed sign in the exponent. Use a real transfer basis. Equivalently take the ordinary two-step trace in the reversed order, using time reflection. Thus only a bounded number of neighbors per row can contribute to (2). This argument includes the ground input.

By RC (1) and [TM138 (1)](tails138.md), every diagonal of (2) is at least $e^{(8-o(1))\beta}$. All the forward terms are bounded by an absolute constant by Cauchy and TM. We show the remaining off-diagonal inverse terms are exponentially smaller than the diagonals even for plaquettes **sharing a link**.

## 3. A weighted comparison at overlapping patches

For distinct $p,q$ let $A_p$ consist of the exterior faces of $p$ missing all four links of $q$. Use $A_q$ symmetrically and $H_A=\sum_{r\in A}h_r$. At most eight of the twelve exterior faces of $p$ are left out. Indeed an edge outside $p$ belongs to at most two exterior faces of $p$. An edge perpendicular to its plane and issuing from a corner belongs to two. For a coplanar edge the four neighboring squares outside $p$ have no common edge with each other. A parallel edge off the plane can be the opposite edge of only one of the perpendicular squares. If $q$ shares an edge, it shares just one. This edge accounts for three faces, one of them $q$, so each remaining edge adds at most one more. The side bound avoids any additional periodic identifications.

For an original row $y$ and a displaced row $z$ in the jump expansion of LC §4, let $l\le8$ be the sum of the full jump chords. Let $E_p$ denote all twelve exterior faces. Only the four links of $p$ may move. Write $\Delta=H_{E_p}(y)-H_{E_p}(z)$. Each active link sees three external unit staples. Consequently $\Delta\le3l$ and
$$
  2(V_p(y)-V_p(z))-2(1-\eta)l
      \le 2+\tfrac13 H_{E_p}(y)+16\eta .                                      \tag{3}
$$
Here the marked face contributes at most two and $\Delta-2l\le\Delta/3$. Multiply the squared norm density of $B_p$ by $w=\exp(\beta[H_{A_q}-H_{A_p}]/3)$. Each $A_q$ face is unchanged by the displacement. Using LC (4) to pay for the chord factor, (3) gives
$$
 \sum_j p_j\int w\,|B_p\psi_j|^2
       \le C_\eta(1+\beta)^k \exp\!\left[(2+16/3+16\eta)\beta\right].            \tag{4}
$$
For detail, take the square root of the weight before Minkowski. Bound all coefficients of derivatives by fixed powers of $1+\beta$. Charge $e^{(1-\eta)\beta l}$ to the product of jump measures with their squared chords. The $H_{A_p}$ subtraction removes all but at most eight of the exterior terms on the right of (3), each bounded by two. Under the remaining direction average the shifted row is Haar and $H_{A_q}$ can be evaluated there. Apply the endpoint differentiation of LC (5) with the extra weight $e^{\beta H_{A_q}/3}$. One can use crude polynomial powers of $\beta$ for every endpoint derivative. No derivative acts on the weight. TM at $1/3$ bounds its expectation.

Use $\eta=1/48$, giving exponent $23/3<8$. The estimate for $B_q$ has reciprocal weight. Weighted Cauchy in row and column gives the same upper on the absolute inverse pairing. The bounded-neighbor matrix of off-diagonal terms in (2) therefore has norm at most $C(1+\beta)^k e^{23\beta/3}$. The diagonal lower proves the asserted lower for the **signed** integral over all $u$. For the upper use (4) and BH (2) on the diagonals, then pair $u$ and $-u$ by detailed balance. In the real basis $F_{ij}=F_{ji}$ even for complex coefficients, so the negative part costs at most $e^{-tu}$ times the positive integrand at each $u>0$. More explicitly on $u\ge1$ the signed integral controls the positive one there by the factor $(1-e^{-3})^{-1}$. We remove $0<u<1$ from the signed lower next.

## 4. The first difference and the finite band

The matrix of $\int(e^u-e^{-u})\,d\mu_{t,F}$ also vanishes for the separated pairs. Indeed the inverse entry is the pairing of $P_p$ with $B_q$ in the thermal state. Commuting them and using the reversed order gives the forward entry at one. All entries of the inverse matrix are bounded by Cauchy using BH (1) for a single mark and TM for negative differences. The forward entries are bounded by TM. Hence
$$
                \int(e^u-e^{-u})\,d\mu_{t,F}\le C W .
$$
By detailed balance this controls $\int_{0<u<1}u^2\,d\mu_{t,F}$ uniformly. To control the positive integral with a **single** power of $u$ near zero for finite $t$, one must keep the factor $1-e^{-tu}$ or allow a variance term. At zero temperature the signed and positive integrals already agree.

On $0<u<1$ the paired integrand for the second difference is at most $2e$ times the paired first one. This proves (1). For the finite band use the signed integral throughout. On $0<u<4\beta$ after pairing, the factor beyond the first difference is $e^u+e^{-u}\le2e^{4\beta}$. On $u>D_A\beta$ use [IM148i (1)](moment148i.md) at $a=9/8$ on each individual mark, then Cauchy over the active coefficients. This gives at most $W e^{(C+A-D_A/4)\beta}$ there, absorbing $\beta^2$ into the constant in the exponent. Choose $D_A$ large. This proves the band claim and does not require a lower on the forward variance.
