# CV56. A local variation at a balanced spatial split

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic56, with the polar displacement suggested by lead_max56. Same-family research argument. No independent or formal check, empirical premise or framework axiom. [Prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md) · [LR55](line55.md) · [SC55](star55.md). We test both local instability and its proposed use for the joint angle. The second test has an obstruction outside the Wilson family.

## 1. A single-site estimate with both adjacent rows arbitrary

Use the finite four-dimensional isotropic Wilson SU(2) slab with half trace, probability Haar, spatial torus side $n\ge4$, and fixed spatial end rows. Keep temporal links. At any free spatial link $u$, write $f_i$, $1\le i\le6$, for its three-edge staples in the orientation giving half trace $u\cdot f_i$. Let $A=f_1+\cdots+f_4$ use the spatial staples. Write $E$ for the event
$$
 u\cdot A\le 1/100,\qquad
 \exists h_0\in S^3\cap u^\perp,\quad \max_i|h_0\cdot f_i|\le1/64 .
$$
This event is measurable by compactness. Keep free only $u$, the twelve other edges of its four spatial plaquettes and the four temporal edges of its two time plaquettes. Uniformly conditional on **all other links**, for $\beta>0$,
$$
             \Pr(E\mid\text{others})\ \le\ 10000 e^{-\beta/4500}.          \tag{1}
$$
In particular one can pin both adjacent spatial rows. No condition on forces occurs in (1). The two temporal edges at **each** end of $u$ participate in the variation.

**Change of variables.** Fix a unit imaginary quaternion $J$. Set $h=Ju$, $T=1/8$. At signed time $t=\pm T$ move $u$ to $e^{tJ}u$. Give the three edges of each oriented spatial staple respective speeds $(a,b,a)=(1/8,1/5,1/8)$ and of each temporal staple $(w,0,w)=(1/16,0,1/16)$. The resulting speed sums are $r=9/20$ and $z=1/8$. For each staple $f_i=W_1W_2W_3$ (allowing inverted links), set
$$
  P_l=W_1\cdots W_l,\quad K_i=\operatorname{Im}(h\overline{f_i}),\quad
  P_l(t)=e^{t(v_1+\cdots+v_l)K_i}P_l ,
$$
where $v_l$ are its prescribed speeds. The new oriented link is
$P_{l-1}^{-1}e^{t v_l K_i}P_{l-1}W_l$ with $P_0=1$. Hence zero-speed links stay fixed, and each moving link follows a geodesic of speed at most $v_l$. No link variable is specified twice.

For the spatial staples use product Haar coordinates $(f_i,P_1,P_2)$, and for a temporal staple use $(f_i,P_1)$ at fixed $W_2$. Inversion and successive Haar translations justify these coordinates. For fixed original $u$, $f_i$ moves toward $h$ by polar angle change $\theta\mapsto\theta-t\lambda\sin\theta$, with $\lambda=r$ or $z$. Indeed $K_i f_i=h-(h\cdot f_i)f_i$. This is a diffeomorphism with angular derivative at least $1-T\lambda$. The sine ratio is at least $1-T\lambda$ by concavity, comparing to the segment toward either pole and using $\sin\theta\le\min(\theta,\pi-\theta)$. The ratios extend to the poles. The remaining partial products move by Haar translations conditional on $u,f_i$. Ordering $u$ first, then $f_i$, then the remaining coordinates gives Jacobian at least
$$
                      J_*=(1-Tr)^{12}(1-Tz)^6> 0.45 .
$$

**Gain.** Write $F$ for the sum of half traces of all affected plaquettes and $\Delta$ for its change averaged over the two signs of $t$. Suppose $|f_i\cdot h|\le d=1/20$ for every $i$. Put $k_i=|K_i|\in[\sqrt{1-d^2},1]$. The averaged new half trace on a central face is exactly
$$
       (u\cdot f_i)\cos T\cos(\lambda k_i T)
                +k_i\sin T\sin(\lambda k_i T).
$$
In units of $T^2/2$, the second term is bounded below by
$2(1-d^2)\lambda[1-(1+\lambda^2)T^2/6]$, using $\sin s\ge s-s^3/6$. For spatial faces replace $\cos(r k_i T)$ by $\cos(r T)$ at cost at most $r^2d^2$ per face in these units, by integrating $\sin s\le s$. Thus their first terms lose at most $(1+r^2)/100+4r^2d^2$ in sum. For the temporal first terms use $2(1+z^2)$ as an upper on loss. This uses $1-\cos T\cos L\le(T^2+L^2)/2$ for the small nonnegative angles here.

