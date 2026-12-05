# Repo search

**CITED.** Row 1900, checkout `64b3a67e9`. I searched Markdown and TeX on `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`). “Ternary weak”, “exterior covariance tail”, the named row files and “signed regular coefficient” gave no hits on these refs. I also searched for conditional and posterior covariance, coarse covariance decay, weighted Schur bounds and the one-loop window.

- On main, `docs/SU2_TWO_REGION_BOUNDARY_RESPONSE_BOUNDED_THEOREM_NOTE_2026-11-08.md` (33)–(34) bounds exterior influence by $Q_\alpha/(1-Q_\alpha)$ times the exponentially weighted local oscillations. It assumes $q+8s_L\lambda^2<1$ for a soft kernel. The two-step soft law in `.claude/science/physics-loops/su2-gauge-aligned-response-20261108/parts/local-conditional-tail.md` (13)–(14) has a mixed derivative equal to a fourth cumulant with one terminal score. Both estimates retain the regional normalizer. The polar law has a different constraint.
- On PR 10114, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/CODEX_REVIEW_UNIV.md` at line 342 distinguishes decay of a classical background derivative from a quantum insertion bound. On PR 10141, `research/ym4d/library/fp1.md`, Lemmas 4 and 7, give the flat energy comparison and exponential inverse decay on coordinate restrictions. The interacting measure in (26) requires more. See also the [November 8 search, §§2, 9, 12](prior/repo-search-2026-11-08.md).
- Row 1878 gives the separated-score identity (17), longitudinal subtraction (18), and strip bound (22). Row 1870 gives $yC\preceq(256/19)I$ on its restricted class (4). Its (11) rules out a $32/\sqrt y$ linear-response bound for every norm-one old vertex. Its (12) gives $5488/y$ for one Wilson term with fixed law. Row 1860 gives the bare flat Gaussian link bound $15/y$ and defines the two-wave limit. These checked results leave the spatial sum in the interacting law open. [Exterior check](gap-weak-exterior-astra62-check-opus.md) · [Return check](gap-weak-return-astra62-check-opus.md) · [Step check](gap-weak-tool-astra62-check-opus.md)
- Rows 1868, 1880 and 1883 fix the bare coefficient and give the charged trace and an external integer enclosure. Row 1903 checks the quadrature proof with a correction. The grid comparison still needs a Lean kernel check. Row 1901 owns curvature convexity on a regular window. The registry's H-SF concerns formation in the account's presentation. I found no separate ownership of the polar score tail. The target-specific prior file is absent. [Bare coefficient](gap-weak-gauss-astra62.md) · [Charged trace](gap-weak-charged-astra62.md) · [Enclosure and its check](gap-weak-charged2-astra62-check-opus.md) · [Registry](open-registry.md)

**CITED.** Sussman and Alpoge's outline, written with Claude and Codex, uses an exponential of averaged logs in QC3. Its chart proof says “the conditional exterior forces and the clean-class law remain separate assertions”. Its Gaussian boundary argument identifies the additional exterior and nonlinear weights at 27105–27113 and 28206–28213. CA-I takes the moment of an already localized Hessian and quotes Bałaban's bound on partial sums of Gaussian increments. CA-II assumes a Hessian gap and a covariance representation for its window estimate. CA-III gives a constrained Gaussian covariance on a constant Abelian background. [Outline, QC3 and chart scope, 7976–7987 and 8383–8390](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L7976-L8390) · [Index](sa-index/README.md) · [Obligations](sa-index/obligations.md) · [CA-I, 3807–3832 and 3898–3932](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3807-L3932) · [CA-II, 83869–83907](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L83869-L83907) · [CA-III, 97224–97245](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L97224-L97245) · [Bałaban quotations](lit-balaban.md)

The method search also covered “polynomial preconditioner”, “finite-range whitening”, “polar Jacobian” with “polymer”, and relative plaquettes with “Mayer”. These combinations returned no match on the five refs. In this lane, the H-flip argument uses $C(s)^{1/2}$ and a Mayer expansion to transport a sign change. It gives no estimate for a singular polar face. On main, `research/ym4d/library/hm.md` at line 158 gives submultiplicativity for absolute weighted Schur sums of supplied kernels. [H-flip, §4.2](gap-mini-solve-as-opus.md)

## Result and proof plan

**PROVED by hand, author only.** At $V=1$ the full exterior score covariance satisfies row 1878 (26) for each bare $y\ge2^{512}$. Equation (11) gives the constants for all admitted rectangular tori. At the same height, (13) bounds the full covariance of the rooted relative plaquettes by $2I/y$. The result covers the first Wilson block. A repeat floor still requires estimates on the interacting parents that this block produces.

1. Use one Wilson plaquette for each independent group coordinate. Keep part of its quadratic bound at every field.
2. Change to independent Gaussian variables by a finite-range polynomial. Integrate each singular face factor in its own relative Haar variables.
3. Sum connected sets of cells. Insert the already integrated exterior scores to take the two magnetic limits.
4. Compare the signed first drop with row 1883 and the repeated-step budget.

## The bare Wilson fibre at the identity

Work on the untwisted rectangular 4D Wilson tori with fine periods divisible by three and at least nine. A ternary cell has 81 sites. Distances below are shortest periodic cell distances in the maximum norm. Use row 1878's internal tree, whose root paths change coordinates in increasing order. Fix its links by a gauge transformation equal to one at the root. On each outgoing face choose the analogous transverse tree. Use the same choices in every cell.

**CITED.** Row 1878 (2), (9), (15) gives the following positive integral at the prescribed field $V=1$. There are 136 internal group coordinates and 26 group coordinates on each of four outgoing faces per cell. Each is a difference on a tree. Its deficit $q(G)=1-\operatorname{Re}G$ is the deficit of a distinct Wilson plaquette. The base measure is product Haar on these 240 coordinates. The density is proportional to $e^{-y\sum_p q(U_p)}\prod_c J_c$. All widths of the torus use this same formula. [Exterior law and its pointwise convention](gap-weak-exterior-astra62.md)

Here is the choice of frames used below. An internal free link differs from its predecessor by a group coordinate. The predecessor is one step closer to the root in a displaced higher coordinate. The two transverse sides are tree links. Choose the quotient so that reconstruction only multiplies by the new coordinate. This takes at most three steps. Transport each crossing along the transverse tree to the two central endpoints, then to the roots. Write the transported crossing as $w_c s_e$, with $s_0=1$. The 26 successive quotients $s_f^{-1}s_e$ along the tree reconstruct each $s_e$ in at most three steps. Their deficits are single-cut plaquette deficits because common path segments cancel. These triangular products preserve product Haar. In these frames the face mean before normalization is $D_c w_c$. At $V_c=1$ put

$$
 u_c=D_c^{-1}1,\qquad w_c=u_c/|u_c|,\qquad
 J_c=|\det D_c|^{-1}|u_c|^{-4}.
 \tag{1}
$$

The exceptional matrices have zero mass in the pointwise law. Define the weight there to be zero. At fixed interiors the integral of $J_c$ in its 26 relative Haar variables is at most $K_0=7\cdot243^4/192<2^{32}$. To see the upper bound at this specified direction, average the angular density over caps about 1. Row 1878 (4)–(6) bounds that average with product Haar crossings, uniformly in the interiors. At each invertible $D_c$ the cap average converges to (1). Fatou gives the upper bound. The proof at every prescribed field in row 1878 applies in these transported frames. In particular, the singular event is invariant under the two cell-root rotations, which act transitively on the single output direction. [Haar angular bound and its check](gap-weak-exterior-astra62-check-opus.md)

**PROVED.** Set $G_a=\exp(x_a/\sqrt y)$ with $x_a\in\mathbb R^3$. Each cell vector $x_i$ now has dimension $n=720$. Apart from a constant, its Haar factors are

$$
 j_y(x)=\mathbf1_{|x|\le\pi\sqrt y}
 \left(\frac{\sin(|x|/\sqrt y)}{|x|/\sqrt y}\right)^2 .
 \tag{2}
$$

Indeed the radial Haar element is $(2/\pi)\sin^2 t\,dt$ with uniform angular direction. Thus $j_y(x)\,dx=(2\pi^2)y^{3/2}\,dG$ on the logarithm ball. On that ball $yq(G)\ge |x|^2/8$, by $\sin(t/2)\ge t/\pi$ and $\pi<4$. Reserve $a|x|^2/2$, $a=1/4$, from each selected plaquette. Every remaining action term is nonnegative. Outside the logarithm ball extend the selected remainder by zero. The cutoff in (2) makes this extension exact in the integral. For the other plaquettes use the actual group words everywhere, with $w_c=1$ on the null set in (1).

Write $L_p$ for the first derivative of the actual fine plaquette word at the flat point in *unscaled* logarithms. Its quadratic action is $|L_p x|^2/2$, since $q(U)=|U-1|^2/2$ for real unit quaternions. Put $K=\sum_p L_p^*L_p$. The 240 selected terms per cell give exactly the identity. In counting inner products,

$$
 I\preceq K\preceq M I,\qquad M=2^{30},
 \qquad K_{ij}=0\quad(d(i,j)>2).
 \tag{3}
$$

To check the upper bound, give each unscaled group logarithm speed at most one. Each internal link has speed at most three. Restoring a crossing from $w_cs_e$ uses at most four internal links on each side and three coordinate factors in $s_e$. The cost apart from $w_c$ is at most 27. Each path in the polar mean has at most eleven fine links and one crossing. Each term of $D_c$ thus has at most $10\cdot3+27=57$ unit factors to the left and right of its argument. At the identity its first derivative has norm at most 57. Inversion changes the sign and normalization projects onto the tangent space. Thus the speed of a crossing is at most 84. A plaquette has speed at most $4\cdot84=336$. A positive fine plaquette based in cell $i$ visits only cells in $i+\{0,1\}^4$. Reconstructing a crossing uses just its two endpoint cells. Thus the squared speed is at most $336^2$ times the sum of the squared input speeds in this forward cube. Sum over the 486 plaquettes based in a cell. A given cell belongs to at most 16 forward cubes. This gives (3), since $486\cdot16\cdot336^2<2^{30}$.

## A finite-range Gaussian change of variables

**PROVED.** Take $y\ge 2^{512}$. Put $h=\log_2 y$, $s_0=\sqrt M$, $q_0=(s_0-1)/(s_0+1)$ and $m=\lceil2s_0(h+1)\rceil$. Let $P_k(w)$ be the coefficient of $z^k$ in $(1-2wz+z^2)^{-1/2}$. Set

$$
 B=\frac2{s_0+1}\sum_{k=0}^m q_0^k P_k\!\left(\frac{(M+1)I-2K}{M-1}\right)-q_0^{m+1}I,
 \quad R=I-BKB,\quad \delta=y^{-2}.
 \tag{4}
$$

Here is the polynomial bound. Each $P_k$ has degree at most $k$ by the binomial series. For $w=\cos u$ factor the generating function into $(1-ze^{iu})^{-1/2}(1-ze^{-iu})^{-1/2}$. Its coefficient has modulus at most the coefficient at $u=0$, since the two binomial series have positive coefficients before their phases. At $u=0$ the product is $(1-z)^{-1}$, so $|P_k(w)|\le1$ on $[-1,1]$. For $\lambda\in[1,M]$ insert $w=(M+1-2\lambda)/(M-1)$ and $z=q_0$. The full series times $2/(s_0+1)$ equals $\lambda^{-1/2}$. Its unsigned tail is at most $q_0^{m+1}$ since $1-q_0=2/(s_0+1)$. The explicit subtraction in (4) gives

$$
 (2\sqrt M)^{-1}I\preceq B\preceq K^{-1/2}\preceq I,
 \qquad 0\preceq R\preceq4\sqrt M q_0^{m+1} I\preceq\delta I .
$$

In fact the eigenvalue error for $B$ is between zero and $2q_0^{m+1}$. Also $-\log q_0\ge2/s_0$, by integrating $2/(1-t^2)$ from zero to $1/s_0$. Hence $4s_0q_0^{m+1}\le4s_0 e^{-4(h+1)}\le y^{-2}$ for $h\ge512$. These bounds imply both displayed inequalities by squaring $\lambda^{1/2}B(\lambda)$. The ranges of $B$ and $R$ are at most $2m$ and $4m+2$.

Group plaquettes by their base cells. Assign a selected plaquette to the cell of its coordinate. This moves only single-cut terms within their endpoint cells. Each group's input stays within distance one and there are at most $486+240<1024$ terms per group. Let $V_i(x)$ be that cell's action after the reserve, including the factor $y$. Let $K_i$ be its remaining flat quadratic matrix. All $K_i\succeq0$, since each selected term now has coefficient $1-a$. Their sum is $K-aI$. Let $J_i(x)$ be the product of the 240 factors (2) and the four outgoing angular factors (1).

Change variables on the full real vector space by $x=B\zeta$. Use independent standard normal vectors $\zeta_i\in\mathbb R^{720}$ as the reference law. Up to a field-independent constant the *exact* bare posterior is this law times $\prod_i U_i$, where

$$
 U_i=J_i(B\zeta)\exp\left[-V_i(B\zeta)
       +\tfrac12 x^TK_i x+\tfrac12\zeta_i^T(R\zeta)_i\right].
 \tag{5}
$$

In fact the reference exponent, the last term in (5), and the quadratic terms sum to $-a\|x\|^2/2$. This restores the reserved action. The determinant of $B$ cancels from normalized expectations. Each $U_i$ reads independent reference cells within distance $r=4m+12$. The unbounded $J_i$ and every original plaquette stay in (5).

## The product estimate, including large fields

**PROVED.** Put $\theta=2y^{1/32}$, $\epsilon=2^{70}y^{-13/32}$ and $f_i=U_i-1$. For every subset $A$ of cells, including adjacent cells, the independent normal law in (5) satisfies

$$
 \mathbb E_0\prod_{i\in A}|f_i|\ \le\ \epsilon^{|A|}.
 \tag{6}
$$

Call $i$ good if $|\zeta_i|/(2\sqrt M)$, $|(R\zeta)_i|/(2\sqrt M\delta)$ and all $|x_j|$ at $d(i,j)\le1$ are at most $\theta$. These are Euclidean norms of whole cell vectors. On a good cell,

$$
 |U_i-1|\le 2^{69}y^{-13/32}.
 \tag{7}
$$

Scale the real directions of all the local logarithms by a single complex parameter $t$. Each three-vector direction has length at most one. On $|t|\le 2^{-14}$ a product of $k$ unit-speed exponentials differs from the identity in operator norm by at most $e^{k|t|}-1$. This holds also for their left and right multiplication operators on complexified quaternions. The word count for (3) gives $\|D_c-I\|<1/128$. Hence $\|u_c-1\|<1/127$ and $|u_c^Tu_c-1|<1/32$. Use the square root continued from 1 in $w_c=u_c/(u_c^Tu_c)^{1/2}$. Then $|w_c-1|<1/8$. Left or right multiplication by $w_c$ or its algebraic inverse has norm below two. For this last bound use $\|L_v\|\le2|v|$ for a complex quaternion, by summing its four coordinate multipliers, and apply it to $v=w_c-1$. Quaternion conjugation gives the inverse here and preserves this norm estimate.

Thus a plaquette, with at most four such rotations and 108 other factors, has scalar deficit of complex modulus below $2^{10}$. Continue the scalar part algebraically. Also $|\det D_c|^{-1}$ is continued by $(\det D_c)^{-1}$ near 1, and the analytic angular factor has modulus below four. The 240 analytic sine factors together have modulus at most $\exp(480|t|)$ by the power series for $\sin z/z$. Therefore the analytic part of $J_i$ is bounded by $2^{10}$ on this disk and equals one at zero.

At the actual argument $b=\theta/\sqrt y\le2^{-15}$ the real log cutoffs are all one. The constant and linear terms of a plaquette deficit vanish. Its quadratic term is the one used in (3). Cauchy's coefficient bound and the geometric tail give a remainder per plaquette of at most $2^{53}b^3$. Multiplying by at most 1024 plaquettes and by $y$ costs at most $2^{63}yb^3$. Subtracting the reserved quadratic preserves the remainder. Likewise $|J_i-1|\le2^{25}b$. The last exponent in (5) has modulus at most $2M\delta\theta^2$. Now $yb^3=8y^{-13/32}$, $b\le2y^{-13/32}$, and $2M\delta\theta^2\le y^{-13/32}$ at this height. Thus the entire exponent has modulus at most $(2^{66}+1)y^{-13/32}$. Use $J_i\le2$ and $|e^v-1|\le2|v|$ for real $|v|\le1/2$. Since $4(2^{66}+1)+2^{26}<2^{69}$, this proves (7).

For bad cells the Jacobian can be unbounded. Fix a subset $D\subset A$ required to be bad. Write $P_D$ for the orthogonal projection onto its $\zeta$ cells. The nonnegative quadratic matrix

$$
 T_D=B\left(\sum_{i\in D}K_i\right)B+
       \tfrac12(\delta P_D+\delta^{-1}R P_D R)
$$

gives the bound $\prod_{i\in D}|f_i|\le\prod_{i\in D}(1+J_i)\exp(\zeta^TT_D\zeta/2)$. Indeed $V_i\ge0$ and $2|\zeta_i^T(R\zeta)_i|\le\delta|\zeta_i|^2+\delta^{-1}|(R\zeta)_i|^2$. Also $I-T_D\succeq a B^2-\delta I\succeq B^2/8$. This uses $BKB\preceq I$, $I\preceq4MB^2$ and $4M\delta\le1/8$. At most $n(81+2)|D|$ directions enter $T_D$.

Define the positive matrix $W_D$ by its quadratic form

$$
 \zeta^TW_D\zeta=\sum_{i\in D}\left[
 (|\zeta_i|^2+\delta^{-2}|(R\zeta)_i|^2)/(4M)+
 \sum_{d(j,i)\le1}|x_j|^2\right].
$$

It obeys $W_D\preceq83B^2$ and has rank at most $83n|D|$. Indeed the first two sums each cost at most $I/(4M)\preceq B^2$, and each $x_j$ is counted at most 81 times. If every cell in $D$ is bad, the form is at least $\theta^2|D|$. Set $\kappa=1/4096$. Bound the event indicator by $\exp(\kappa\zeta^TW_D\zeta-\kappa\theta^2|D|)$. After both changes the Gaussian precision is

$$
 P=I-T_D-2\kappa W_D,\qquad I/(64M)\preceq B^2/16\preceq P\preceq I .
$$

The ratio of Gaussian integrals is $\det(P)^{-1/2}\le(64M)^{60000|D|}$, because $\operatorname{rank}(I-P)\le 166n|D|$ and $166n/2<60000$. This charge depends only on the number of selected cells.

In the new Gaussian law the precision of $x$ is $B^{-1}PB^{-1}\preceq4MI$. The conditional precision of any coordinates given their complement is the corresponding principal block, by completing the square. Select any terms in the expansion of $\prod_{i\in D}(1+J_i)$. Condition on everything except the 26 three-vectors of each selected face. For $s$ selected faces their joint conditional Gaussian density against Lebesgue measure is at most $(4M/(2\pi))^{39s}$, independently of the conditional mean. The other Haar factors are at most one. All internal links are now fixed. The integral over each face of its 26 factors (2) times its angular Jacobian is at most $(2\pi^2y^{3/2})^{26}2^{32}$, by (1)–(2). The product of these integrals is valid because each face uses only its own crossing variables and the fixed interiors. There are at most four selected faces per cell. Using $2\pi^2<32$ and summing the choices gives the bound $[2^{649}(4My)^{156}]^{|D|}$. This step only integrates the first power of each angular factor.

Combining these estimates gives at most $b_{\rm bad}^{|D|}$ for the expectation of the bad factors with their indicators, where

$$
 b_{\rm bad}=(64M)^{60000}\,2^{649}(4My)^{156}
             \exp[-y^{1/16}/1024]\le y^{-1}.
 \tag{8}
$$

In fact $b_{\rm bad}\exp(2^{21})\le y^{-1}$. The base-two logarithm of the prefactor times $y$ is $A(h)=60000\cdot36+649+156\cdot32+157h$. At $h=512$ we have $(3/4)A(h)<2^{21}=2^{h/16-10}-2^{21}$. The right side then grows faster, since its derivative exceeds $2^{22}/32>157$. Use $\log 2<3/4$, which follows from $1+3/4+(3/4)^2/2>2$. To prove (6), partition the event space by the bad subset $D$ of $A$. Apply (7) to the other factors and retain the bad indicators just estimated. Summing over $D$ costs at most $(2^{69}y^{-13/32}+b_{\rm bad})^{|A|}\le\epsilon^{|A|}$. This pays even a connected set of large fields in the true integral.

## Spatial decay on increasing tori

**PROVED.** Let $F,G$ be bounded functions of the reference variables, supported in the balls of radius $r$ about two specified cells. Let $d$ be the distance between their centers. In the normalized law (5),

$$
 |\operatorname{Cov}_{y,1}(F,G)|
 \le \epsilon^{-2}\|F\|_\infty\|G\|_\infty\,2^{-d/(2r)} .
 \tag{9}
$$

Fixed local expectations of the stated support converge along every rectangular exhaustion with shortest period tending to infinity, for fixed $y\ge 2^{512}$. Here a fixed local test uses the same function of the same finite set on every sufficiently large torus.

Normalize the two tests to supremum at most one. Add two vertices with factors $s\epsilon F$ and $t\epsilon G$. Ordinary vertices have factors $f_i$. Join distinct vertices if the radius-$r$ balls meet, allowing both extra vertices at the same center. The number of vertices in a closed neighborhood is at most $\Delta=3(4r+1)^4$. If $|s|,|t|\le1$, (6) bounds the integral of the product on any set $X$ by $\epsilon^{|X|}$ in modulus. Disconnected components factor because their Gaussian variables are independent.

Expand the expectation of the product of one plus each factor. This gives a gas of nonempty connected subsets $X$, with activities equal to the preceding integrals. Two subsets are incompatible if they intersect or touch by an edge. Through any specified vertex there are at most $(4\Delta)^{k-1}$ connected sets of size $k$. Choose an ordered spanning tree rooted there. Its contour records descent or ascent in $2(k-1)$ bits. Record also one neighbor number, among at most $\Delta$, for each descent. This reconstructs all visited vertices. Give each activity the additional weight $2^{|X|}$. Then the sum of weighted activity majorants times $e^{|X|}$ through a vertex is at most

$$
 b_*=\frac{2e\epsilon}{1-8e\epsilon\Delta},\qquad \Delta b_*\le1 .
 \tag{10}
$$

Indeed $4r+1=16m+49\le32\sqrt M(h+1)+65$. At $h=512$ this is below $(129/128)2^{29}$. Thus $\Delta\le2^{118}$ there, since $3(129/128)^4<4$. The majorant $3\epsilon[32\sqrt M(h+1)+65]^4$ decreases for $h\ge512$ since $4/((h+1)\log 2)<13/32$. Consequently $\epsilon\Delta\le 2^{70-208+118}=2^{-20}$ throughout this range. This proves (10), including $b_*\le8\epsilon$.

The sum over polymers incompatible with $X$ is at most $|X|\Delta b_*\le |X|$. This is exactly the hypothesis of the connected expansion with $a_X=|X|$. Its rooted tree estimate bounds the absolute sum of weighted log terms meeting a specified vertex by $b_*$. To apply it, choose a root polymer containing that vertex and sum its weighted activity times $e^{|X|}$. Multiplicities only enlarge this rooted sum. This uses the proved finite-polymer theorem in Sussman and Alpoge's outline. [Connected identity, tree estimate and convergence, lines 1191–1347](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L1191-L1347)

The $st$ coefficient of the logarithm is $\epsilon^2\operatorname{Cov}_{y,1}(F,G)$, by differentiating the two bounded source factors. Each contributing term contains both marked vertices. A chain of overlapping balls joins their centers. The sum of the polymer sizes with multiplicity is therefore at least $d/(2r)$. Remove the extra power of two from the rooted bound (10) to obtain (9). For one marked test, the same coefficient argument uses one root. For fixed $y$ and bounded total size, every contributing rooted list has bounded diameter. Its coefficients agree with their whole-lattice values once all periods exceed twice the diameter including the polynomial stencils (4). This follows by lifting each ball and expanding the finite polynomial on it. Lists with total size greater than $k$ cost at most $2^{-k}b_*$ in absolute rooted weight. First let all periods grow, then let $k$ grow. This proves convergence of the local expectations and of fixed-separation covariances.

**PROVED, equation (26) of row 1878.** At bare entry use its scores $S_c=\partial_t\log K_c(e^{tT}\mid O)|_{t=0}$ after the crossing integration. The test depends only on the interiors of the two cells and the original fine staples meeting the face. It is invariant under fine gauge transformations equal to one at the roots, by equivariance of the polar map and gauge invariance of Haar and Wilson. Reconstructing those fine links by (1) uses cells within distance three of the base of $c$. Substitution of $B\zeta$ enlarges this by at most $2m$, within $r$. From (5)–(7) of row 1878,

$$
 \|S_c\|_\infty\le M_s(y)
 =\frac{7\cdot243^5}{200L_4}\exp[162(3+e^4)y],
 \qquad L_4=\tfrac18(108^{-3}/24)^{26}.
$$

Here $162=6\cdot27$ counts a bound on the plaquettes meeting the crossings. The coefficient $7/200$ comes from the first Fourier derivative bound $(1/5+1/2)/20$. The lower conditional density costs $L_4^{-1}e^{324y}$. [Integrated scores (17) and their bound](gap-weak-exterior-astra62.md)

Put $\sigma=2^{-1/(4r)}$. For every $R_0\ge0$ and shortest representatives $\tilde z$ we obtain

$$
 \sup_\Lambda\sum_{|\tilde z|_1>R_0}
 (1+\tilde z_1^2+\tilde z_2^2)
 |\operatorname{Cov}_{\Lambda,1}(S_{0,2},S_{z,2})|
 \le
 \frac{28800\,\epsilon^{-2}M_s(y)^2}{(1-\sigma)^6}\,
          \sigma^{R_0/4}.
 \tag{11}
$$

Indeed a shell of maximum distance $k\ge1$ has at most $(2k+1)^4-(2k-1)^4\le80k^3$ sites. The polynomial weight is at most $3k^2$. Equation (9) contributes $\sigma^{2k}$. The test $|\tilde z|_1>R_0$ implies $k>R_0/4$. Sum the remaining powers using $\sum_{k\ge0}(k+1)^5\sigma^k\le 5!/(1-\sigma)^6$. The same upper bound covers Euclidean distance. As $R_0\to\infty$ it tends to zero uniformly in all four periods at each fixed $y$.

Write $H_\infty(z)$ for the fixed-separation limit of the parallel-link Hessian of the child negative log density. At separated faces this is minus the score covariance by row 1878 (17). The finitely many contact entries are expectations and covariances of bounded local tests obtained by first integrating the one or two marked crossing sets. Their finite bounds and locality follow from row 1878 (8), (17), (21) at depth one. Thus they also converge by the one- and two-source expansions above. At fixed compatible $p\ne0$ the transverse Fourier sum has the same limit on every rectangular exhaustion by (11). One may therefore take periods that also admit $p$ along axis 2. Equation (18) of row 1878 then subtracts the longitudinal gauge variation. Its difference multiplier has modulus at most $(\tilde z_1^2+\tilde z_2^2)/2$. Apply (11) again as $p\to0$. The full bare child has the signed response

$$
 \mathcal B(\Gamma_1)=\tfrac12\sum_{z\in\mathbb Z^4}
                   (z_2^2-z_1^2)H_\infty(z).
 \tag{12}
$$

This proves existence in the requested order of limits. The size and sign after the classical, Gaussian and marked subtractions require further information. All derivatives above are of the integrated kernels. Equation (11) uses the full polar posterior at $V=1$.

## A spatial operator bound for the actual relative plaquettes

**PROVED.** For the same flat bare posterior, let $G_a$ range over all 240 relative group coordinates in every cell. In counting norm, including all three colors,

$$
 y\,\operatorname{Cov}_{y,1}\big((\operatorname{Im}G_a)_a\big)\preceq 2I
 \qquad (y\ge2^{512}).
 \tag{13}
$$

The operator inequality bounds every spatial test of the variables in (15) of row 1878.

First test the reference variables $\zeta$ against an arbitrary real array $b$. Insert $\exp(t b\cdot\zeta)$ in (5). After removing its free Gaussian mass $\exp(t^2\|b\|^2/2)$, an activity on $X$ is

$$
 w_X(t)=\mathbb E_0\left[\prod_{i\in X} f_i\,
 \exp(t b_E\cdot\zeta-t^2\|b_E\|^2/2)\right],
 \qquad E=\bigcup_{i\in X} B_r(i).
$$

Here $b_E$ is zero outside $E$. The normalized tilted product law still factors on disjoint supports. On the disk $|t|\|b_E\|\le1/128$ we have $|w_X(t)|\le2\epsilon^{|X|}$. To verify this, take absolute values and shift the real normal mean to $\mu=(\operatorname{Re}t)b_E$. The complex phase costs $\exp((\operatorname{Im}t)^2\|b_E\|^2/2)<2$. The pointwise good estimate holds at every mean. For a nonempty bad subset in (8), completing the square costs $\exp(\mu^T(P^{-1}-I)\mu/2)\le\exp(2^{21})$, since $P^{-1}\preceq64MI$ and $64M/(2\cdot128^2)=2^{21}$. The conditional face density bound is uniform in the shifted mean. One bad cell pays the entire extra factor by the strengthened (8). This proves the disk bound. The same Gaussian bounds give a dominating exponential for the source on smaller disks, hence holomorphy there.

For a connected list of polymers use $E$ equal to the union of all their reference cells. Cauchy's bound on the second derivative costs $2^{15}\|b_E\|^2$. The remaining product is bounded by $\prod_X(2\epsilon)^{|X|}$ with multiplicities. If $b_E=0$ the derivative is zero. At a fixed finite torus the disk using $\|b\|$ gives normal convergence, so one may differentiate the series. To sum the sharper local costs, write $\|b_E\|^2=\sum_{j\in E}|b_j|^2$. For each $j$ there are at most $\Delta$ possible ordinary root vertices whose balls contain it. Equation (10) bounds all lists through each such vertex by $b_*\le8\epsilon$. Restoring the free mass gives

$$
 \big|\operatorname{Var}_{y,1}(b\cdot\zeta)-\|b\|^2\big|
 \le 2^{18}\Delta\epsilon\,\|b\|^2\le\tfrac14\|b\|^2 .
$$

In particular $\operatorname{Cov}(x)\preceq(5/4)B^2\preceq(5/4)I$.

It remains to pass from logarithms to imaginary parts. Write $d_a$ for any scalar component of $\sqrt y\operatorname{Im}\exp(x_a/\sqrt y)-x_a$ and put $\eta=y^{-3/4}$. The moment bound (6) with $k=0,1,2$ extra factors $|d_a|$ is $\epsilon^{|A|}\eta^k$, allowing two marks at the same location. Here are the additional costs. When the host satisfies $|x_i|\le\theta$, each mark costs $\theta^3/(6y)\le2y^{-29/32}$ by the sine remainder. Everywhere $|d_a|\le2|x_i|$. With $\kappa=1/4096$, a bad mark costs at most $2^{10}e^{-\kappa\theta^2}e^{2\kappa|x_i|^2}$, since $2v\le2^{10}e^{\kappa v^2}$ for $v\ge0$. In (8) this uses at most $8\kappa B^2$ more precision for both marks together. Before this charge we had $P\succeq(1/8-166\kappa)B^2$, so the lower bound $B^2/16$ still holds. Each bad mark adds rank at most $n$ and costs at most $(64M)^{360}2^{10}e^{-\kappa\theta^2}\le y^{-1}$, by the comparison for (8). The Haar estimate is unchanged. Summing the good and bad prices proves the assertion since $2y^{-29/32}+y^{-1}\le\eta$.

Use $\epsilon d_a/\eta$ and $\epsilon d_b/\eta$ as the two marked factors in (9), with the formal source variables as before. Their joint estimate gives $|\operatorname{Cov}(d_a,d_b)|\le(\eta/\epsilon)^2 2^{-d/(2r)}$. To sum a row, use $d\ge|\tilde z|_1/4$ and the geometric series on each axis. This gives at most $720(34r)^4(\eta/\epsilon)^2$. Indeed $(1-2^{-1/(8r)})^{-1}\le1+8r/\log 2\le17r$. Also $720(34r)^4\le2^{24}\Delta$. By $\Delta\epsilon\le1$ the row sum is at most $2^{24}\eta^2/\epsilon^3\le2^{-186}$. Symmetry and Cauchy–Schwarz bound the operator norm by the maximum absolute row sum. The standard deviation of any unit test of $x+d$ is at most $\sqrt{5/4}+2^{-93}<\sqrt2$. This proves (13). The variables in (13) are rooted relative plaquettes. The regular link covariance at later depths is a different operator.

## Ladder update

**PROVED by hand in this note, author only.** At $y\ge2^{512}$ equation (11) supplies the bare, flat, fixed-field score tail in FL3b on increasing 4D Wilson tori. Equation (12) gives the thermodynamic magnetic derivative. Equation (13) gives $2/y$ for the spatial covariance operator on the specified relative-plaquette coordinates. All constants follow from the displayed hand inequalities. Independent review of this new proof is pending.

**CITED and ARGUED.** Row 1868 shows that the bare Gaussian decrement $b^0$ is independent of $y>0$. Row 1883's external integer enclosure is $[0.752295,0.796663]$, with outward rational decimals. Its hand quadrature error is below $1/625$. Row 1903 corrects one contour bound and checks part of the grid. It leaves the charged integrand's derivation from (8) of row 1868 unchecked. The phase, stencil, inverse and trace enclosures at the nodes still need kernel verification. The interval gives evidence for failure of the original $c\pm1/16$ window at every floor. The shifted entry window $c+100/243\pm1/16$ overlaps the enclosure, so that test stays undecided on row 1883's evidence. [Row 1883, finite certificate and return](gap-weak-charged2-astra62.md) · [Row 1903, summary](gap-weak-charged2-astra62-check-opus.md)

**PROVED implication.** Suppose the lower enclosure $b^0>3/4$ is verified. Then $b^0-c>1/3$, using $c=11\log 3/(3\pi^2)<5/12$ as proved in row 1883. The original design has no finite repeat floor under this premise. Raising $y$ leaves $b^0$ fixed. To center the *total* first drop at $c+o(1)$ requires $r_0+\ell_0=c-b^0+o(1)$. With the proposed marked birth bound $\ell_0=o(1)$, the regular return must subtract more than $1/3$ in the limit. With only the narrow upper edge $c+5/32$ one needs $\limsup r_0\le c+5/32-b^0<-17/96$. With the wider upper edge $c+7/32$ the last bound is $-11/96$. Each conclusion uses $y\to\infty$ at bare entry. A scheme that pays a distinct first-step offset would need its own bound for the subsequent cumulative return. [Original budgets and (W)](gap-weak-tool-astra62.md)

**GUESSED for the repeat step.** The proposed 313600 and 102400 are conditional prices. The present tail estimate has a large amplitude and covers one bare step at the identity, at a higher $y$ than either price. The returned regular link covariance $v$, the signed regular budget $|r_j|\le A/\sqrt{y_j}$, the marked magnetic cost and $Y_{\rm form}$ still need bounds on the reached parents. The release edge remains $y_F>2^{2800}$, and the gap to $\beta=2.2$ remains open. This research note grants no status. [FLOOR](ladders/FLOOR.md) · [SU2](ladders/SU2.md) · [Band ledger](gap-band-ledger-opus.md)

RESULT: PROVED by hand for bare $y\ge2^{512}$ and $V=1$, the full Wilson exterior scores satisfy (26) with bound (11), and the relative-plaquette covariance is at most $2I/y$. No repeat floor is certified. If Lean verifies row 1883’s lower bound, the original window fails at every floor and centering the first drop requires a signed subtraction greater than $1/3$.
