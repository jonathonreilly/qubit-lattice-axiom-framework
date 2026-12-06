## Repo search

FINISH 1804, SU2 rung SW-e. Research at lane commit **89257358d984**. The row-specific prior and check 1800 are absent at this pin.

- I searched Markdown and TeX on **origin/main** (8b11ae2bb95e), **pr/10114** (f76f6c649cff), **pr/10133** (89faef229ff6), **pr/10134** (1e70c7211a2c) and **pr/10141** (c73ad7b177d9). “Second well”, “centre/center-frustrated ring”, “chimney-well”, “staple cancellation” and “SW-e” gave no hits. A method search paired “frozen exterior” with Wilson, Hessian or staple, and “staple” with strict, Hessian or plaquette block. A second pass for staple with square completion, affine transport or sums of squares also gave no hits for this method.
- **CITED.** “Regular critical orbit” found Bałaban's small-data orbit bound in main and PR 10141, `research/ym4d/library/out-l17.md` (main line 138). Their `st1-r4.md`, Lemma 5, gives the canonical representative under A1/F0/REG. Their `assembly-status.md`, `open-registry.md` and `ym4-assembly.md` record these hypotheses and consequences. Soft-route `BALABAN_EXTRACT.md:186` on PRs 10114 and 10133 quotes uniqueness for small coarse curvature. Main's `research/mass-gap/library/gap-twist-port.md:171` asks for the corresponding orbit on a twisted small-field region. Each requires regularity or a constraint. PR 10134 yielded no relevant hit.
- **CITED.** Sussman and Alpoge, with Claude and Codex, define the finite-bond Wilson conditional law at outline 2094–2110. At 3811–3824 and 9660–9665 they seek and state uniqueness “among regular critical orbits in a specified larger neighborhood”. The index lists A1 as an obligation and Theorem 1 as sketched. CA-I 35144–35193 cites Bałaban's minimal orbit for regular data. These are different variational problems. [Index 02](sa-index/chunk-02.md) · [Index 04](sa-index/chunk-04.md) · [Index 09](sa-index/chunk-09.md) · [Obligations](sa-index/obligations.md#L220) · [Bałaban source record](lit-balaban.md)
- **CITED.** Row 1753 (Fable, check 1757) gives a lower well at coarse holonomy $-1$. Row 1783 (Neon, check 1786) gives one with a frozen bottom face at $-1$. Their Lean theorems prove strictness and a height gap at the printed fixed staples. Row 1794, Theorem B, bounds each planar escape barrier by twice the sum of the eight boundary norms. Its REG test puts a rough link at either maximum. Its TW estimate prices a specified near-centre face. Row 1797 (6) covers both printed examples. None supplies necessity. The November 8 digest concerns earlier obligations. The registry search found no competing owner. Row 1801 owns sheet weights and persistence of the printed chimney. [WELL](../lean/well/WellCert.lean#L1041) · [Check 1757](gap-cont-wellsearch-fable-check-astra62.md) · [CHIMNEY-WELL](../lean/well/ChimneyCert.lean#L839) · [Check 1786](gap-o1step-neon-check-opus.md#L52) · [Row 1794](gap-su2-wells-fable.md) · [Mark (6)](gap-su2-cell2-astra62.md#L117) · [Prior search](prior/repo-search-2026-11-08.md)

## Two counterexamples

**PROVED by hand.** With the exterior frozen, **both blocks have a strict non-global local maximum with every fine plaquette trace positive**. Write $c(U)=\operatorname{Re}U=\frac12\operatorname{Tr}U$ for a unit quaternion. The table uses plaquette units $b=1$ in 4D. Each result fixes all twelve free links at 1 at the lower well. A rational competitor has larger action with the same exterior.

| Block | Fine traces on the entire lattice | Outer staple norms at the well | Coarse data |
|---|---|---|---|
| $L_c=2$, planar | $c(U_p)>1/3$ in the explicit example. A rational family has $\inf_p c(U_p)\to1$. | 5 on each boundary link and 4 on each spoke, all at their caps | Flat coarse field |
| $L_c=4$, interior chimney | $c(U_p)\ge\gamma^2>0$, with $\gamma=20000/100000001$ | $>\sqrt{219}/5$ on each bottom vertical, 4 on each top vertical, $>\sqrt5$ on each middle edge | $W_c=V_c=1$ on every coarse path |

Each Hessian estimate below is a square identity or a scalar inequality. The proof uses exact quaternion algebra on products of spheres. The two older Lean certificates supply comparison cases. Their recorded trusted base is the Lean kernel, core and Mathlib with `propext`, `Classical.choice` and `Quot.sound`. The new certificates have hand proofs. A Lean replay and a second reading remain outstanding. [WELL kernel record](gap-cont-well-lean-astra62.md) · [CHIMNEY-WELL kernel record](gap-chimney-lean-astra62.md)

## The planar block

**PROVED.** Use row 1753's cyclic orientation, $i=1,2,3,4$. The eight boundary links are $A_i,B_i$, and $S_i$ are the four spokes. The Wilson face and blocking path are $P_i=S_i B_i A_{i+1}\bar S_{i+1}$ and $W_i=A_iB_i$. The action sums $c(P_i)+a\,c(\bar V_i W_i)$ and the twelve terms $\langle f_l,U_l\rangle$, where $\langle x,y\rangle=\operatorname{Re}(x\bar y)$. Reversing a link conjugates its quaternion. [Row 1753, block and reduction](gap-cont-wellsearch-fable.md#L20)

Put $X_i=A_i,\ Y_i=\bar B_i,\ q_i=\bar V_i$. The coarse term is $a\langle q_iX_i,Y_i\rangle$. First choose both physical boundary fields on edge $i$ to be $a(1-V_i)$. Up to a constant the edge contribution is

$$
 -\tfrac a2 |(Y_i-1)-q_i(X_i-1)|^2 .
$$

Expansion gives fields $a(1-\bar q_i)$ on $X_i$ and $a(1-q_i)$ on $Y_i$. With positive real spoke fields, maximizing the spoke and fine terms gives $S_i=1,\ Y_i=X_{i+1}$ whenever all attain equality.

Choose unit $Q_0=Q_4=1,Q_1,Q_2,Q_3$, with $Q_0,\ldots,Q_3$ spanning $\mathbb R^4$. Set $q_i=Q_i\bar Q_{i-1}$. The simultaneous equality points have $X_i=1+Q_{i-1}d$, with $2\operatorname{Re}(Q_jd)=-|d|^2$ for $0\le j\le3$. There are exactly two. Indeed, the four independent rows determine a unique $w$ with $\operatorname{Re}(Q_jw)=1$. Then $d=-|d|^2 w/2$, so $d=0$ or $d=-2w/|w|^2$. Both attain the upper bound. A small real change to the boundary fields splits their heights.

### Rational data and physical exterior

**PROVED by hand.** Work in plaquette units, $b=1$. Let $m=2d-3$ be 5 in four dimensions or 7 in five. All eight boundary sums have norm $m$. Every spoke sum has norm $m-1$.

Take $u=24/25,\ v=7/25,\ C=v^2-u^2,\ r=2uv=336/625>1/2$. Put $P=C+r\,\mathrm i,\ T=C+r\,\mathrm j$. Use the prefixes

$$
 (Q_0,Q_1,Q_2,Q_3,Q_4)=(1,P,TP,T,1).
$$

The four quotients $q_i=Q_i\bar Q_{i-1}$ are $P,T,T\bar P\bar T,\bar T$. All have real part $C$. Write $q_i=C+r n_i$, with $n_i$ unit imaginary. The four prefixes span real four-space. $Q_1,Q_3$ supply $\mathrm i,\mathrm j$, and
$Q_2=C^2+Cr(\mathrm i+\mathrm j)-r^2\mathrm k$ supplies $\mathrm k$.

Take $\tau=10^{-8}$, $D=(1-\tau^2)/(1+\tau^2)$, $E=2\tau/(1+\tau^2)$. Put

$$
 u'=uD-vE,\qquad v'=vD+uE,\qquad
 a=m v'/r,\qquad \epsilon=m E/v.
$$

Both $(u,v)$ and $(u',v')$ have unit length. Use $V_i=\bar q_i$ and $g_i=u'+v'n_i$. The two boundary fields on edge $i$ are $m g_i$. In fact $m g_i=a(1-V_i)-\epsilon$, since $(1-C)/r=u/v$ and $uv'/v-u'=E/v$. Put $f_{S_i}=m-1$. All data are rational. All free fine links at the proposed lower maximum equal 1.

Use the physical collar of row 1753 W1, checked in row 1757. In the orientation of each boundary link, give each of its $m$ far links the value $g_i$ that yields that staple. Reverse the value when the link orientation calls for it. The far links are distinct and none is a side link. Every other fine link on the lattice is 1. This gives the stated boundary and spoke sums. It defines even the plaquettes wholly outside the block. Every oriented fine link has real part at least $u'$. For any four factors the chord bound is $|U_p-1|\le4\sqrt{2(1-u')}$, by telescoping and unit norms. Hence

