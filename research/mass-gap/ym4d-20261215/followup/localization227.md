# EW227. From one Wilson box test to exponential decay of interior update cost

27 December 2026 UTC. Conditional working result for the ordinary four-dimensional SU(2) Wilson law of [PC227](alternate227.md), probability Haar, both spatial half weights in its transfer. The input is a **single size** test on a conditional spectral space. Its output holds for every larger size with **arbitrary** outer pins, even ones expressly excluded from that test. It concerns Dirichlet cost, with no control of amplitudes in a zero-cost component.

## 1. Quantifiers

Keep $H=\sum_i h_i$, $h_i=I-P_i$ for one-link conditional updates, $D(f)=\langle f,Hf\rangle$, and $B_z,w_{zi},H_z^w,W,M,\Delta_n$ as in PC227 §§1–2. Inverse spacing $m\to\infty$, $\beta_m\asymp\log m$ is a hypothesis on the tested sequence. Use $t=A_0/m^2$ with $A_0>0$ fixed, $s=t/1000$, $\gamma=1/8$, $R\ge100/\sqrt t$ integral. Fix a bounded number of nonempty lists of exterior staple pairs as in [ED227 §4](exterior227.md), fixed discrepancy threshold $d_0>0$ and fraction threshold $\eta>0$. Lists at each size are translates of deterministic lists. Reject if any listed fraction reaches the threshold, otherwise accept. Increase $R$ if necessary to satisfy ED227 (7) with sufficiently small fixed error as specified below. This allows polynomial growth with a sufficiently large fixed exponent. With no exclusions use just the original size requirement.

**Open input.** Assume PC227 (2) at this $R,t$ for every accepted pin. For all large $m$, take *any* larger four-cube with all internal links free, every incident face retained, and all remaining links pinned arbitrarily. Put $d_i$ equal to the maximum-metric distance of the base of $i$ to the complement of its vertex cube. Then every $f\in 1_{[0,s]}(H)$ in this pinned law satisfies
$$
 \boxed{\qquad \sum_{d_i\ge a}\|h_i f\|^2
           \le 3\exp(-0.001a/R)\,D(f),\qquad a\ge0 .\qquad}           \tag{1}
$$
There is no bound on the number of low levels. Simultaneously PC227 (3)–(4) and ED227 give contraction on the full centered physical transfer space on periodic boxes as soon as the periods accommodate the boxes and the longer temporal arc is sent to infinity. The exponential rate in (1) uses $R$, while the periodic transfer loss is over fixed **physical** time by PC227 (4).

## 2. A weighted estimate for the whole band

At a strictly interior vertex $x$ every incident link is free and its rotation preserves the law. The orbit average $G_x$ commutes with $H$. The star argument of PC227 §4 applies with all eight links, hence
$H\ge (I-G_x)/(1+48\beta)$.
As $s<(1+48\beta)^{-1}$, every low vector is invariant there. The same holds through $t$ at large $m$. This avoids a selection of gauge sectors at the wall. Constants can be removed throughout since all losses vanish on them, and equivalence to product measure gives a simple zero for the finite box.

Let $p_i=\exp(0.001d_i/R)$, $D_p(f)=\sum p_i\|h_i f\|^2$ and take
$$
 A=\sup_{f\in 1_{(0,s]}(H),\,D(f)>0} D_p(f)/D(f).
$$
This is finite at fixed size. An empty space needs no proof. Set $p_z$ by the same formula at $z+(3R,3R,3R,3R)$, using distance zero outside. For links in $B_z$ the two weights compare within $c=e^{0.003}<1.01$. Sum over all grid translates with $h_i=0$ off the large box. Then
$$
 \sum_z p_z\|H_z^w f\|^2\le c(s+\Delta_{4R}) A D(f),\qquad
 \sum_{i,j}p_i\|h_jh_i f\|^2\le C A D(f).                            \tag{2}
$$
For the first inequality set $\bar p_i=\sum_z p_z w_{zi}^2\le c p_i$. Replace the product coefficient by $(\bar p_i+\bar p_j)/2$. Its excess is
$\frac12\sum_z p_z(w_{zi}-w_{zj})^2$.
This is nonnegative on the commuting pairs, whose real inner products are nonnegative. On cofacial pairs it is bounded by $c\min(p_i,p_j)\pi^2/(4R+1)^2$ by PC227 §1 (a cofacial neighbor of the support still lies in $B_z$). Charge the two residual squares using degree 18. The main term is
$$
 \operatorname{Re}\sum_i\bar p_i\langle h_i f,h_i Hf\rangle
 \le c\sqrt{D_p(f)D_p(Hf)}\le cs A D(f),
$$
since $Hf$ remains in the band and $D(Hf)\le s^2 D(f)$. This works for arbitrary superpositions. For the second inequality use this same main term with $p_i$ in place of $\bar p_i$. Outside equality and cofacial pairs the summands equal the weighted mixed squares. Replacing the other summands costs $O(D_p(f))$ by the bounded degree, comparable neighboring weights and contraction.

## 3. Excluding bad pins and closing the estimate

Sum now over translates with $B_z$ inside the large cube with at least one layer to spare. Write $b_z$ for acceptance, use conditional $D_z^w$ as in PC227 (2) and put
$$
 G=\sum_{z\ \mathrm{fitting}}p_z E[b_zD_z^w(f)],\qquad g=G/(WAD(f)).
