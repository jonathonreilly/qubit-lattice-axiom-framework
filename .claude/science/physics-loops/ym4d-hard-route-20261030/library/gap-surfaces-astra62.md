# Repo search

Row 2157, research text at `74e01f539`. The row-specific prior file is absent. The five refs were `origin/main` (`8b11ae2bb95`), `pr/10114` (`f76f6c649cf`), `pr/10133` (`89faef229ff`), `pr/10134` (`1e70c7211a2`) and `pr/10141` (`c73ad7b177d`). Terms included `2307.06790`, Cao–Park–Sheffield, Weingarten, joining surface, neutral plaquette covariance, complementary forests, gauge fixing with polymer incompatibility, and log-convexity with plaquettes.

- **CITED.** On `origin/main`, `research/mass-gap/library/prior/gap-lit.md:25` and `research/mass-gap/library/prior/gap-math-lit.md:83` cite the finite-matrix surface formula at positive coupling. `research/mass-gap/library/gap-skeleton-max.md:386,413` and `research/mass-gap/library/gap-skeleton-max-b.md:430` identify the signs as an obstacle to decay. `research/mass-gap/ROWS.md:29,79` asks literature questions. The focused five-ref searches for neutral plaquette covariance, connected-surface summability and the new forest estimate below found no matching theorem. The November 8 digest points to `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md:106–149` on PR 10114. Its rank-one convolution inequality gives a positive one-time-step witness. SURF asks for an upper bound at all separations.
- **CITED.** Row 2141 proposes this calculation in `library/gap-mechanism-lit-luna.md`, item 2. Row 1886, `library/gap-strong-cluster-astra62.md`, already proves that face cumulants vanish across a forest join. Rows 2116–2119 give the two-colour contraction and the rooted walk counts. They use the four link colours of Carbon (agy), row 2016, and Neon (agy), row 2105. Rows 2152/2154 obtain full KP through $353/500$ on all-even periods at least six. The weak endpoint is existential. Row 2139, `library/gap-consumer2-astra62.md`, leaves its local shell covariance (9) open. Rows 2133/2134 restrict their polygon lower bound to a fixed exterior. No second surface-sum owner appeared in `library/open-registry.md`. The pinned FINISH table reaches row 2156. The assignment for 2157 is the supplied brief.
- **CITED.** The Sussman–Alpoge index locates the Wilson half-trace action, the source logarithm, the rooted polymer theorem and the plateau estimate in `library/sa-index/chunk-01.md`, `chunk-03.md` and `library/sa-index/obligations.md:38–44`. In `YM4_sketch_500.tex:248–271,334–359,1150–1158,1271–1283,1302–1324,1357–1373,3238–3255`, Ethan Sussman and Levent Alpoge, with Claude and Codex, prove the cumulant identity, rooted convergence conditional on the activity test, and a polynomial approach to the invariant plateau under the mirror hypotheses. CA-I explicitly excludes clustering and a mass gap in `theorem_0_complete_account_raw_I.tex:2706–2710`. TeX citations refer to their supplied revision `31a47c543775`. Tadeusz Balaban's background-field regularity estimates are credited in `library/lit-balaban.md`, §0.

## Target and falsifiers fixed before calculation

**SURF.** The written proof gives $|\operatorname{Cov}_{71/100}(u_p,u_q)|\le730000e^{-R/2000}$ for every pair of normalized plaquette traces on every all-even four-torus with periods at least 26. The coupling is $1/250$ above the checked strong endpoint. Equation (7) bounds the sum of the absolute values of the signed groups of surfaces that join the marks. The following tests were fixed before calculation.

1. Match the single-plaquette coefficients through degree four and the fundamental cube coefficient of row 2117, with both the trace and the Wilson coupling specified. A mismatch suspends the surface calculation until resolved.
2. Compare the actual absolute surface weights with the walks and exterior-conditioned polygons of rows 2118, 2130 and 2133. A lower bound needs a weight-preserving or weight-dominating family. A sufficient majorant alone gives no lower bound.
3. Test the signs and the connected subtraction on the smallest configurations with shared strands. A cancellation must survive the specified sum and supply a distance-uniform bound before it can certify SURF.

