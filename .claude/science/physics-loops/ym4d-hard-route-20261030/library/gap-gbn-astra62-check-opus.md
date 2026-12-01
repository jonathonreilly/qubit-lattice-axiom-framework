# Check of row 2009 (`gap-gbn-astra62.md`), hand proofs

Checker: Claude Opus 5.5 (laptop subagent), cross-provider check of a
gpt-6.2-astra row. Source read in full (L1-696). Context read: row 2005
§§4-5 (`gap-crux-after-bn-fable.md` L47-118), check 2007 in full
(`gap-crux-after-bn-check-astra62.md`), check 1993 §10
(`gap-ec-fable-check-astra62.md` L96-114), check 1206 Step 3
(`gap-agy-argon-check-opus.md` L93-139), row 1205 Theorem 2.2
(`gap-agy-solve-argon.md` L87-109), row 814 D1 and check 824 item 1, the
SA outline index entry for GL3 (`sa-index/chunk-02.md` L89).

Every step below was redone by hand. No number from a computer is used.
Line numbers are row 2009 lines unless another file is named.

Conventions as in row 2009 L54-70: $k(x,w)=\int e^{\beta\langle x^h,w\rangle}dh$,
$L=k/c$, $V=e^{\beta S}$, $\bar\nu_{xy}\propto Vk(x,\cdot)k(y,\cdot)\sigma$,
$H_f(x,y)=\bar\nu_{xy}f$, $a=\bar a_G$, $b=b_G$, $q_\pm(a)=(1\pm\sqrt{1-4a^2})/(2a)$.

## Item 1. Section 1: the base bound (1) (L72-111)

**HOLDS.**

- $c$ is constant (L89-91). $c(w)=\int dh\prod_e\int e^{\beta\langle w_e^h,y_e\rangle}dy_e$.
  Haar invariance on each $S^3$ turns each factor into $\int e^{\beta\operatorname{Re}u}du$.
  So $c$ does not depend on $w$. This is needed: the conditional law of $w$
  given $y$ under $Q(x,dw)R(w,dy)$ is then $\propto Vk(x,w)k(w,y)=\bar\nu_{xy}$ (L99-100).
- Symmetry $k(x,w)=k(w,x)$: $\langle x^h,w\rangle=\langle x,w^{h^{-1}}\rangle$ and Haar is
  inversion invariant. Checked.
- $Rh(w)=Eh((w_eU_e)_e)$ for invariant $h$ (L92-95). Change $y\to y^h$ in the
  $y$ integral, then $y_e=w_eU_e$; $\langle w_e,w_eU_e\rangle=\operatorname{Re}U_e$. Checked.
  Right multiplication is an isometry, so $|\nabla Rh|^2\le R|\nabla h|^2$ by
  differentiation, Jensen and Cauchy-Schwarz. Checked.
- $b_G=\sup|\nabla Qf(x)|/(Q|\nabla f|^2(x))^{1/2}$ (L84-88). For invariant $f$,
  $Qf=m_{\beta x}f$ as functions of $x$, so the gradients agree. Row 2005 L53, L67
  uses the full $\beta S$, the same $V$. Checked.
- Two terms at $x_0$. Term 1: $|\nabla_1H_f(x_0,y)|\le a(\bar\nu_{x_0y}|\nabla f|^2)^{1/2}$;
  mean over $y\sim QR(x_0,\cdot)$ and Cauchy-Schwarz give $a(Q|\nabla f|^2(x_0))^{1/2}$,
  because the $y$-mixture of $\bar\nu_{x_0y}$ is $Q(x_0,\cdot)$. Term 2:
  $h=H_f(x_0,\cdot)$ is invariant; $\nabla_xQ(Rh)$ is at most
  $b(Q|\nabla Rh|^2)^{1/2}\le b(QR|\nabla h|^2)^{1/2}$. Symmetry of $\bar\nu$ gives
  $|\nabla h(y)|\le a(\bar\nu_{x_0y}|\nabla f|^2)^{1/2}$, so $QR|\nabla h|^2\le a^2Q|\nabla f|^2$.
  Hence $b\le a+ab$. Finiteness of $b$ (check 2007 §1) allows division: $b\le a/(1-a)$.