$$
For $d_i>10R$ every center with $w_{zi}>0$ fits. All tiles in ED227 §§2–4 fit as well, since the pair locations are within a constant distance of $z+[0,6R]^4$ and $L\le R/4$. Apply that proof with the subprobability
$$
 \frac{1_{\{d_i>10R\}}p_i w_{zi}|h_i f|^2}{W A D(f)}\,d\mu .
$$
Indeed the replacement estimate uses exactly the second inequality in (2) instead of ED227 (3). The shift of center leaves $i,p_i$ and the depth indicator fixed. Use all grid translates in that shift, assigning arbitrary values in $[0,1]$ outside the domain where the tile and all translated tests fit. The boundary comparison is conditional on the tile exterior and remains valid for every outer pin. Thus for sufficiently large $R$ in ED227 (7), the total rejected mass is at most $0.1$, sharing the budget over the fixed menu. Shallow links cost at most $e^{0.010}D(f)$. Consequently
$$
 g\ge c^{-1}\left(D_p(f)/(A D(f))-0.1-e^{0.010}/A\right).              \tag{3}
$$

In the other direction, $\sum_{\rm fitting}p_z E D_{B_z}(f)\le c M A D(f)$. Split the conditional reading through $t$ as in PC227 §2. Cauchy for the lower component against $H_z^w f$ in the weighted form gives at most $\sqrt{G\,c\gamma W A D(f)}$. The upper component costs at most $\sqrt{c M A D(f)/t}\sqrt{c(s+\Delta_{4R}) A D(f)}$ by (2). Hence
$$
 g\le\sqrt{c\gamma g}+c\sqrt{M(s+\Delta_{4R})/(W^2 t)}.
$$
The second radicand is at most $0.0022/0.08$ for large $m$. At $g=1/2$ the right side is below $0.43$ and its slope stays below one thereafter. Thus $g<1/2$. Use a maximizing sequence in (3) to obtain $A\le e^{0.010}/(0.9-c/2)<3$, proving (1).

## 4. Failure cases and decision

On a Gaussian box with kinetic precision the Dirichlet lattice Laplacian plus $m^{-4}$, and scalar site updates, a centered linear reading with first sine coefficients has update eigenvalue $(m^{-4}+O(N^{-2}))/(8+m^{-4})$ at side $N$. This follows by replacing each variable with the sum of its neighbors divided by $8+m^{-4}$, after subtracting the pinned mean. Its cost profile is proportional to the squared sine coefficients since every conditional variance is $(8+m^{-4})^{-1}$. With $N/R\to\infty$ the middle half along each coordinate carries a positive fraction while the eigenvalue falls below $s$, contradicting (1). This obstruction persists for an unseen independent factor of that type. With mass $4/m$ in place of $m^{-2}$ and $A_0=1$ even the infinite-size linear lower edge exceeds $t$. Boundary modes of arbitrarily low energy confined to a fixed thickness are allowed by (1). The test is on update cost. It neither sees constants in a separate superselection space nor proves convergence of vacuum states.

**Decision.** No second assumption on larger or worse exteriors is needed for this implication. Focus on a single size, allowing rejected pins as quantified above. Try first the case of arbitrarily smooth exterior fields with nontrivial Wilson loops and no defective plaquettes. Local action tails cannot rule out the low sine profile. Prove or disprove PC227 (2) there before extending to pins with movable defects. [Finite checks](localization227.py). Same-family working argument, no independent verification. Nontrivial total matching, continuum uniqueness and the physical gap are open.

## 5. An additional unconditional window bound

In the small pinned box use any $u$ with $\|H_Bu\|^2\le tD_B(u)$ and any $0\le q_i\le1$. Write $H_q=\sum_i q_i h_i$ and let $L_q$ be the largest difference on a cofacial pair. Then
$$
                     \|H_q u\|\le(\sqrt t+3 L_q)\sqrt{D_B(u)}.       \tag{4}
$$
Indeed the symmetrized coefficient calculation of §2 gives
$\|H_q u\|^2\le\|H_{q^2}u\|\sqrt{tD_B(u)}+9L_q^2D_B(u)$.
Take the supremum $Y$ of the ratio of the two sides of (4) over all such windows at fixed nonconstant $u$. It is finite by $t>0$ and finiteness of the box. Since $L_{q^2}\le2 L_q$, the squared ratio is bounded by
$[Y(t+6\sqrt t L_q)+9L_q^2]/(\sqrt t+3L_q)^2\le\max(1,Y)$.
Thus $Y\le1$.

Let $P_I$ be conditional expectation off all core links. Pair $H_q u$ with $(I-P_I)u$ for $q_i=w_{zi}/w_{\max}$. This gives
$$
 D_z^w(u)\le w_{\max}(\sqrt t+3L_q)\sqrt{D_B(u)}\|(I-P_I)u\| .
$$
Here $L_q\le 2\alpha/\cos(\alpha/2)$, $\alpha=\pi/(4R+1)$, by telescoping two coordinates. Hence on the local band the sufficient test
$\|(I-P_I)u\|^2\le D_B(u)/(10^5 t)$
implies PC227 (2) for large $m$. Indeed $Mw_{\max}/W\to324\pi^4/1024<31$ and $L_q/\sqrt t\le0.016$ eventually. This asks only how well a **slow** reading can be predicted from the annulus, with error scaled by its actual cost. A general Poincaré inequality inside for every annular pin would be stronger and is not assumed. The prediction error bound is open.