On any other face the second derivative has modulus at most the square of the sum of prescribed speeds of its edges, by the product rule and multiplicativity of quaternion norms. Thus this square bounds its sign-averaged loss in the same units. Each of the sixteen moving neighbors occurs on five such faces. Two occur together only for perpendicular spokes emanating from the same endpoint of $u$. Indeed a moved parallel edge can share another face with a spoke only if it touches that spoke, in which case their unique face is central. Distinct moved parallel edges have transverse distance at least two. Parallel spokes across the two endpoints share only central faces, and two perpendicular spokes must meet. At each endpoint there are four spatial-spatial pairs and eight spatial-temporal pairs. The extent $n\ge4$ prevents additional identifications. Hence the total other loss is at most
$$
 C=5(8a^2+4b^2+4w^2)+16a^2+32aw.
$$
Putting the estimates together, when $u\cdot A\le 1/100$,
$$
 \Delta\ge \frac{T^2}{2}\left[
  2(1-d^2)\!\sum_{\lambda=r,z}\!m_\lambda\lambda
   \left(1-\frac{(1+\lambda^2)T^2}6\right)
   -\frac{1+r^2}{100}-4r^2d^2-2(1+z^2)-C
 \right]
 =\frac{23560703}{104857600000}>\frac1{4500},                      \tag{2}
$$
where $m_r=4$ and $m_z=2$. With $w=0$ the analogous lower at $T\downarrow0$ for the bracket is negative. The temporal variation matters in this certificate.

Take $J$ uniformly on the imaginary two-sphere. On $E$, with probability at least $1/4096$, $h$ is within chord distance $1/32$ of a witness, by the cap area on $S^2$. Then $|h\cdot f_i|\le3/64<1/20$. Sign averaging and Jensen yield mean of $e^{\beta(F(t)-F)}$ over $J$ and the signs at least $e^{\beta/4500}/4096$ on $E$. For fixed $J,t$ its expectation under the conditional Wilson law is at most $J_*^{-1}$ by change of variables. This proves (1).

## 2. A local predictor and agreement with errors

At a free spatial link write $H,S,D$ for the full field, signed score and force of [LR55 §1](line55.md). Form a local exterior record $R=((f_i,b_i))_{i=1}^4$ with **only spatial** staples and the five-face fields of their opposite parallel links in those staple coordinates, so the four neighboring force norms are $|P_{f_i^\perp}(u+b_i)|$. None of $R$ reads the line of $u$ at any time. Define $W=2$ on $E$ or $S\le1/2$. Else take the maximum force norm over $u$ and the four opposite parallel links, multiply by $1024$ and cap at $2$.