$$
 c(U_p)\ \ge\ 1-16(1-u')\ >\ 1/3\qquad\text{on every fine face}.
$$

Indeed $u-u'< 2\tau^2+2\tau<1/600=u-23/24$. The four internal plaquettes equal 1. At coarse corner $i$ assign the site value $Q_{i-1}$ and extend these values by 1 to other coarse sites. The pure gauge on each oriented edge is the initial site value times the inverse final value. It gives $V_i=Q_{i-1}\bar Q_i$ and every coarse plaquette equals 1.

### Strictness and height

**PROVED by hand.** Use imaginary quaternion tangents $x_i,y_i,z_i$ to $X_i,Y_i,S_i$ at 1. At $\epsilon=0$, take the boundary fields $a(1-V_i)$ at the same $a$. The negative Hessian has quadratic form

$$
 L=\sum_{i=1}^4\left(a|y_i-q_i x_i|^2+
 |z_i-y_i+x_{i+1}-z_{i+1}|^2+(m-1)|z_i|^2\right).
$$

The second square follows from $1-\operatorname{Re} P_i=|1-P_i|^2/2$ for the oriented face $P_i=S_i\bar Y_i X_{i+1}\bar S_{i+1}$. Each residual vanishes at the identity. Subtracting $\epsilon\operatorname{Re}(X_i+Y_i)$ leaves its gradient zero and changes the negative Hessian to $L-\epsilon\sum_i(|x_i|^2+|y_i|^2)$.

Here $v'-v=E(u-v\tau)>0$ and $a>m v/r=m/(2u)>1$. Write $R=\sqrt L$. Each pair residual has norm at most $R$, each face residual at most $R$, and $|z_i|\le R/2$. Thus $|x_{i+1}-q_i x_i|\le3R$. Iterating gives $|x_{j+1}-Q_jx_1|\le 3jR$ for $0\le j\le3$. Since $x_{j+1}$ is imaginary, $|\operatorname{Re}(Q_jx_1)|\le9R$. Write $x_1=X\mathrm i+Y\mathrm j+Z\mathrm k$. The rows $Q_1,Q_3$ give $r|X|,r|Y|\le9R$. The row $Q_2$ gives $r^2|Z|\le27R$. Hence $|x_1|\le45R/r^2$, $|x_i|\le54R/r^2$ and $|y_i|\le55R/r^2$. In particular

$$
 \sum_i(|x_i|^2+|y_i|^2)\le 25000 L/r^4 .
$$

Also $L=0$ forces all tangents to vanish. Since $m\le7,\ E<2\tau,\ v=7/25$, we have $\epsilon<50\tau<1/400000<r^4/25000$. The perturbed Hessian is strictly negative in all 36 directions.

For the higher point use $w$ from the square identity. Explicitly

$$
 w=1+\frac{C-1}{r}(\mathrm i+\mathrm j)+\frac{(1-C)^2}{r^2}\mathrm k .
$$

Multiplication gives $\operatorname{Re}(Q_jw)=1$ for all four rows. Set $s=-2w/|w|^2,\ X_i=1+Q_{i-1}s,\ Y_i=1+Q_i s,\ S_i=1$. These are unit rational quaternions and every unperturbed square is again zero. Each of the eight boundary real parts equals $1-2/|w|^2$. Since $|w|^2=(1+(u/v)^2)^2=1/v^4$, the exact height gain is $16\epsilon v^4>0$. The negative Hessian and this strict comparison certify the claimed well with one fixed exterior.

### What the thresholds allow

**PROVED.** The planar example rules out every uniform centre threshold $\delta_*<2$, even with boundary staples at their caps. To see the quantifier, use any rational $t\in(0,1/8)$ and replace $(u,v)$ by $((1-t^2)/(1+t^2),\,2t/(1+t^2))$. Use the same prefixes and take $\tau=v r^4/10^7$. Then $\epsilon<2m r^4/10^7<r^4/25000$. The proof above applies for every such $t$. As $t\downarrow0$, $u'\to1$. The lower bound $1-16(1-u')$ tends to 1 on the entire lattice. All stiffnesses are finite, and $a\to m/2$. Here the ratio $a/b$ varies with $t$. The fixed example uses $a/b=m v'/r$. Multiplying all coefficients by a positive Wilson coupling $b$ multiplies the height gap by $b$.