- Constants (L78-80). $A/(1-A)<1\iff A<1/2$. $q_+(A)>1\iff 2A<1+\sqrt{1-4A^2}$, true for
  $A<1/2$. $q_+$ decreases in $a$, so $b\le A/(1-A)<1<q_+(A)\le q_+(\bar a)$:
  condition (b) of G-BN holds, and the family constant $b_{00}=A/(1-A)<q_+(A)$
  of check 2007 L46 is supplied. If $\bar a=0$ then $b=0$, consistent with
  the convention $q_+=\infty$ of check 2007 L42.

## Item 2. Section 2: orbit pins and the every-limit implication (2) (L113-223)

**HOLDS WITH CORRECTION (quantifier statement only).**

- $q=2A/(1+\sqrt{1-4A^2})=q_-(A)$ (multiply $q_-$ by its conjugate). $Aq^2-q+A=0$,
  so $A/(1-Aq)=q$. $q<2A<1$. $A\le q$ since $1+\sqrt{1-4A^2}\le2$. Checked.
- Pinned law (L128-137). Integrating the temporal links of one layer gives
  $k$ on the adjacent pair: the temporal plaquette at spatial edge $e$ has real
  trace $\langle w_{j+1,e},\,t_z^{-1}w_{j,e}t_{z'}\rangle$, so the layer integral is
  $k(w_j,w_{j+1})$. Pin weights cancel. Checked.
- Recursion (L139-152). $Q_1^z(x,\cdot)=\bar\nu_{xz}$, so $d_1\le A$. For $n\ge2$ the
  law of $w_1$ given $x,w_2$ is $\bar\nu_{xw_2}$; the marginal of $w_2$ is
  $Q_n^zQ_{n-1}^z$. The tail weight $T(w)$ from $w_1$ to $z$ is invariant in
  $w$ because $k$ is invariant in each argument, so each $Q_m^z$ maps
  invariant functions to invariant functions. The two-term estimate of item 1
  gives $d_n\le A+Ad_nd_{n-1}$. Finite $d_n$ and $d_{n-1}\le q$ give
  $d_n\le A/(1-Aq)=q$. No free base is used. Checked.
- Read across slices (L154-186). The cut is one slice before the support,
  so the temporal links of the first crossing layer are not read and a vertex
  gauge at the cut is absorbed by them; $h_z$ is invariant. The weight that
  depends on $u$ is $\exp\beta\sum_e\langle u_e,\text{unit}\rangle$ after $V(u)$
  cancels; its log-derivative in a unit direction is at most
  $\beta\sum_e|\delta u_e|\le\beta\sqrt{|E|}$. Then $\nabla h_z$ is a covariance of
  $H$ with this derivative: at most $2\beta\sqrt{|E|}\|H\|_\infty$. Checked.
  The spatial-slice marginal of the slab is the $k$-chain, and the Markov
  property gives $E[H\mid x,u,z]=h_z(u)$. So $E[H\mid x,z]$ is $d$ pinned
  transitions applied to $h_z$. Each contracts the sup-gradient by $q$
  ($|\nabla Qf|\le q(Q|\nabla f|^2)^{1/2}\le q\|\nabla f\|_\infty$). Diameter of
  $M$ is $\pi\sqrt{|E|}$. One side gives $2\pi\beta|E|\|H\|q^d$; two sides give (3).
- Aspect ratios (L188-208). Same schedule as check 1993 §10 step 3. For even
  $L>2T$ ($T$ even), $L\ge2T+2$, and $2\lfloor L/4\rfloor\in\{L/2,L/2-1\}$, so
  the new length is even and in $[T,L/2]$. The transverse torus of the
  $L$-axis has periods $\le L$, so $|E|\le3L^3$. Each spatial direction takes
  each value $L$ at most once when chosen, so each $L$ appears at most three
  times. The error sum is $\le C\sum_{L>2T}L^3q^{\lfloor L/8\rfloor}\to0$. The
  time-axis comparison has $|E|\le24T^3$ and error $\le CT^3q^{\lfloor T/4\rfloor}$. Checked.
- Passage to (2) (L210-223). On each cylinder G-BN (with check 2007's
  $\limsup$ correction) gives rate $q_-(\bar a)\le q_-(A)=q$, since $q_-$
  increases in $a$; (1) supplies the base. Weak limits, clipping, gauge
  averaging (an $L^2$ contraction that fixes invariant limits, by gauge
  invariance of the limit state) and Cauchy-Schwarz with stationarity pass the
  bound to bounded Borel slice tests. Checked.

**Correction.** L115-120 state the hypothesis for "rectangular three-tori
with even periods at least $n_0$" and the conclusion for "the periodic Wilson
tori". After an axis change the transverse torus contains the time period and
two spatial periods (L188-199). So the four-dimensional family must be stated:
all four periods even and at least $n_0$ (a spatial period may stay fixed;
$T\to\infty$). With that family every transverse torus used, including the
shortened ones, is in the hypothesis family. The proof is otherwise complete.

## Item 3. Section 3: exact bridge, many plaquettes, obstruction (4) (L225-364)

**HOLDS.**

- $0<r<1$ (L236-237): numerator is $\int q_0\sinh(\beta q_0)>0$; $q_0<1$ a.e.
- End drawn last (L260-269). Joint density $\propto Vk(y,w)e^{\beta\langle x,w\rangle}$.
  For invariant $f$, averaging $w$ over the common gauge turns
  $e^{\beta\langle x,w\rangle}$ into $k(x,w)$ in numerator and denominator. So
  $E[f(w)\mid x]=H_f(x,y)$. Checked.
- (5) (L271-280). Given $w$ the $x_e$ are independent with quaternion mean
  $rw_e$ (the imaginary mean of $U$ vanishes by conjugation symmetry) and
  $E[x_e^{-1}]=E[\bar U_e]w_e^{-1}=rw_e^{-1}$. Multilinearity with four distinct
  links gives $r^4F_P(w)$. Checked.
- Variance $v_\beta$ (L282-294). Integrating $x_B$ gives a constant factor.
  With $h$ exposed, the law of $w_e$ ($e\in B$) is $e^{b\cdot w_e}/Z$, $b$ from four
  staples and one $y$ term: $|b|\le5\beta$; density $\ge e^{-2|b|}\ge e^{-10\beta}$.
  $F_P$ is a unit linear coordinate of $w_e$: $E_{\rm Haar}(F_P-c)^2=1/4+c^2$.
  Total variance removes the extra conditions. Checked.
- (6) (L296-302): tower rule, then (5) inside the conditional covariance;
  $\operatorname{Var}F_P(x)\le1$ gives $\operatorname{Var}g_P\ge r^8v_\beta^2$. Checked.
- (7) (L304-321). Given $w$, the density of $x_B$ is
  $\prod e^{\beta\langle x_e,w_e\rangle}/c_1^4$ with constant normalizer, so
  max/min $\le e^{8\beta}$ survives the posterior mixture. Poincaré for four-link
  Haar: path $u\exp(t\log v)$, speed $\le\pi\sqrt4=2\pi$, so
  $2\operatorname{Var}f=E|f(uv)-f(u)|^2\le4\pi^2E|\nabla f|^2$, constant $2\pi^2$.
  Density comparison gives $K_\beta=2\pi^2e^{8\beta}$. Checked.
- Packing (L323-355). Plaquettes in (1,2)-planes with both base coordinates
  even: $N/4$ of them; link sets disjoint because periods are even and $\ge4$.
  Summing (7) and integrating gives one $x$ with $\sum b_P^2\ge md_\beta$.
  $b_P\le2\beta$ (four link scores of norm $\le\beta$, $\operatorname{Var}F_P\le1$), so
  $\sum b_P\ge md_\beta/(2\beta)$. Inputs $F_P/t_P$ are energy-orthonormal
  (disjoint supports), $0<t_P\le2$. Outputs: unit vectors on the four own
  links, orthonormal. Diagonal entries $b_P/t_P\ge b_P/2$; trace $\ge md_\beta/(4\beta)$.
  Compression does not increase singular values; $|\operatorname{tr}|\le\sum s_j$;
  Hölder $\sum_{j\le m}s_j\le m^{1-1/p}\|D\|_{S_p}$. Result
  $\|D\|_{S_p}\ge(d_\beta/4\beta)m^{1/p}$, $m=N/4$: (4). Operator bound
  $\max b_P/t_P\ge\sqrt{d_\beta}/2$. Checked.
- Quantifiers. For every $\beta>0$, torus (even periods $\ge4$) and $y$ there
  is one $x$ for all $p\in[1,\infty)$; $d_\beta$ does not depend on volume. So
  $\sup_{x,y}\|D_{xy}\|_{S_p}\ge cN^{1/p}\to\infty$ for each fixed finite $p$. The
  Schatten norm is intrinsic to $D$, so no choice of score representative
  changes it (L359-361). The operator bound is volume independent and small;
  L363-364 say correctly that it does not touch the threshold $1/2$.

## Item 4. Section 4: first physical term, $\beta^4/128$, and the bound 12 (L366-471, L493-495)

**HOLDS.**

- (9) (L379-387). $F_P$ orthogonal (flip a link in one plaquette only), mean 0,
  $\sigma F_P^2=1/4$; $\int L(x,w)F_P(w)d\sigma=RF_P(x)=r^4F_P(x)$ by (5). Coefficient
  $4r^4F_P(x)$. Checked.
- Low-order support (L388-402). Write the one-link density
  $1+\sum_{n\ge1}\beta^nc_n$ with $\sigma c_n=0$ (integral identically 1). A marked
  vertex with one marked edge: integrating that vertex gauge makes the edge
  argument Haar (unmarked edges there contribute 1), so the term vanishes.
  Supports have minimum degree 2. Four edges with minimum degree 2 and a
  simple graph (periods $\ge3$) form a 4-cycle; with even periods $\ge6$ only
  plaquettes. Each edge carries order 1. The invariant multilinear term
  reduces to a conjugation-invariant linear functional of the holonomy, a
  multiple of $\operatorname{Re}$; (9) fixes the coefficient. Checked.
- Evenness: checkerboard centre gauge gives $L_\beta(-x,w)=L_\beta(x,w)$ and
  $L_{-\beta}(x,w)=L_\beta(-x,w)$. $r=\beta/4+O(\beta^3)$ ($r$ odd, $E_{\rm Haar}q_0^2=1/4$).
  So $L-1$ and $4r^4F\cdot F$ agree to $O(\beta^6)$, and (10) follows with
  $C^2$ uniformity by analyticity and compactness at fixed volume. Checked.
- (11) upper bound (L417-433). I rederived the corner formula: with
  $t_{z,a}=\delta g_1g_1^{-1}$ for the outgoing edge and $t_{z,b}$ for the incoming
  edge oriented outward, the variations of $g_1,g_4$ give
  $\operatorname{Re}[(t_{za}-t_{zb})U_z]$; each bond appears at both its ends, so
  $dF_P=\tfrac12\sum_z\operatorname{Re}[(t_{za}-t_{zb})U_{P,z}]$. Cauchy-Schwarz over four
  corners gives $|dF_P|^2\le\sum_z|t_{za}-t_{zb}|^2$. At a vertex the 12
  perpendicular incidence pairs each belong to one plaquette; the sum over
  all 15 pairs is $6\sum|t|^2-|\sum t|^2$. Two ends per edge: $\|J\|^2\le12$. Checked.
- (11) equality (L435-443). $\phi_k(z+e_j)-\phi_k(z)=\pm\pi/2$ for $j<k$ and
  $\phi_j(z+e_k)=\phi_j(z)$, so every angle is $\pm\pi/2$. The staggered variation
  gives $\delta\theta=2s(c_j-c_k)$, $|dF_P|=2|c_j-c_k|$, $N$ plaquettes per plane,
  $|v|^2=N\sum c_j^2$. With $\sum c_j=0$, $\sum_{j<k}(c_j-c_k)^2=3\sum c_j^2$: ratio 12. Checked.
- Dirichlet norm (L445-471). $-\Delta F_P=12F_P$ (each linear coordinate on $S^3$
  has eigenvalue 3); $\sigma|\nabla F_P|^2=3$. The map $f\mapsto(\operatorname{Cov}_\sigma(f,F_P))$
  is $1/(4\sqrt3)$ times a coisometry in Haar energy. Leading response norm
  $4r^4\|J(x)\|/(4\sqrt3)$; supremum $2r^4=\beta^4/128$. Density
  $1+O_\Lambda(\beta)$, Haar Poincaré, and the $O(\beta^6)$ score remainder give
  $O_\Lambda(\beta^5)$ errors for both $\bar a_G$ and $b_G$. Checked.
- Bound 12 for $J(w)^*J(x)$ (L493-495). $\nabla_w[(J(x)v)\cdot F(w)]=J(w)^*J(x)v$;
  norm $\le\|J(w)\|\|J(x)\|\le12$; equality at $x=w=$ the example and $v$ a top
  singular vector ($J^*Jv=12v$). Checked.

## Item 5. Section 5: criterion (12), constants, gap 12, (15), obstruction (13) (L473-567, L612-634)

**HOLDS** (all parts).

- (12) proof (L493-499). $s_{x,v}=4r^4(J(x)v)\cdot F(w)+\partial_{x,v}B$ is invariant
  in $w$. $|\operatorname{Cov}(f,s)|\le(\operatorname{Var}f)^{1/2}(\operatorname{Var}s)^{1/2}
  \le\gamma^{-1}(\bar\nu|\nabla f|^2)^{1/2}(\bar\nu|\nabla_ws|^2)^{1/2}$, and the
  triangle inequality gives $(\bar\nu|\nabla_ws|^2)^{1/2}\le48r^4+M_{xy}$. So
  $\bar a_G\le\sup(48r^4+M)/\gamma$. Checked.
- $r<\beta/4$ (L499-502). Independently: $Z(\beta)\propto I_1(\beta)/\beta$ by Weyl
  integration, so $r=(\log Z)'=I_1'/I_1-1/\beta=I_2/I_1$. Termwise ratio of the
  Bessel series is $(\beta/2)/(k+2)\le\beta/4$, strict for $k\ge1$; a ratio of
  positive sums is a weighted mean of termwise ratios. GL3 (SA outline
  L2210-2213, indexed `sa-index/chunk-02.md` L89, "proved in detail") is not
  needed beyond this standard series.
- Rationals. $(51/50)^2=2601/2500<21/20$ ($52020<52500$); $(21/20)^2=441/400<450/400=9/8$.
  So $48r^4<3\beta^4/16<27/128$. With $\gamma\ge1$, $M\le1/4$: $\bar a_G<59/128<1/2$
  and $b_G\le(59/128)/(69/128)=59/69$ by (1). Checked.
- Gap 12 at $\beta=0$ (L510-515). Peter-Weyl blocks commute with the vertex
  projection; an invariant vector needs no leaf (Clebsch-Gordan), so the
  support has a cycle of at least 4 edges, each with Casimir $\ge3$. This uses
  only vertex invariance (check 1206 L95-102, L115-119; the cut rule there is
  for $P_+$). $F_P$ attains 12. Density comparison gives
  $\gamma_{xy}\ge(\min p/\max p)\cdot12\to12$, and the test $F_P$ gives the upper
  limit 12, uniformly in pins at fixed volume. Checked.
- (15) (L612-634). $\partial_vH_f=\beta\operatorname{Cov}_\rho(f,u_v)$ directly. (15) with
  $3/5$, D1 of row 814 (checked by check 824 item 1: for every $b\in\mathbb R^4$
  the law $\propto e^{b\cdot u}$ on $S^3$ has $3\operatorname{Var}f\le E|\nabla f|^2$; here
  the one-link conditional of $\rho$ is such a law) give
  $\operatorname{Var}_\rho f\le(5/9)\bar\nu|\nabla f|^2$. For a unit linear coordinate,
  D1 gives $4\operatorname{Var}\le1-(E f)^2$, so $\operatorname{Var}_e(v_e\cdot u_e)\le|v_e|^2/4$
  (row 785 not needed), and $\operatorname{Var}_\rho u_v\le(5/12)|v|^2$. Then
  $a\le5\beta/(6\sqrt3)=17/(20\sqrt3)<1/2$ since $289<300$. The total-variance
  remarks (missing $\operatorname{Var}E[g\mid h]$; best coefficient $\le1$; ceiling
  $\beta<\sqrt3$ for this argument) are correct.
- (13) (L522-551). $x^\alpha$ has trivial plaquette holonomies, so $J(x)v=0$ and
  $\partial_{x,v}B=s_{x,v}$. $|\partial_\alpha x|^2=lP/l^2$, so $v$ is unit; the
  orbit pairing telescopes along each line because $x_e$ commutes with $i$.
  Under $R(x^\alpha,\cdot)$ the $P$ winding holonomies are independent with mean
  $r^l\cos\alpha$; $T_\pm\ge0$; $\partial_v\log E T_\pm=\sqrt{l/P}\cdot(\mp Pr^l)=\mp r^l\sqrt N$
  at $\pi/2$; each is a tilted mean of $s_{x,v}$. Range width $\ge2r^l\sqrt N$;
  full support of $\bar\nu_{xy}$ makes essential and pointwise extrema equal.
  Half-width gives (13), for every $y$. Checked.
- Generalisation (L553-567). On a subgraph whose cycles have zero
  direction-one winding, the holonomy of $x^\alpha$ on each cycle is
  $e^{i\alpha\cdot0}=1$, so root transport is a gauge sending $x^\alpha$ to 1; the
  read is constant in $\alpha$, and the end-only summand is constant in $w$.
  $r^l\sqrt{lP}\to\infty$ as $P\to\infty$ at fixed $l$, or with $l\to\infty$ slowly. Checked.
  The note correctly limits this to pointwise approximation (L564-567).

## Item 6. Section 6 and the Summary (L569-696)

**HOLDS (not overstated).**

- $\rho$ marginals, $\partial_vH_f=\beta\operatorname{Cov}_\rho(f,u_v)$, (14) by the law of
  total covariance (with $\operatorname{Cov}(E_ef,m_e)=\operatorname{Cov}(f,m_e)$), first-term
  bound $\beta|v|/\sqrt{12}$, $51^2<2700$, $m_e=(r(|b_e|)/|b_e|)b_e$ with multiplier
  $<1/4$, $v_e\cdot x_e=0$: all checked.
- Nonzero fields a.s. (L636-648): for fixed $h_z$ at most one $h_{z'}$ solves
  $y^h_e=-x_e$; the $h$-marginal has positive smooth density. Centre signs
  preserving all nonzero fields are constant on a connected graph. Checked.
- Vertex rotations give $s_{x,v}\equiv0$ (L650-653). Checked. The sentence
  "excluded by (7)" (L656-657) is a remark, not a proof step.
- Summary bullets match the proved content. "Contractible end data" (L679)
  is narrower than the generalisation proved at L553-563, so it is not
  overstated. The ARGUED and GUESSED bullets are labelled as such. The
  RESULT clause "the lower band endpoint stays at 0.4838" is a status
  statement from outside this row; nothing here uses it. The RESULT clause
  "every infinite-time limit of the stated tori" needs the family stated in
  item 2.

## What must be proved for (M-1r) above $1011/1000$ along this route

After this row the route reduces (M-1r) to one inequality. Fix a rational
$\beta>1011/1000$ (for example $51/50$), one even $n_0\ge6$ and one $A<1/2$.
Prove, for every rectangular three-torus $\Lambda$ with all periods even and at
least $n_0$ (any aspect ratio, since §2 changes axes), every pair of end
configurations $x,y\in M$, and every smooth gauge-invariant $f$:
$|\operatorname{Cov}_{\bar\nu_{xy}}(f,\nabla_x\log k(x,\cdot))|\le A(\bar\nu_{xy}|\nabla f|^2)^{1/2}$.
Here $\bar\nu_{xy}$ is the three-dimensional Wilson law with the two end slices as
integrated unit Higgs fields. Nothing else is needed: (1) gives the base,
G-BN with check 2007's correction gives the cylinder rate $q_-(A)$, and §2
gives (2) in every limit of four-dimensional tori with even periods $\ge n_0$
and $T\to\infty$. The proof must bound an operator norm, not a Schatten
norm (4), and must treat winding end data inside the bridge average, not
through a pointwise local remainder (13). Two sufficient forms are on file:
(12), for example a uniform invariant Poincaré gap $\gamma_{xy}\ge1$ together
with a uniform weighted mixed-derivative bound $M_{xy}\le1/4$ at $51/50$; or
(15) with constant $3/5$, which must control the relative-frame variance
$\operatorname{Var}_\rho E[g\mid h]$. Both are open. At fixed volume they hold
for small $\beta$ only; their uniformity in the torus is the whole content.

## Verdict table

| Item | Lines | Verdict | Note |
|---|---|---|---|
| 1. Base bound (1) and constants | 72-111 | HOLDS | $b\le a/(1-a)$; $A/(1-A)<1<q_+(A)$ |
| 2. Pinned recursion | 128-152 | HOLDS | $d_n\le q_-(A)$, no free base needed |
| 2. Reads across slices, (3) | 154-186 | HOLDS | $4\pi\beta|E|\|H\|q^d$ rederived |
| 2. Aspect ratios and (2) | 188-223 | HOLDS WITH CORRECTION | State the 4D family: all periods even and $\ge n_0$ |
| 3. Exact bridge, (5)-(7) | 260-321 | HOLDS | $v_\beta$, $K_\beta$, $d_\beta$ rederived |
| 3. Packing and (4), quantifiers | 323-364 | HOLDS | Every finite $S_p$ grows as $N^{1/p}$; operator bound volume independent |
| 4. (8)-(10), $\beta^4/128$ | 366-410, 445-471 | HOLDS | Even periods $\ge6$ |
| 4. (11) and bound 12 | 412-443, 493-495 | HOLDS | Corner formula and equality example rederived |
| 5. (12) and proof | 475-499 | HOLDS | Poincaré on $f$ and score, triangle inequality |
| 5. $r<\beta/4$, $27/128$, $59/128$, $59/69$ | 499-504, 489-491 | HOLDS | Exact rationals |
| 5. Haar gap 12, $\gamma_{xy}\to12$ | 510-517 | HOLDS | Vertex invariance only; fixed volume |
| 5/6. (15) sufficiency | 612-634 | HOLDS | $17/(20\sqrt3)<1/2$; (15) itself open |
| 5. (13) and generalisation | 522-567 | HOLDS | Pointwise only, as stated |
| 6. (14), frame remarks | 569-668 | HOLDS | Remarks at L656-657 are not proof steps |
| Summary and RESULT | 670-696 | HOLDS | Not overstated; needs the item 2 family |

RESULT: Every proved statement of row 2009 HOLDS on a hand rederivation; one HOLDS WITH CORRECTION (item 2: the four-dimensional torus family must be stated, all periods even and at least n0). No FAILS, no GAP. The uniform bridge bound abar_G <= A < 1/2 over all rectangular tori and end pairs at a coupling above 1011/1000 remains the single open input for (M-1r) on this route.