For any two configurations, even with different pins away from the common free time, define
$$
   D_R(R,R')=\max_{1\le i\le4}(6|f_i-f_i'|+|b_i-b_i'|).
$$
Then deterministically
$$
     |u-u'|\ \le\ \max(W,W')+512D_R(R,R').                         \tag{3}
$$
Indeed suppose the separation $l=|u-u'|$ exceeds the right side. Write $v=(u-u')/l$ and $t_0=\max(W,W')/1024$. Comparing the forces shows
$$
  |P_{f_i^\perp}(u-u')|\le 2t_0+D_R(R,R')<l/512 .
$$
Here $|u'+b_i'|\le6$ and the difference of the two tangent projections has norm $\sqrt{1-(f_i\cdot f_i')^2}\le|f_i-f_i'|$. Thus $|P_{v^\perp}f_i|\le p=1/512$ and likewise for $f_i'$. Their signs along $v$ agree since $D_R<1/256$.

If three or more signs are positive, $A'\cdot v\ge2-4p^2$. As $H'\cdot v\le t_0$ by $S'>0$, $u'\cdot v=-l/2$ and the force bound, while $|H'-A'|\le2$,
$$
   -4p^2\le H'\cdot v\le t_0,\qquad
   |P_{v^\perp}H'|\le4p+2\sqrt{4p^2+t_0}.
$$
This contradicts $S'\ge1/2$. Exchanging copies excludes three negatives. In the balanced case $|A|\le4p+4p^2<0.008$. Choose a unit $h_0$ perpendicular to $u,v,f_5$. Then $|h_0\cdot f_6|\le t_0+|A|<1/64$ by $H=S u+D$. The four spatial projections are at most $p$. Thus $E$ occurs in the first marginal, also impossible. This proof needs no propagation. Omitting $E$ would fail even at zero force. Set all links to one except two opposite parallel spatial shifts set to $-1$ on the observed row. Compare $u$ and its two time neighbors all $+1$ against all $-1$. The record is the same, all forces vanish, both central scores are two and $|u-u'|=2$.

**Recovering one link.** There exists a $1024$-Lipschitz gauge-covariant map $\Phi$ from the record in the metric $D_R$ to the closed quaternion unit ball with $|u-\Phi(R)|\le2W$. For each of the four real coordinates take
$$
     F_k(R)=\inf_Z\big(u_k(Z)+W(Z)+512D_R(R,R(Z))\big)
$$
over local configurations $Z$ permitting every exterior. Each is $512$-Lipschitz. At a realized record $R(Z_0)$ the upper follows by taking $Z=Z_0$, and (3) gives the lower $u_k(Z_0)-W(Z_0)$. Project the four-coordinate map to the closed unit ball, which cannot increase distances. Finally average $G^{-1}F(GR)$ using probability Haar on the two endpoint gauges $G$, with $F$ now denoting the projected map. Both $f_i$ and $b_i$ in their common coordinates transform as $u$, by invariance of every face term. The metric and $W$ are invariant. This proves both bounds for the averaged map. This is an existence statement without a computational efficiency assertion.

**Uniform moment.** Let $c=1/(24\cdot1024^2)$ and $\beta\ge2$. For $0<\eta\le2$ the LR55 force and signed-score bounds and (1) imply
$$
 \Pr(W\ge\eta\mid\text{others})\le
    5\cdot2^{3/2}e^{-c\beta\eta^2}
    +e^{-\beta/50}+10000e^{-\beta/4500}
$$
conditional off the same 17 links as in (1). Those include the seven required by SC55 and its $I(1/2)>1/50$. Integrating the tail gives
$$
 E[e^{c\beta W^2/2}\mid\text{others}]
 \le 1+5\cdot2^{3/2}
      +(e^{-\beta/50}+10000e^{-\beta/4500})(e^{2c\beta}-1)<20
$$
by $e^x-1\le x e^x$ and $y e^{-s y}\le1/s$ for nonnegative $x,y$ and positive $s$.

For any coupling of two true slab marginals, take a common line and any set $I$ of common free times. Then
$$
 E\exp\left(\frac{c\beta}{8}\sum_{i\in I}
 (|u_i-u'_i|-512D_R(R_i,R'_i))_+^2\right)\le20^{|I|/2}.            \tag{4}
$$
Indeed within one parity class each $W_i$ is measurable off the 17 links at any other selected time. It reads only spatial links at times $i-1,i,i+1$ and crossings incident to $i$, while the 17 consist of spatial links at $i$ and its incident temporal edges. Successive conditioning thus multiplies the bound in that class. Apply (3), $\max(W,W')^2\le W^2+(W')^2$, then Hölder over the four classes of sample and parity. For LR55's conditional draws all record differences vanish. In a four-arc bridge one can pin both stride readings and resample inside the arcs. Then the same right side bounds the expectation of the exponential times the absolute product of any two unit $L^2$ readings of these pins, by conditioning and Cauchy. This does not protect arbitrary directions concentrated on events outside those conditioning bounds.

## 3. A control even with uniform, deterministic success on each line

Let $K$ be **any** symmetric positive semidefinite matrix with strictly positive entries on $q\ge2$ symbols. Write $K_-,K_+$ for its extreme entries. For $\beta\ge2$ set
$$
 \epsilon=\frac{e^{-2\beta}}{q-1}(K_-/K_+)^2,\qquad
 w(y\mid x)=\frac{\mathbf1_{x=y}+\epsilon\mathbf1_{x\ne y}}{1+(q-1)\epsilon}.
$$
Use the symmetric transfer on two symbols per row
$$
   T((x,y),(x',y'))=\sqrt{w(y\mid x)}\,K(x,x')\sqrt{w(y'\mid x')}.
$$
Writing $(Vf)(x,y)=\sqrt{w(y\mid x)}f(x)$ gives $V^*V=I$, $T^j=VK^jV^*$ for every $j\ge1$. Thus nonzero eigenvalues and positive integer heat traces agree exactly, including after Perron normalization. For every four-arc bridge the $x$ variables have the original bridge law, with conditionally independent $y$ labels on all free rows. Its angle is unchanged. In fact the conditional prediction is the original prediction applied after averaging the middle $y$ given the middle $x$, an $L^2$ contraction, and readings ignoring $y$ attain the old norm.

On either line given the other, at any free interior site the conditional probability of differing from the given symbol is at most $e^{-2\beta}$, even with all remaining links fixed. For the $x$ line the two adjacent matrix factors cost at most $(K_+/K_-)^2$, and for the $y$ line neither enters. For two independent line draws on the same exterior and **arbitrary, possibly different** endpoints, any specified $s$ sites all differ with probability at most $(2e^{-2\beta})^s$ by successive conditioning. Writing $D$ for the number of disagreements among $L$ interior sites yields
$$
         E e^{\beta D}\le (1+2e^{-2\beta}(e^\beta-1))^L
$$
by expanding a product. For the conditional endpoint kernel $Z$ on either line, put $U=Z(a,b)Z(c,d)$ and $W=Z(a,d)Z(c,b)$. Swap tails of a pair at the first equal interior value. This is a weight-preserving bijection on pairs with a meeting, since interactions are nearest neighbor. Thus
$$
             |U-W|/(U+W)\le(2e^{-2\beta})^L .
$$
For $L\ge1$ this also gives $|\log(U/W)|\le4(2e^{-2\beta})^L$. No exceptional exterior or cutoff-dependent waiting period is needed.

Take $K$ to be the symmetric two-state chain of [OF55 §4](outside55.md) at mesh $a=1/\lceil e^\beta\rceil$ and rate $g>0$. For stride $j=1/a$ its angle squared is $2x^2/(1+x^2)^2$ for $x=e^{-g}$, by the binary conditional mean $x$ times the neighboring sum divided by $1+x^2$ at stride scale. It passes a fixed margin at fixed $g$, losing it as $g\downarrow0$. For a gapless limit with simple vacuum apply this construction separately to rates $1/h$, $1\le h\le\lfloor\beta^2\rfloor$, and tensor. Conditional on one whole color, the other factors by $h$, so the log cross-ratio costs add. The heat and bridge angles use the original factors, with centered norm the maximum by tensoring the refresh operators. The $x$ cylinder laws tend to the product of independent fair refresh chains. Finite sign monomials form a complete basis with energies $\sum_{h\in A}1/h$. Only constants have zero energy and there is no positive lower edge. For the bounded reading $\sum_h2^{-h}x_h$ the squared waited norm is $\sum_h 4^{-h}e^{-2t/h}$. Its ratio after any further fixed positive wait tends to one since every finite initial segment loses to the next term. This is the simple-vacuum control of LR55 §4 with both colors now conditionally concentrated at **every** site.

Likewise the finite reversible rare gapped construction of [RC55 §1](rare55.md) admits this extension by taking $K$ in symmetric coordinates. Reversibility gives symmetry, the half-step square gives positivity and the reset gives strict entrywise positivity. Diagonal conjugation does not affect pinned bridge laws. Its adverse endpoint test, conditional on RC55's calculation, therefore survives both deterministic line estimates. These controls concern inference from conditional line estimates alone. They do not have Wilson plaquettes, nor exclude the use of further identities of the joint Wilson law.

**Context and diagnostics.** In addition to the prior searches, queries for SU(2) Wilson Hessians, cooling at saddle points and conditional staples led to Margarita García Pérez and Pierre van Baal, [hep-lat/9403026, (28)–(29)](https://arxiv.org/pdf/hep-lat/9403026). Their second variation at a critical point and that of the squared equation-of-motion functional provide context only. Here (2) is a finite change on the original action, independent of stationarity. No priority claim. [Code](critic56.py) · [output](CRITIC56.txt). The finite assignments and deliberately broken alternatives test the incidence, geometry and conditional line bounds on examples. They cannot certify a weak-coupling angle estimate.