**PROVED at a fixed stiffness.** The same obstruction occurs at $a/b=m/2$ with staple norms tending to the cap. Keep the rational prefixes and the higher point. In units $b=1$ put $a=m/2,\ \epsilon=r^4/10^6,\ f_i=a(1-V_i)-\epsilon$ on each boundary pair. Then $\epsilon<r^4/25000$, so the same Hessian and height proofs hold. Before the tilt the norm is $m u$ and the real part is $m u^2$. For small $t>0$ the tilt reduces the norm, so $|f_i|<m$ and $|f_i|\to m$.

For an explicit exterior put $p=f_i/|f_i|$, $h_0=(|f_i|-1)/(m-1)$. Use one far link $p$ and $(m-1)/2$ pairs $h_0p\pm\sqrt{1-h_0^2}\,p\mathrm i$. They are unit and sum to $f_i$. The sum of their real deficits is $m-\operatorname{Re}f_i=m v^2+\epsilon$, so each individual deficit is at most this large. The chord bound gives $c(U_p)\ge1-16(m v^2+\epsilon)\to1$ everywhere. This fixed-stiffness version has rational staple sums and algebraic far links. The displayed maximum-cap certificate has rational far links as well.

At the lower maximum $W_i=A_iB_i=1$, so the kernel mismatch has trace $c(V_i^{-1}W_i)=C$. It approaches $-1$ in the family. A site gauge can make every coarse link 1, since the coarse field was extended as a pure gauge. It preserves that mismatch, all plaquette traces, staple norms and action values. Extend the coarse site gauge to the fine sites to make this change in the conditional action. Thus the flat-$V$ question R4 of row 1753 has a positive answer.