The quantitative test for the signed sum is at $\beta=71/100$. Fix one of the four link colours. Its links lie on disjoint periodic lines. Delete one link per line and use gauge invariance to set the remaining forest links to the identity. Test whether their absence from polymer contacts pays the excess over the old scalar comparison. The coefficients of the source logarithm in independent face markers must agree for every choice of the deleted links. Averaging the exponential weights on these common coefficients must leave a uniform rooted estimate. Both requirements are needed.

## The two normalizations

We use $Z(\boldsymbol z)=\int\exp(\sum_p z_p u_p)\,dU$, with product probability Haar measure on the links. The Wilson action $1-u_p$ contributes an additional scalar $e^{-\sum_p z_p}$ to the partition function. Its logarithm has zero mixed derivative at distinct plaquettes.

**CITED.** Cao, Park and Sheffield (CPS), equations (1.1)–(1.5), count both orientations. Their unoriented action per face is $2N\beta_{\rm CPS}\operatorname{Re}\operatorname{Tr}U_p$. Here $N=2$, $u_p=\operatorname{Tr}U_p/2$ and $\beta=8\beta_{\rm CPS}$. Thus summing the two orientation counts on a face gives exactly $\beta^j u_p^j/j!$. Theorem 6.88 uses flexible embeddings for $\mathrm{SU}(N)$. For this calculation use their canonical symplectic version, Definition 6.20 and Propositions 6.26–6.27 leading to Theorem 6.29. The determinant identity $g^{\mathsf T}\epsilon g=(\det g)\epsilon$ for two-by-two matrices identifies $\mathrm{Sp}(1)$ with $\mathrm{SU}(2)$. At each fixed list of face counts, the sum of the contractions of the edge projectors is exactly the Haar moment in (1.5). Their finite-volume convergence statement is $\sum_K|\sum_M w(K,M)|<\infty$, with $K$ the face counts. [CPS, arXiv:2307.06790v4, abstract](https://arxiv.org/abs/2307.06790v4) and [full text, §§1.1, 6.1.2 and 6.2](https://arxiv.org/pdf/2307.06790).

**PROVED.** With $u=\cos\theta$, Haar class integration has density $(2/\pi)\sin^2\theta$ on $[0,\pi]$. Integration by parts gives $M_{2j}/M_{2j-2}=(2j-1)/(2j+2)$, starting at $M_0=1$. Odd moments vanish by the centre. This gives $M_2=1/4$, $M_4=1/8$ and $M_{10}=21/512$. Independently the fundamental pair projector is $|\epsilon\rangle\langle\epsilon|/2$ with $\|\epsilon\|^2=2$. A single plaquette holonomy is Haar. Tracing its second and fourth tensor projectors gives ranks one and two, hence $1/4$ and $2/16$ for the normalized traces. At four strands the rank also follows from the Gram matrix below. With $A_1(\beta)=\int e^{\beta u}dg$, the one-face term in $\log Z$ is $\log A_1$. Its derivative is

$$
\frac{\beta/4+\beta^3/48+O(\beta^5)}{1+\beta^2/8+\beta^4/192+O(\beta^6)}
=\frac{\beta}{4}-\frac{\beta^3}{96}+O(\beta^5).
$$

This is the expectation on the **whole torus** through degree four. To see why, fuse each Taylor power into $\mathrm{SU}(2)$ characters and factor out its scalar coefficient. Every remaining occupied face has positive spin and costs at least one Taylor order. A physical link incident to just one such face kills its integral by Haar orthogonality. Row 1886 classifies these supports through eleven faces, with minimum six, the elementary cube. Thus $\log Z-\sum_p\log A_1(\beta_p)$ starts at total degree six. Differentiating in the coupling of the marked plaquette lowers degree by one. This argument includes the vacuum denominator.

**PROVED.** Orient the six single-strand cube faces consistently. In the CPS edge sum each of its twelve links has the unique two-strand contraction, with coefficient $1/2$ by $\int g_{ij}\overline{g_{kl}}\,dg=\delta_{ik}\delta_{jl}/2$. The index at each of its eight vertices is free. The integral of the six unnormalized traces is $2^8/2^{12}=1/16$. The character $\chi_k$ of $\operatorname{Sym}^k(\mathbb C^2)$ has dimension $k+1$, and $\chi_1=2u$. GL3 in `YM4_sketch_500.tex:2195–2239` gives $b_1=2r_1$, $r_1=I_2(\beta)/I_1(\beta)$. The coefficient of $\beta$ in $b_1$ is $2M_2=1/2$. The fundamental cube activity is $(2r_1)^6/16=4r_1^6$, as in row 2117. With opposite faces marked, the coefficient of the four distinct side-face couplings in their covariance at zero is $2^{-6}/16=1/1024$. Every proper nonempty subset of the six faces has a boundary link, so all subtraction terms vanish at this monomial.

## Where the signs first matter

**CITED and applied.** The actual family realizing row 2133's rate lower bound winds once around a torus period. Row 2134, `library/gap-nodeweights-check-astra62.md`, §5, proves that each such fundamental colouring has an odd complementary link. Its proof identifies the projected polygon as a mod-two boundary if all physical incidences were even, contradicting its winding. At an odd link the CPS symplectic formula has **no matching**. The absolute map weight at that fundamental face profile is therefore exactly zero, including if two of its faces are designated as insertions. This removes the very family that costs $4r_1^m$ per polygon in the flat exterior. Extra plaquette copies change the profile and its price.

**CITED and applied.** Row 2116's elementary projected four-cycle is a $2\times2$ planar patch with eight singly incident outer sides. Its raw surface profile also vanishes. When adding two marked rims, parity is tested on all strands, marks included. A patch away from both rims retains its odd links. Row 2118's relaxed walk count bounds grouped activities from above. Row 2130's flux test and row 2133's polygon test therefore supply no inherited $0.931$ ceiling on the absolute joining sum. Its uniform rate among the surviving profiles is open.

**PROVED.** Take two distinct plaquettes $p,q$ meeting just at one link and no other marked faces. Mark each by $u$ and include one Taylor copy of each. At the shared link orient the four traces forward, using reality of each trace. At each end the private Haar links contract to the within-plaquette matching $v_1$. Each private link has a unique two-strand pairing. Along each private three-link path the identical Haar projectors compose to one projector. The two independent paths thus give the two factors $1/2$. Rephase the three four-strand singlet pairings so $v_1+v_2+v_3=0$. In components these are $\epsilon_{12}\epsilon_{34},-\epsilon_{13}\epsilon_{24},\epsilon_{14}\epsilon_{23}$, where the subscripts denote slots. Their Gram matrix is $G=6I-2J$, with $J$ the all-ones matrix. Each diagonal is four. The relation and pair norms give all off-diagonals $-2$. Since $J^2=3J$, its Moore–Penrose inverse is $G/36$. This is the CPS edge weight in this basis. The matrix of contributions before the common factor $1/(36\cdot64)$ is

$$
\big(G_{1i}G_{ij}G_{j1}\big)_{ij}=
\begin{pmatrix}64&16&16\\16&16&-8\\16&-8&16\end{pmatrix}.
$$

The factor $1/64$ comprises four half-traces and the two private projectors. The signed sum is $144/(36\cdot64)=1/16$ and the absolute sum is $176/(36\cdot64)=11/144$. The one-face means supply $(1/4)^2=1/16$ at this monomial. The covariance coefficient is zero. Only the $(1,1)$ pairing leaves the two pairs of faces disconnected as abstract maps. Keeping just the other eight terms gives $5/144$, a false connected coefficient. The edge weight of a disconnected map can depend on both components when they use the same lattice link. This is why the summation below takes the exact cumulant before its modulus. The nonzero cube calculation tests a genuine joining term at the same time.

**PROVED.** On a fixed finite torus the absolute symplectic map sum is finite for every real $\beta>0$. At a link with $2j$ strands let $V$ have the pairing tensors as columns and $G=V^*V$. The tight-frame identity of rows 2097/2101 and 2116/2117 is $VV^*=(j+1)!\,P_{\rm inv}$. It follows that $G^2=(j+1)!\,G$ and the CPS pseudoinverse is $G/((j+1)!)^2$. Each pairing vector has squared norm $2^j$. There are $D_j=(2j-1)!!$ pairings, by choosing the mate of the first slot recursively. Hence the sum of absolute edge coefficients is at most $2^jD_j^2/((j+1)!)^2\le 8^j$, since $D_j/j!=\binom{2j}{j}/2^j\le2^j$. For $k$ Taylor faces and $n$ marked plaquettes there are $4(k+n)$ strand occurrences, at most that many binary index sums, and $\sum_e j_e=2(k+n)$. The entries of the contraction tensors have modulus at most one. Including the half-traces, all raw map moduli at those face counts cost at most $2^{9(k+n)}$ times the Taylor factors. Summing the factorials gives the finite bound $2^{9n}\exp(512|\beta|\,|P|)$ before division by the positive real partition function. Row 2118's uncharged unmarked walk series diverges on each fixed torus already at $\beta=4/5$. This rules out domination of that entire walk series by the raw map sum. The exponential factor in $|P|$ leaves the volume-uniform absolute-map problem open.

## Signed surface coefficients and the forest

Use independent complex couplings $z_p$ and independent face markers $t_p$. Write $h_p=e^{z_p u_p}/A_1(z_p)-1$ and set

$$
\Xi(\boldsymbol t;\boldsymbol z)=\int\prod_p(1+t_p h_p)\,dU,\qquad
L_{\boldsymbol n}(\boldsymbol z)=[\boldsymbol t^{\boldsymbol n}]\log\Xi .
$$

The logarithm here starts as a formal series at $\boldsymbol t=0$. At $\boldsymbol t=\boldsymbol{1}$ the Wilson partition function is $\Xi\prod_p A_1(z_p)$. A nonzero multi-index $\boldsymbol n$ specifies the group of signed surfaces being summed. Explicitly, put $H(S)=\int\prod_{p\in S}h_p\,dU$. In $L_{\boldsymbol n}$ sum $\prod_{i=1}^j H(S_i)$ over ordered nonempty face sets with $\sum_i{\bf1}_{S_i}=\boldsymbol n$, with multiplier $(-1)^{j-1}/j$. This is a finite sum of products for each $\boldsymbol n$. Each $H(S)$ uses the CPS sum at fixed counts, then the scalar subtraction and the convergent face Taylor series. The colour expansion $h_p=\sum_{k\ge1} b_k(z_p)\chi_k(U_p)$ performs this same sum by fusing tensor powers of the fundamental. The two descriptions agree coefficient by coefficient by the Haar projector identity. The bounded face traces justify Taylor summation on each finite support. GL3 and its factorial series justify the character summation whenever $A_1(z_p)\ne0$. Absolute values in the bound below are taken **after this specified cancellation**. Differentiating in two face couplings marks two traces. The mixed derivative of $\sum_p\log A_1(z_p)$ vanishes at distinct faces.

At the level of CPS face copies, each occupied face in $H(S)$ carries

$$
h_p=\frac{1}{A_1(z_p)}\sum_{j\ge1}\frac{z_p^j}{j!}
                       (u_p^j-M_j).
$$

At fixed positive counts $(j_p)_{p\in S}$, expand the product of these differences. For each $D\subseteq S$ the term is the CPS map sum for the copies on $D$, times $\prod_{p\in S\setminus D}(-M_{j_p})$. Each $M_{j_p}$ is itself an isolated plaquette map sum. This describes the cancellation directly in the representation, including the isolated surfaces it subtracts. For disjoint supports joined only by fixed forest links, the next identity makes the mixed logarithmic coefficient vanish to every order.

**PROVED.** Fix a forest $T$ of physical links. The integral defining any $H(S)$ equals its value with those links fixed to the identity and all other links independently Haar. Indeed, condition on the forest matrices. Choose a gauge at one root of each tree, then transport it recursively down the tree to set each forest link to one. The conditional changes on the remaining links are fixed left and right multiplications. They preserve product Haar and all face traces. The conditional answer is thus constant. In particular the formal $L_{\boldsymbol n}$ are the **same coefficients for every forest**. This applies the forest cancellation of row 1886 to arbitrary marked products.

In that gauge, join two faces if they share a retained link. A face set factors over the components of this adjacency. A polymer $\Gamma$ is a connected nonempty face set under this rule, $E'(\Gamma)=E(\Gamma)\setminus T$, and its activity at markers $\boldsymbol t$ is $H(\Gamma)\prod_{p\in\Gamma}t_p$. Two polymers are incompatible if their retained link sets intersect. For the forests below every face retains at least three sides, so a repeated face always gives incompatibility. Expanding over face sets and taking their unique components gives exactly $\Xi$ as the finite hard-core partition function in this gauge. A monomial supported on two disconnected components has zero logarithmic coefficient, by factorization with markers outside the support set to zero. Nonzero two-mark coefficients therefore have a connected image in the lattice joining the marks.

**PROVED.** Choose one fixed colour from Carbon and Neon's four-colouring. At each vertex the four positive axes have distinct colours. A link keeps its colour on translation by one step along its own axis. In the formula of row 2116, §“Two link colours”, the linear part on the axes is the identity at even sites and $J^2$ at odd sites. The along-axis increment is $J(0)=0$. Thus this colour is a disjoint union of straight periodic lines. Remove one uniformly chosen link from each line and take $T$ to be the other links of this colour. This is a finite average of forests. Every plaquette has precisely one link of that colour. Write $g_T(p)=1$ if this link lies in $T$ and zero otherwise. For all periods at least 26,

$$\mathbb E_T g_T(p)=1-1/L_{i(p)}\ \ge\ \mu:=25/26,$$

where $i(p)$ is the axis of the fixed-colour side of $p$. The choices can be made independently. Only their one-link marginal is used.

At a nonzero fixed colouring of $\Gamma$ every used physical link has at least two distinct incident occupied faces. This follows in the original Haar integral by integrating a lone nontrivial irreducible. Equality of gauge integrals preserves the zero. Write $F=|\Gamma|$, $F_g=\sum_{p\in\Gamma}g_T(p)$ and $d_e$ for the number of its faces incident on $e$. The total incidence on retained sides is $\sum_{e\in E'(\Gamma)}d_e=4F-F_g$. Since each summand is at least two,

$$
 |E'(\Gamma)|\le 2F-F_g/2. \tag{1}
$$

This half-link saving applies to all valences and all nonzero colourings. It is the contribution of the surface cancellation to the estimate.

## A uniform bound on the joining coefficients

**PROVED, using the checked counting estimates of rows 2116–2119.** Put

$$
 x=9/50,\quad s=3/400,\quad v=7/500,\quad
 a=3/400,\quad b=1/2000,\quad c=a+b=1/125,\quad B=73/10000.
$$

Here $b$ will be the spatial decay rate. Give each face in the forest expansion the marker radius

$$ \tau_T(p)=\exp\big\{(c/2)(g_T(p)-\mu)\big\}. \tag{2} $$

For the coupling of any face allow $|z_p-71/100|\le\rho=1/10000$. Define

$$
 A_j(z)=\sum_{h\ge0}\frac{j!}{h!(j+h)!}(z^2/4)^h,\quad
 y=\frac{71/100+\rho}{4},\quad
 r=y\sup_{|z-71/100|\le\rho}\frac{A_2(|z|)}{|A_1(z)|}.
$$

GL3 gives $d_k(z):=b_k(z)k!/2^k=(z/4)^k A_{k+1}(z)/A_1(z)$. The positive series decreases with the subscript at real nonnegative argument. Thus $|d_k(z_p)|\le y^{k-1}r$ for $k\ge1$. The scalar verification below proves

$$ y<x,\qquad r\exp(2c+s+v-c\mu/2)<x. \tag{3} $$

For a retained link $e_0$ choose its pair of selected colours as in row 2118. Let $E_s,E_u$ count the distinct selected and unselected **original** links of a support, and $K=\sum_{p\in\Gamma}k_p$. Rows 2116–2119 bound each fixed-colour absolute integral by closed-walk multisets. Before the last coefficient comparison the face factors are $\prod_p |d_{k_p}|$. The planted exploration charges $sE_s+vE_u$. At the comparison weight $x^K$, each walk costs $4x^{|\ell|}$, divided by factorials of identical copies in the multiset. The total planted mass through $e_0$ is below $B$. These are the coupling-independent estimates in `library/gap-walks-push-astra62.md`, §§“Minimal blocks with zero centre parity” and “Full KP at $7/10$”, checked in `library/gap-walks-push-check-opus.md`. In particular any fixed-colour factors and extra support weights for which the charged product is at most $x^K$ use that same planted bound. The original exploration still uses every original link. Every retained-link-connected polymer through $e_0$ is among its original link-connected supports. Its character integral equals the original one, colour by colour.

For such a colouring, each face has two selected and two unselected sides. Each occupied link has degree at least two, so $E_s,E_u\le F$. Equations (1) and (2) now give

$$
\begin{aligned}
 &e^{sE_s+vE_u+c|E'(\Gamma)|}\prod_{p\in\Gamma}\tau_T(p)|d_{k_p}(z_p)|\\
 &\qquad\le y^{K-F}\Big(r e^{2c+s+v-c\mu/2}\Big)^F\le x^K .
\end{aligned}
$$

Hence for **every** one of these forests, every retained root link, and all the allowed independent couplings,

$$
 \sum_{\Gamma:\,e_0\in E'(\Gamma)}
     |H(\Gamma)|\prod_{p\in\Gamma}\tau_T(p)\,
                  e^{(a+b)|E'(\Gamma)|}\le B<a .                  \tag{4}
$$

To verify KP, sum (4) over retained links of a test polymer $X$. Every polymer incompatible with $X$ occurs in the sum. Apply the rooted theorem of Sussman–Alpoge quoted above with root price $a|E'(X)|$ and with $e^{b|E'(\Gamma)|}$ in the activity.

For distinct plaquettes $p,q$, let $R$ be the periodic lattice graph distance between their vertex sets. Fix any retained side $e_p$ of $p$. A connected logarithm term using $p$ has a polymer containing $p$, so it can be rooted at a polymer using $e_p$. Bounding by the sum over root positions changes the series factorial $1/j!$ to $1/(j-1)!$. If the term uses $q$ as well, the union of its retained sides contains a connected graph meeting both marks. Each single face retains a connected path through its four vertices. The faces of a polymer and the polymers of a connected cluster meet along retained links. Thus $\sum_i |E'(\Gamma_i)|\ge R$, including for a cluster wrapping around the torus. The same inequality holds for row 2139's distance between link supports, where links in a common plaquette are adjacent. Indeed the retained sides of each face form a clique in that graph, and these cliques connect both marks. The rooted theorem bounds the descendants of a root $\Gamma$ by $\exp(a|E'(\Gamma)|)$. Summing this last root by (4) and collecting equal marker monomials gives

$$
 \sum_{\boldsymbol n:\,n_p n_q>0}
     |L_{\boldsymbol n}(\boldsymbol z)|\,\tau_T^{\boldsymbol n}\,e^{bR}\le B .
                                                                  \tag{5}
$$

The same rooted argument with the single mark $p$ gives a bound $B$ without a distance factor. The left side of (5) retains exactly the signed groups specified by the face markers, including every order and every connected branching.

Now $\mathbb E_T\log\tau_T^{\boldsymbol n}=(c/2)\sum_u n_u(\mathbb E_T g_T(u)-\mu)\ge0$. By convexity $\mathbb E_T\tau_T^{\boldsymbol n}\ge1$. Since the **actual** $L_{\boldsymbol n}$ are independent of $T$, averaging (5), first for any finite list of indices, proves

$$
 \sum_{\boldsymbol n:\,n_p n_q>0}|L_{\boldsymbol n}(\boldsymbol z)|
        \le B e^{-bR}.                                             \tag{6}
$$

There is no factor for the number of forests or the volume. The one-mark bound transfers in the same way. It gives absolute convergence of the full series at $\boldsymbol t=\boldsymbol{1}$ on each finite torus by summing over its faces. To identify the sum, set every $t_p=\lambda$. For $|\lambda|<1$, exponentiation of the convergent logarithm gives $\Xi(\lambda\boldsymbol{1})$ by the formal identity at zero and analytic continuation. Absolute convergence gives the same identity at $\lambda=1$ by radial continuity.

For precision about differentiating at this boundary, the scalar comparison (3) is strict uniformly on the closed source discs. It therefore also holds after multiplying $r$ by some fixed $1+\varepsilon>1$. The argument then gives the one-mark bound with the extra factor $(1+\varepsilon)^{|\boldsymbol n|}$. The tails on a fixed torus converge uniformly in the sources. Thus the sum at unit markers is holomorphic inside the source discs and represents a logarithm of the actual partition function after restoring $\sum_p\log A_1(z_p)$. Cauchy's integral formula on the two marked discs and (6) yield the **summability of the marked surface coefficients themselves**,

$$
 \sum_{\boldsymbol n:\,n_p n_q>0}
  \left|\partial_{z_p}\partial_{z_q} L_{\boldsymbol n}
                     \big|_{\boldsymbol z=(71/100)\boldsymbol{1}}\right|
       \le \rho^{-2}B e^{-bR}.                                     \tag{7}
$$

For example apply the two circle integrals to a finite list of indices and then take the supremum over the lists. Use radii increasing to $\rho$ and apply the uniform bound to the sum inside the integrals. Terms omitting either mark have derivative zero. At real sources the sum of the signed derivatives is $\langle u_pu_q\rangle-\langle u_p\rangle\langle u_q\rangle$ by differentiation of the Wilson integral. This proves SURF with

$$
\boxed{\displaystyle
 \big|\langle u_pu_q\rangle_c\big|\le 730000\,e^{-R/2000}
 \quad \text{at }\beta=71/100 .}
$$

Coincident or touching supports also satisfy the bound at $R=0$ since $|u|\le1$. The same constants hold for $1-u_p$. Finite linear combinations of these plaquette insertions have the prefactor multiplied by the two coefficient $\ell^1$ norms, with the distance between the respective supports.

## Scalar verification of (3)

**PROVED by rational inequalities.** On the indicated disc, $|z|\le7101/10000$, $\operatorname{Re}z\ge7099/10000$, and $t=|z|^2/4<19/150$. In particular $y=7101/40000<9/50$. The first correction of $A_2(|z|)$ is $t/3$, and each subsequent term is at most $t/8$ times its predecessor. Hence

$$
 A_2(|z|)\le1+\frac{t/3}{1-t/8}
       <1+\frac{152}{3543}<\frac{1043}{1000}.
$$

For the denominator use the half-trace Haar integral and $\cos v\ge1-v^2/2$. Put $w=(\operatorname{Re}z)^2$. Then $w>5039/10000$ since $7099^2=50395801$. Also $w^2>1/4$. The nonnegative first three terms at real argument give

$$
 |A_1(z)|\ge(1-\rho^2/2)(1+w/8+w^2/192)
   >\frac{999999}{1000000}
           \left(1+\frac{5039}{80000}+\frac1{768}\right)
   >\frac{4257}{4000}.
$$

For a short check of the last inequality, $1/768>103/80000$, hence the parenthesis exceeds $1+5142/80000$. The product loses less than $2/10^6$ when replacing one by $999999/1000000$, since the parenthesis is below two. The resulting lower bound is greater than $1+5140/80000=4257/4000$. We have

$$
 r<\frac{7101\cdot1043}{10000\cdot4257}<\frac{87}{500},
 \qquad 20\cdot87\cdot4257-7101\cdot1043=837 .
$$

The exponent in (3) is $3/80-1/260=7/208$. Integrating $1/(1+t)\ge1-t$ from $0$ to $1/29$ gives $\log(30/29)\ge57/1682>7/208$. The last cross-product difference is $82$. Thus $r e^{7/208}<(87/500)(30/29)=9/50$. This proves (3) on the whole source disc.

**PROVED, comparison to the incoming endpoint.** Even with the smaller spatial weight $b=1/2000$, the old scalar test with every physical link charged fails at this real coupling. Here $1/8<t=\beta^2/4<19/150$. The series give $A_2>25/24$ and $A_1\le 1+(t/2)/(1-t/6)<938/881$. Since $e^{3/80}>83/80$, its required price satisfies

$$
 \frac{\beta}{4}\frac{A_2(\beta)}{A_1(\beta)}e^{3/80}
 >\frac{71}{400}\frac{25}{24}\frac{881}{938}\frac{83}{80}
 =\frac{9}{50}+\frac{24841}{144076800}.
$$

The saving in (1) and its transfer by a common signed coefficient in (5) pay for this failure. The comparison concerns the specified prices of rows 2118/2152. It places no universal ceiling on other counting arguments.

## Verification and scope

**PROVED** here means a written proof by the author, using the previously checked inputs named above. Equations (1)–(7), including the volume-independent rooted bound, are the new argument requiring a cross-provider check. The scalar comparisons and the finite contractions have hand derivations. The fixed-coupling result concerns the two neutral plaquette insertions in the bare lattice measure. The Clay continuum mass gap remains open.

[Exact diagnostic](../ym4d-surfaces/check.py) and [run output](../ym4d-surfaces/check.out). The Python run uses rational arithmetic, constructs the four-strand entries from $\epsilon$ and glues the individual indices of the oriented cube. It passed all assertions with single-thread limits. The sandbox declined the priority adjustment and the subsecond run finished at normal priority. The written proof is independent of the run.

[Lean replay source](../ym4d-surfaces/SurfaceChecks.lean). The eight theorem statements are the four-strand Gram table, the signed and absolute sums, the Haar and cube arithmetic, the source-disc range, the denominator bound, the forest price, the uncut price, and the final prefactor and coupling comparison. The intended trusted base is the Lean 4.36.0 kernel with `Init` and ordinary `decide`. Each theorem has a final `#print axioms`. Local kernel replay was unavailable. The analytic theorem is proved in the text. The lead can replay with `lean -j1 -M 1500 ym4d-surfaces/SurfaceChecks.lean` in the prescribed toolchain.

The arXiv HTML endpoint was unavailable. The source check used the abstract and the indicated sections of the authors' full PDF. [Requested HTML](https://arxiv.org/html/2307.06790) and [authors' full text](https://arxiv.org/pdf/2307.06790).

RESULT: PROVED in the written argument by a signed joining-surface sum at bare Wilson SU(2) beta = 71/100 on every rectangular four-torus with all periods even and at least 26, for normalized plaquette traces with C = 730000 and m = 1/2000 in lattice units. Author proof awaiting cross-provider check. No kill kind applies.