## The chimney

Work inside row 1783's $L_c=4$ cell. The bottom and top vertical links are $A_i,B_i$. The middle horizontal edges are $M_i$. Read the four corners in cyclic order, starting at $(1,1)$, then $(2,1),(2,2),(1,2)$. Freeze everything else. The bottom, top and middle words are

$$
 A_iM_i\bar A_{i+1}\bar H_i^{\rm bot},\qquad
 B_iH_i^{\rm top}\bar B_{i+1}\bar M_i,\qquad M_1M_2M_3M_4 .
$$

Their real parts enter with weight 1. The twelve outer fields enter as $\sum_l\langle f_l,U_l\rangle$. No free link meets a coarse path, so every blocking stiffness gives the same conditional action. [Row 1783 §3.1](gap-o1step-neon.md#L56) · [Geometry check](gap-o1step-neon-check-opus.md#L52)

First take $q=(\mathrm i,\mathrm j,\mathrm i,-\mathrm j)$, $H_i^{\rm bot}=\bar q_i,\ H_i^{\rm top}=1$. Both frozen rings have product 1. Take $h=13/5$ and the reference fields

$$
 f_{A_i}=h+q_i-q_{i-1},\qquad f_{B_i}=4,\qquad f_{M_i}=2+q_i .
$$

We first prove the result at these fields. We then give one rational exterior that makes the fine traces strictly positive.

### Strictness of the reference well

**PROVED.** Let $x_i,y_i,z_i$ be the imaginary tangents of $A_i,B_i,M_i$. Write $N_i x=q_i\times x$ on imaginary quaternions. The bottom words are $\operatorname{Re}(q_i A_iM_i\bar A_{i+1})$. Their first derivative is $-\sum_i[(q_i-q_{i-1})\cdot x_i+q_i\cdot z_i]$. The outer fields cancel it. The top and middle words are at the identity. In exponential coordinates the negative Hessian is

$$
 \begin{split}
 h\sum_i |x_i|^2-2\sum_i(N_i x_i)\cdot x_{i+1}
 +2\sum_i z_i\cdot N_i(x_i+x_{i+1})
 +2\sum_i |z_i|^2\\
 {}+\sum_i|y_i-y_{i+1}-z_i|^2+4\sum_i|y_i|^2
 +\left|\sum_i z_i\right|^2 .
 \end{split}
$$

Indeed $\operatorname{Re}(q_i xy)=-q_i\cdot(x\times y)$ for imaginary $x,y$. Insert successively $x_i,z_i,-x_{i+1}$ to get the three bottom cross terms. Each pure second derivative of a bottom word vanishes since $\operatorname{Re}q_i=0$.

In the product Euclidean norm, $\|(y_i-y_{i+1})_i\|\le2\|y\|$. Thus the two terms containing $y$ total at least $\|z\|^2/2$, by the triangle inequality and $(a+b)^2\le2(a^2+b^2)$. Complete the square in $z$ with coefficient $5/2$. The remaining lower bound is

$$
 h\sum_i |x_i|^2 -2\sum_i(N_i x_i)\cdot x_{i+1}
       -\lambda\sum_i |N_i(x_i+x_{i+1})|^2,\qquad \lambda=2/5 .
$$

On edge $i$ put $e=\mathrm k,\ p_i=e\times q_i$. In $q_i^\perp$, the two endpoint projections are $s p_i+Ue,\ t p_i+We$. At each vertex the two incident $p$'s are orthogonal horizontal unit vectors. Allocate the horizontal squares to their edge and half each vertical square to each incident edge. The contribution of one edge is

$$
 h(s^2+t^2)+(h/2)(U^2+W^2)-2(sW-Ut)
        -\lambda[(s+t)^2+(U+W)^2].
$$

Put $S=s+t,\ T=s-t$. Their quadratic coefficients are $(h-2\lambda)/2$ and $h/2$, both positive. Minimizing over $S,T$ leaves

$$
 \left(h/4-\lambda-1/(2h)\right)(U+W)^2
 +\left(h/4-1/(2(h-2\lambda))\right)(U-W)^2
 =\tfrac{3}{52}(U+W)^2+\tfrac{67}{180}(U-W)^2.
$$

Thus equality requires $U=W=s=t=0$ on every edge. The lower bound is positive for every nonzero $x$. If $x=0$, the original formula contains $2\|z\|^2+4\|y\|^2$ and squares. This proves strictness in all 36 directions.

### A higher rational point

**PROVED.** Set $B_i=1$ and take $2A_i$, in order, to be

$$
 1+\mathrm i+\mathrm j-\mathrm k,\quad
 1-\mathrm i+\mathrm j+\mathrm k,\quad
 1+\mathrm i-\mathrm j+\mathrm k,\quad
 1-\mathrm i-\mathrm j-\mathrm k .
$$

These unit links obey $A_{i+1}-1=q_i(A_i-1)$. At $M_i=1$ the bottom words and $A$ fields with real part 2 are the four pair squares from the first construction, with $X_i=A_i,\ Y_i=A_{i+1}$. The two fields at a vertex sum to $2+q_i-q_{i-1}$. Thus at real part 2 this point ties the identity. Increasing that part to $13/5$ costs $4(13/5-2)(1-1/2)=6/5$.

At this point the four bottom fields for $M_i$ are $\overline{\bar A_{i+1}q_i A_i}=(-\mathrm k,-\mathrm i,\mathrm k,-\mathrm i)_i$, by quaternion multiplication. Add the imaginary part $q_i$ of the outer field. The resulting vectors are

$$
 b_1=\mathrm i-\mathrm k,\quad b_2=-\mathrm i+\mathrm j,\quad
 b_3=\mathrm i+\mathrm k,\quad b_4=-\mathrm i-\mathrm j .
$$

Put $M_i=\rho+\eta b_i,\ \rho=47/51,\ \eta=14/51$. These are unit since $47^2+2\cdot14^2=51^2$. The side and outer terms gain $4[3(\rho-1)+2\eta]=64/51$. The linear part in $M_1M_2-\overline{M_3M_4}$ vanishes since $\sum b_i=0$. Both pair products have the same scalar part, and $b_1\times b_2+b_3\times b_4=2\mathrm i$. The middle face therefore loses $2\eta^4$, half the squared norm of that difference. The total height gain is

$$
 14/255-2(14/51)^4>14/255-2/81>0.
$$

This compares two rational points with the same exterior.

### A single exterior with positive fine traces

**PROVED.** Set $\ell=1/10000,\ \gamma=2\ell/(1+\ell^2),\ \sigma=(1-\ell^2)/(1+\ell^2)$. Then $\gamma^2+\sigma^2=1$ and $0<1-\sigma<\gamma<1/5000$. Use $z=x_3,\ t=x_4$. The active square has $t=2$ and heights $z=1,2,3$. Set $H_i^{\rm bot}=\gamma-\sigma q_i$ and $H_i^{\rm top}=1$. Give the following values to the far links, each oriented parallel to its free link.

| Free edge | Far links | Staple sum |
|---|---|---|
| $A_i$ | In the two planar outward directions take $(4+3\mathrm k)/5$, $(4-3\mathrm k)/5$, in coordinate order. At $t=2\pm1$ take $D_i^\pm=[1+\gamma+\sigma(q_i-q_{i-1})\pm(1-\gamma)\mathrm k]/2$. | $h+\gamma+\sigma(q_i-q_{i-1})$ |
| $B_i$ | All four are 1. | 4 |
| $M_i$ | Its outward planar translate at $z=2$ is $\gamma+\sigma q_i$. Both transverse translates are 1. | $2+\gamma+\sigma q_i$ |

Every other link, including the twelve free links at the well, equals 1. Check 1786 gives disjoint far links and identity side links for these placements. The $D_i^\pm$ are unit since $(1+\gamma)^2+2\sigma^2+(1-\gamma)^2=4$. The squared norms on $A,B,M$ are $219/25+(26/5)\gamma-\gamma^2,\ 16,\ 5+4\gamma$, respectively. Set every coarse link to 1. Every straight coarse path also has product 1.

At the identity the imaginary terms still cancel, now with factor $\sigma$. The new bottom contribution is the reference one times $\sigma$, plus $\gamma\operatorname{Re}(A_i M_i\bar A_{i+1})$. The added word attains its maximum there. The real pins increased. The top and middle terms also attain their maxima there. Thus the new negative Hessian dominates $\sigma$ times the positive definite reference form. A bottom coefficient changes in norm by less than $2\gamma$, an $A$ field by less than $3\gamma$, and an $M$ field by less than $2\gamma$. The conditional action at any point changes by less than $28\gamma$, apart from a common constant. The same rational competitor therefore gains more than $1/40-56/5000>0$, since $14/255-2/81>1/40$.

To check $c(U_p)\ge\gamma^2$ on the entire lattice, classify a face by its plane. Use an embedded collar as in rows 1757 and 1786.

- **Horizontal faces.** At bottom height all four edges differ by less than $2\gamma$ from their reference values. The bottom product has trace at least $1-(8\gamma)^2/2$ by telescoping. A neighbouring square has only one changed edge. At middle height the four outward translates are separated, with at most one per unit square. A single changed edge gives trace $\gamma$.
- **Faces through the fourth axis.** Such a face compares two parallel links. For horizontals at most one differs from 1. For verticals the changed links at $t=2$ lie outside the corners. Those at $t=1,3$ lie on the corners. Hence at most one differs from 1, with real part at least $\gamma$.
- **Vertical faces at $t=1,3$.** Horizontal links are 1. Two $D_i$'s in a slice have the same $\mathrm k$ component. Their dot product is at least $[(1+\gamma)^2+(1-\gamma)^2-2\sigma^2]/4=\gamma^2$. Each has real part $(1+\gamma)/2$.
- **Vertical faces at $t=2$.** The square edges at bottom height and the outward translates at middle height have disjoint projections. Thus at most one horizontal factor differs from 1. All vertical factors belong to $\operatorname{span}(1,\mathrm k)$. Their comparison has trace at least $(16-9)/25=7/25$. If the horizontal edge changes, its $\operatorname{span}(\mathrm i,\mathrm j)$ component contributes zero. Its scalar part leaves at least $7\gamma/25>\gamma^2$. All untouched faces have trace 1.

## The circle and five dimensions

**PROVED, planar circle.** Use the same $b,a,m,u,v,D,E$, replace quaternions by unit complex numbers, and take the prefixes $(1,P,1,P,1)$, $P=C+r\mathrm i$. Every quotient has real part $C$. The square identity, collar, face bound and tilt apply on the circle. The conjugate pair in the fixed-stiffness construction also lies on that circle. The two distinct constraints $\operatorname{Re}w=\operatorname{Re}(Pw)=1$ have the solution $w=1+(C-1)\mathrm i/r$. They impose both real coordinates. There are exactly two global maxima before the tilt, and the higher witness gains $16\epsilon/|w|^2$ after it. The Hessian estimate now needs only $r|X|\le9R$ for $x_1=X\mathrm i$. The same strict bound follows. This choice matches each edge angle and staple norm. The quaternion axes in the four-dimensional real span have no literal circle image.

**PROVED, circle chimney.** Use the same Wilson coefficient, the same $\gamma,\sigma$, and let $n_i=(\mathrm i,-\mathrm i,\mathrm i,-\mathrm i)_i$ in the complex plane. Put $g_i=\gamma+\sigma n_i$. Take the bottom ring $\bar g_i$, top ring 1 and the lower configuration all 1. At each corner set both planar far verticals of $A_i$ to $g_i$. Its two transverse far verticals are 1. Put $g_i$ on the outward translate of $M_i$, and $\bar g_i$ on the same projected edge at bottom height. This last edge is fully frozen, outside all three-link staples. All other links are 1. The fields on $A,B,M$ are $2+2g_i,\ 4,\ 2+g_i$. All their norms exceed 2. The bottom first derivatives cancel against the imaginary field terms. The circle Hessian has negative face squares with coefficients $\gamma,1,1$ on bottom, top and middle. Each real pin is positive. The lower point is strict. Take $A_i=n_i,\ B_i=1,\ M_i=(4+3n_i)/5$. The middle product is 1. Per corner the bottom, top, $A$-pin and $M$-pin gains sum to $(16\sigma-13)/5-4\gamma>0$.

Both frozen rings have product 1. In a horizontal bottom strip its two parallel assigned edges are equal. Other horizontal faces have trace 1 or $\gamma$, as do faces involving the fourth axis. In the active vertical layer the only adjacent pairs of outward far verticals project onto the four outward translates. Their face has product $g_i^4$ up to inversion, hence trace $1-8\gamma^2\sigma^2>0$. At a central edge only the bottom ring changes the face, and at other projected edges at most one vertical differs from 1. At the other heights each vertical face reads at most one nonidentity horizontal. Thus this circle twin has strictly positive traces everywhere as well.

**CITED.** At flux $\pi$ and zero boundary staples, the planar compact U(1) ring has exactly two global maximizing circles. The zero-staple circle chimney with bottom $-1$ and top 1 also has two global wells. The positive-trace circle examples above use different exteriors. [Check 1757](gap-cont-wellsearch-fable-check-astra62.md#L25) · [Check 1786](gap-o1step-neon-check-opus.md#L130)

**PROVED, 5D SU(2).** For the planar block set $m=7$ throughout. This gives boundary and spoke norms 7 and 6 and arbitrarily flat fine plaquettes. One can also lift *either* 4D certificate at its original numerical couplings. Copy the 4D configuration to all slices of a fifth periodic axis. Use an even torus of side at least four along this axis. Gauge-transform its two neighbours of the central slice by 1 on even sites and respectively $h_+,h_-$ on odd sites. Set all fifth-direction links to 1. Freeze the copies when the central twelve links vary.

Take $h_\pm=\pm\mathrm j$ first. Within each slice all plaquette traces agree with the original ones. A face between a changed and an unchanged slice compares $U$ with its gauge transform. Only the gauge at the odd endpoint acts. Cyclicity of the trace gives $\operatorname{Re}h_\pm=0$. Between unchanged slices the cross trace is 1. At a free link the original value was 1. Its two new staples are opposite, so the 5D conditional action agrees exactly up to a constant.

For strictly positive traces use $h_\pm=\kappa\pm\nu\mathrm j$, with $\kappa=2t/(1+t^2)$, $\nu=(1-t^2)/(1+t^2)$. For a rational lower bound $G>0$ on the height gain choose $t=\min(1/100,G/200)$. The new cross traces are $\kappa$ or 1. The two new staples add the fixed field $2\kappa$ to each free link, which strengthens the negative Hessian. The higher point loses at most $48\kappa<G$. The argument works in U(1) with $\mathrm i$ in place of $\mathrm j$.

## What the marks cover

**PROVED.** Every near-centre mark $c(U_p)\le-1+\delta_*$ with $\delta_*\le1$ misses both positive-trace examples. At the stated resolution the $L_c=2$ boundary test reads all eight norms at their caps. The chimney has every vertical norm above $15/8$. Its bottom also has trace above $-1/2$. The strict inequalities hold on open sets. The Hessians give nearby lower critical points by the implicit function theorem. Continuity preserves the higher comparisons and any staple cut strictly below the displayed norms. At finite volume and finite couplings the Wilson and soft-kernel densities are positive. Such open sets of exteriors have positive probability. This argument applies to both twins.

Row 1797’s full mark (6) can miss a planar well at each fixed cutoff. Fix a finite lattice, finite flow times and a finite set of inspected meshes. Along the planar family the entire *fine* field tends to 1 before any gauge change. Each free-box Wilson flow is a smooth finite-dimensional flow and fixes the identity. Its finite-time paths and their link products depend continuously on the initial links. At the identity each of the eight planar outer sums has norm $2d-3$, and every chimney bottom has trace 1. All rejection inequalities have strict slack. Finitely many reads therefore give $C^+=0$ for sufficiently small rational $t$, on the circle and in both SU(2) dimensions. The choice can depend on the cutoff. At the fixed chimney example the face count decides the **bare** test $D_a=0$. [Definition of the flow](gap-su2-cell2-astra62.md#L21) · [Mark (6)](gap-su2-cell2-astra62.md#L117)

**ARGUED.** Row 1794's centre-class weight can still be used for that class. To use it for all wells would require a bound on the exteriors missed here. Their open-set property gives no order-one upper bound or signed period estimate. The group and dimension comparisons give the same obstruction. The purity test calls for a signed estimate that distinguishes those laws. [Crux card §3](gap-purity-crux-card.md#L42)

As a cross-check, exact Python fractions evaluated the original oriented planar action at both points. Direct differentiation of the words gave zero tangent gradient and 36 positive pivots in each SU(2) block, and 12 in each circle block. A separate lattice calculation evaluated all faces meeting the assigned chimney links at both points. It reproduced the positive gains and the lower face bounds in both groups. The written arguments establish strictness, height and the trace bounds by hand.

## Ladder update

**SW-e — PROVED counterexamples, author only.** Row 1753's R3 one-well condition (GUESSED) fails at flat coarse holonomy and maximal boundary staples. R4 has a flat-$V$ example. The planar family defeats every uniform $\delta_*<2$ and every 4D boundary threshold strictly below 5. This also holds at fixed $a/b=5/2$ with norms tending to 5. For the $L_c=4$ chimney the second certificate defeats the near-centre range $\delta_*\le1$ with all twelve norms above $\sqrt5$. Theorem B still bounds the planar barrier. Both results concern the twelve-link conditional blocks. A larger block with more free links has a different variational problem. The integrated weight of the newly exhibited exteriors is open.

RESULT: PROVED by hand from exact rational data for both frozen SU(2) blocks. Each has a strict lower well with positive fine plaquette traces and large staples. The planar staples reach their caps even as every fine trace tends to 1. The circle and 5D SU(2) admit the same failure of necessity.
