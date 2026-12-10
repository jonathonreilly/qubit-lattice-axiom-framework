gpt-6.2-astra, max effort, commit 747eddd26567119ab8a8d0855ace235d064e1a45, not an audit.

## Repo search

**CITED.** The target-specific prior note is absent at this pin. The lead's November 8 digest covers main and PRs 10114, 10133, 10134 and 10141 on earlier ultraviolet tasks. I checked its closest spectral hit, the positive one-step loop quadratic form on PR 10114 at `f76f6c649cff`, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md`, lines 106–149. Main at `8b11ae2bb95e`, `research/mass-gap/library/gap-skeleton-max.md`, lines 190–195, leaves uniform hypercontractivity as an input. Neither gives a physical-time upper trace bound. [Lead's repo search](prior/repo-search-2026-11-08.md)

**CITED.** Row 1163 already controls the omitted degrees in a polynomial compression of the neutral transfer. Row 1127 packs isolated projective planes to obstruct absolute support bounds for a twist at fixed couplings in [2.3,2.6]. Row 1133 detects the doubled cover by winding tubes in a support expansion of the logarithm. Row 1304 supplies the weak-coupling limit for the SU(2) squaring map. I used those last three results. Searches of the registry, the permitted lane notes, and the YM paths on the named refs and PR 10144 found no entry for the signed sum (2), its cancellation (5), the exterior estimate (8), or the common deletion used in (9). [Row 1163, lines 125–152](gap-solve10-astra62.md) · [Row 1127, lines 118–205](gap-w-astra62.md) · [Row 1133, lines 77–110](gap-council-comb-astra.md) · [Row 1304, lines 113–128](gap-positivity-astra62.md)

## Result at one physical side

**PROVED by hand, pending independent review.** On each of the four spatial shapes, removing a specified $O(D^2(\log D)^2)$ plaquettes while retaining every twist face makes all eight electric-twist ratios $1+O(D^{-p})$ for any prescribed $p>0$. Equation (10) expresses the physical twist free energy to that accuracy through the cost of restoring those plaquettes. That cost and the neutral excited trace still require physical-size estimates.

For a specified part of the full untwisted SU(2) fold, summing every local plaquette choice bounds its absolute contribution by $C\exp[-cD^4/\log D]$. This class includes a family of connected surfaces whose signed contribution alone grows as $(4/3)^{s+o(s)}$ for $s\asymp D^4$. The adjoint supplies that leading rate. Equation (8) allows exterior interactions to break a growing number of the links used for exact Haar integration.

**CITED (family).** Take $r=1$ for a specified side; all results below also hold for every fixed positive integer $r$. Fix one SA choice of odd $L$ above the release threshold, its supplied $M,\delta$, and $0<g_0<\delta$. Set $a=L^{-k},\ D=rL^k,\ \beta=\mathrm{betaAt}(L,M,k,g_0)$. The whole-sequence coupling limit is $\beta/(k\log L)\to11/(3\pi^2)$, so $\beta\asymp\log D$ and $\beta\to\infty$. Use all sufficiently late $k$, with $D\ge3$, $\beta\ge1$, and the fixed geometric boxes fitting as specified below. No divisibility of $D$ by a patch spacing is needed. [Bare coupling, line 151](../lean/gapchain/GapChain/Stage0.lean) · [Whole-sequence limit, lines 40–63](../ym4d-cmteu-campaign/GapChain/CampaignArch.lean) · [Seed quantifiers, lines 26–37](../ym4d-cmteu-kernel-seed/GapChain/SeedStatement.lean)

## Cheap falsifier, specified before calculation

I group every nontrivial spin into a single occupied-plaquette label, then forget which of the sixteen sheets was occupied. The proposed upper bound takes absolute values of the difference on this common support space. The test object is the product of a coordinate loop with the boundary of a transverse unit square. On the base of side 3 it must have 12 faces. Its full inverse image on the connected cover of side 6 must have eight edge-connected components of 24 faces, with two incident faces per surface edge. Sixteen disjoint copies must instead give sixteen components of 12 faces. Any different count rejects the proposed cover cancellation. A second test uses a rational toy surface multiplier 1/2 on the same two geometries. Centering the nonempty-support indicator at its cover value must give zero on the cover and a strictly positive integral on the disjoint copies. These are geometry and algebra tests. The four-dimensional Wilson trace is the quantity still to bound.

**CHECKED by the Lean 4.36.0 kernel.** The side-3 and side-6 counts and the rational zero/strict-positivity test passed. The enumeration joins transverse edges sharing a vertex, checks degree two at every vertex, and extrudes each component around the full longitudinal circle. In the toy test a component of area $a$ has empty weight 1 and occupied weight $2^{-a}$. The nonempty weight was also computed by conditioning on the last component. The successful standalone file is `CruxV.lean` in the assigned `lean-replay/r2417` scratch directory. An earlier full-face enumeration exceeded the 4000 MB kernel limit. The transverse enumeration ran within it. The successful check used `import Init`, plain `decide` and no native evaluator. Its complete axiom output was

```text
'CruxV.small_geometry' does not depend on any axioms
'CruxV.covered_geometry' does not depend on any axioms
'CruxV.toy_center' does not depend on any axioms
```

## The two volumes on a common support space

**CITED.** Normalize $w(g)=\exp[-\beta(1-x(g))]$, $x=\operatorname{Re}\operatorname{tr}(g)/2$, by $c=\int w\,dg$. Put $f=w/c,\ h=f-1,\ K=1/c$. Write $a_d=I_d(\beta)/I_1(\beta)$ for the convolution eigenvalue in the representation of dimension $d$, so $a_1=1$. All Haar measures are probabilities. These are the action and one-link character formula of Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text. I used the outline index, chunk 01 lines 25–30 and 68–71, chunk 02 lines 88–93 and its GL8 entry, and the obligations at outline lines 588–599. CA-I lines 2705–2712 specify the limits of the theorem in that account. [Wilson measure](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L238-L280) · [Convolution](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2195-L2243) · [Physical transfer](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2313-L2335) · [Complete account I, theorem scope](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L2705-L2712)

**PROVED.** Let $Y$ be the periodic $D^4$ lattice. The disconnected cover $X_s$ consists of sixteen copies of $Y$. The connected cover $X_c$ has side $2D$. Denote either covering map by $\pi$. Expand each $f=1+h$, and record only the **union** $A$ of occupied base plaquettes, forgetting all lift multiplicities and representation labels. The signed weight on this finite space is
$$
 \mu_X(A)=\sum_{\pi(B)=A}\int\prod_{p\in B}h(U_p)\,dU,\qquad
 \mathcal Z_X=\sum_A\mu_X(A)=Z_X/c^{96D^4}.
$$
For $\nu=(\mu_{X_s}-\mu_{X_c})/\mathcal Z_{X_s}$ one has $\nu(1)=1-e^{-\Phi_2}$. Thus $\sum_A|\nu(A)|\le 1-e^{-1/100}$ would suffice at a given cutoff. It already takes the volume difference and sums all spins and lift choices on a support before using the triangle inequality.

**PROVED (surface integrals).** On a connected closed plaquette surface with two faces at each edge and circular vertex links, every nonempty proper face set has an exposed edge. The $h$-integral of such a set vanishes since $\int h=0$. This applies in each lifted component. On an orientable torus with $F$ faces the integral of the product of $f$'s is $H(F)=\sum_{d\ge1}a_d^F$. On a projective plane $P$ with $m_0$ faces it is $H_P=\int f^{*m_0}(g^2)\,dg$. To see these formulas, expand $f=\sum d\,a_d\chi_d$. Absolute convergence follows from GL3 and $|\chi_d|\le d$. Integration along a shared edge forces equal labels and glues two faces at a factor $1/d$. Cutting to a polygon leaves a commutator on the torus and a square on the projective plane. Schur orthogonality gives $\int R_d([u,v])\,du\,dv=d^{-2}I$, and the remaining character on the square gives the stated convolution. These calculations and the fixed embedded 88-face $P$ are prior work in row 1127. The nonorientable surface formula goes back to Drouffe–Zuber and Witten. [Polygon and cubical construction, lines 57–92](gap-w-astra62.md)

**PROVED (weak-coupling input).** $H_P\to1/4$ as $\beta\to\infty$. Under normalized SU(2) Haar the squaring map has density $\rho(v)=1/[2(1+x(v))]$ relative to Haar. This follows by folding the angle $2\theta$ into $[0,\pi]$ in the class density $2\sin^2\theta/\pi$. Thus $\rho(I)=1/4$ and $\int\rho=1$. Off every neighbourhood of $I$, $f$ tends uniformly to zero by comparison with a smaller cap about $I$. For any fixed convolution power, choose a neighbourhood whose $m_0$-fold product lies in the prescribed one. At least one factor lies outside it and the convolution of all other probability densities preserves its supremum bound. Integration against $\rho$, separating a small neighbourhood of $I$, proves the limit. The same cap concentration implies $a_d\to1$ for each fixed $d$ by integrating $\chi_d/d$. Finally $K\le C(1+\beta)^{3/2}$: the angle cap of radius $(1+\beta)^{-1/2}$ has Haar mass at least a constant times $(1+\beta)^{-3/2}$, and $w\ge e^{-1/2}$ there. The square-map argument is row 1304 applied to the isolated plane. [Square map and its localization, lines 113–128](gap-positivity-astra62.md)

## A support bound fails with the full physical denominator

**PROVED.** For $\beta\to\infty,\ \beta=O(\log D)$ the above sufficient absolute bound diverges. In fact three binary observations of $A$ suffice to witness the divergence. Here all constants are independent of $D,\beta$.

Take the thin torus $T$ of the falsifier, with $F=4D$. A first circuit in its longitudinal coordinate changes the cover sheet, and the transverse square bounds a disk. Consequently its connected-cover inverse image consists of eight tori of area $2F$. For any surface $S$, write $N(S)$ for the plaquettes containing at least one of its edges and call $N(S)\setminus S$ its guard. Test whether the guard of $T$ is empty and whether $A$ hits $T$. With $u=H(F)^{16}$, $v=H(2F)^8$, define the bounded function
$$
 O=\mathbf1_{\{\mathrm{guard}(T)\ {\rm empty}\}}
       \big(\mathbf1_{\{A\cap T\ne\varnothing\}}-1+1/v\big).
$$
After the guard is emptied, all links of the surface integrate independently of the exterior. A lifted torus contributes 1 if empty and $H-1$ if hit. Thus integrating $O$ over its marked region gives **exactly zero on $X_c$** and $u/v-1$ on $X_s$, for every exterior in the support expansion. Since $0\le a_d\le1$, the latter is at least $H(F)^8-1\ge8a_2^F$.

Pack $m\ge c_1D^4$ translations $P_i$ of the fixed projective plane with disjoint guards and closed neighbourhoods avoiding $N(T)$. A fixed grid of cells larger than twice the bounding box with its collar supplies these translations. The tube occupies only $O(D)$ cells. For each $i$, $E_i$ means an empty guard and at least one hit on $P_i$. Its integrated local signed weight in sixteen copies is $\alpha=H_P^{16}-1$. Each nonempty proper face set has zero weight there. Eventually $-\alpha\ge1/2$.

The third observation is the parity of the number of $E_i$'s. Multiply $O$ by $\prod_{i=1}^m(1-2\mathbf1_{E_i})$. Expand only this last finite product. For a specified index set $J$, the connected-cover marker still integrates to zero. In the other cover the answer is $(u/v-1)\alpha^{|J|}R_J$, where $R_J$ is the integral of the ordinary positive $f$'s outside the preimages of $N(T)$ and the selected $N(P_i)$. Restoring the removed factors costs at most $K$ apiece. Hence $R_J/\mathcal Z_{X_s}\ge K^{-16(q_T+q_0|J|)}$, where $q_T=|N(T)|\le24F,\ q_0=|N(P)|\le24m_0$. No exterior sign was discarded to get this inequality. The coefficients $(-2\alpha)^{|J|}$ are positive. The bounded test function therefore gives
$$
 \sum_A|\nu(A)|\ \ge\ 8a_2^{4D}K^{-16q_T}
       \big(1+2|\alpha|K^{-16q_0}\big)^m.                         \tag{1}
$$
Eventually $a_2\ge1/2$. The logarithm of the right side is at least
$c_2 D^4(1+\beta)^{-24q_0}-C_2D\log(2+\beta)$, which tends to infinity on the stated ray. Row 1127 gives the packing argument for a twist on a fixed coupling interval. The cover-centered observable here removes the other exterior exactly on the untwisted fold. Equation (1) concerns a particular triangle inequality. It leaves the signed value $\nu(1)$ free.

## A signed test on connected surfaces

**Test specified before calculation.** The possible repair to (1) is to remove disconnected contributions with the logarithm, then sum over every choice of a local crosscap on the surviving connected surface. At four available sites set the limiting multipliers for a single doublet, a single adjoint and a repeated doublet equal to $-1/2,1/3,1/4$, respectively. The sum over the sixteen choices must give $1/16,256/81,625/256$ in that order. If the repeated-doublet sum is at least the adjoint sum, the proposed separation of the logarithmic remainder fails this test. This finite test addresses the proposed series estimate; the Wilson coefficients will be used at their actual coupling in the proof.

**CHECKED by the Lean 4.36.0 kernel.** Enumerating the four binary choices by successive list doubling gives the three stated rational values and their strict comparison. The additional axiom output was

```text
'CruxV.four_sites' does not depend on any axioms
```

**PROVED (signed sum of connected surfaces).** For every fixed admissible SA side there is an explicit class of connected closed surfaces with $s\asymp D^4$ independent choices of whether to attach a projective plane. Sum over **every** choice with its original sign. In the exact expansion of the untwisted **logarithmic** fold by base plaquette support, the resulting single number $W_D$ satisfies
$$
       W_D>0\quad\hbox{eventually},\qquad
       \lim_{k\to\infty}s^{-1}\log W_D=\log(4/3).                    \tag{2}
$$
In the logarithmic electric twist free energy on the base cube, for a twist pairing oddly with the same surfaces, their entire signed contribution $V_D$ satisfies
$$
      |V_D|\ \le\ C\exp\!\left[-c_3D^4
                 \frac{\log\log D}{\log D}\right]                   \tag{3}
$$
at all sufficiently late cutoffs. The constants in (3) are positive and cutoff independent. The number in (2) is a subsum, and the bound in (3) pays only the indicated subsum. Both use all representation labels.

**Definition of a contribution.** For $A$ a set of base plaquettes, integrate $f$ on $A$, with factor 1 on every other face, and call the answer $Z_Y(A)$. For the connected cover use the complete inverse image. Put
$$
 D(A)=16\log Z_Y(A)-\log Z_{X_c}(\pi^{-1}A),\qquad
 d(S)=\sum_{A\subseteq S}(-1)^{|S|-|A|}D(A).
$$
Then $\Phi_2=\sum_{S\subseteq P(Y)}d(S)$ by finite inclusion–exclusion, with exactly the original Wilson normalization since the face counts cancel. For a prescribed twist $v$ define $g_v(S)$ by the same inclusion–exclusion on $\log Z_Y(A)-\log Z^v_Y(A)$. On the twist stack $Z^v$ uses $f(-U_p)$. Its full sum is $-\log z_v$. Both masked integrals are positive. This is the logarithmic support expansion of row 1133. Its thin tubes already give an $\exp(cD)$ lower bound on the sum of absolute coefficients. Equations (2) and (3) concern signed sums with neither a factorized exterior nor a volume denominator approximation. [Earlier support coefficient and tube calculation, lines 77–110](gap-council-comb-astra.md)

**Construction.** Use the finite cubical surgery of row 1127, lines 83–89. In a planar patch it removes a face, takes the 88-face projective plane with one face removed, and joins the two rims by eight tube faces. It replaces a disk by a punctured projective plane and adds $94$ faces. Fix an integer $R$ so the surgery, its rim and a one-link margin all fit within radius $R$ of the removed face in the coordinate sup norm. This exists by the displayed finite construction. Fix $h_0=8(R+1)$ before choosing $D$. These two symbols denote geometric constants.

In a coordinate two-torus take $m=2\lfloor D/(2h_0)\rfloor$ rows at heights $h_0j,\ 0\le j<m$. In each traverse the horizontal interval from 1 to $D-2$, reversing direction on successive rows. Join each end vertically to the next row at that same horizontal coordinate. Return from the last row to the first through the periodic boundary. The path is a simple closed polygon $\gamma$. Horizontal pieces have distinct heights. Each vertical piece lies in a separate height gap and meets horizontal pieces only at its two ends. Since $m$ is even, $\gamma$ winds once vertically and zero times horizontally. Its length is $m(D-3)+D$.

In coordinate pairs $(x,y)$ and $(z,w)$ take the product of two copies of this polygon. The resulting embedded torus has
$$
 F=[m(D-3)+D]^2\asymp D^4.
$$
Choose root faces in the horizontal $xz$ planes at all pairs of row heights. In each horizontal interval choose the starting coordinates $x,z$ in $h_0\mathbb Z\cap[h_0,D-2h_0]$. Writing $p$ for the cardinality of this last set, there are $s=m^2p^2\asymp D^4$ root faces and $F/s\to h_0^2$. The radius-$R$ boxes of these faces are disjoint, including across periodic seams. Inside each box the product is a single flat sheet: the other horizontal rows and both end columns are farther away than $R+1$. The surgery can therefore be installed independently at any subset $J$ of the sites, after permuting axes. The new surface $S_J$ is distinguished by its missing root faces. It is a torus with $j=|J|$ crosscaps and has $F+94j$ faces. All of this holds for every sufficiently large integer $D$, including odd $D$.

The two original generators change cover sheets in the $y$ and $w$ directions. A new generator inside a surgery box has no displacement. Every segment of a loop within such a box can be replaced, for computing displacement, by an arc on the rim; the original generators can be drawn avoiding the removed disks. Hence the image in the deck group has order four. Upstairs there are four components. Each is a degree-four torus cover with four copies of each chosen local surgery. This can also be seen by first lifting the torus with the selected open disks removed, then doing the surgery in every lifted disk. Choose time $y$ and the $yw$ twist stack at fixed $y,w$. Its mod-two pairing with the original product is one, since each polygon winds once in the corresponding coordinate. Each replacement has the same rim and occurs in a contractible box, preserving that pairing.

**Exact evaluation on a support.** On every proper subset of the faces of $S_J$, repeatedly integrate an exposed edge. Each such integration replaces its sole $f$ or $f(-\,\cdot\,)$ by 1. Every nonempty proper subset has an exposed edge by connected face adjacency and degree two. Every lifted component has the same exposed-edge property for proper subsets. Thus the Möbius coefficient on $S_J$ equals its full masked log difference. No other three- or four-dimensional mask appears in this evaluation.

Let $\epsilon_d=(-1)^{d-1}$, $b_d=a_d^F$, and $t_d=\epsilon_d a_d^{94}/d$, for $d\ge2$. SU(2) has both $\chi_d(-U)=\epsilon_d\chi_d(U)$ and $\int R_d(g^2)\,dg=(\epsilon_d/d)I$. For the latter, the integral is scalar by conjugation. The trace character at angle $2\theta$ has frequencies $2(d-1-2i)\theta,\ 0\le i<d$. Under $2\sin^2\theta\,d\theta/\pi$, the constant contributes 1, and the pair of frequencies $\pm2$ contributes $-1$. All higher pairs integrate to zero. Odd $d$ has the constant and even $d$ has the pair. In a one-face polygon with one handle and $j$ crosscaps, the independent polygon letters give one commutator and $j$ squares. The commutator factor $d^{-2}$ cancels the two dimension factors from the disk kernel and the final trace. This proves the following values, including normalization, by the same character gluing used above:
$$
 \begin{split}
 H_j&=1+\sum_{d\ge2} b_dt_d^j,\qquad
 H_j^v=1+\sum_{d\ge2}\epsilon_d b_dt_d^j,\\
 \widehat H_j&=1+\sum_{d\ge2} b_d^4t_d^{4j},\\
 d(S_J)&=16\log H_j-4\log\widehat H_j,\qquad
 g_v(S_J)=\log H_j-\log H_j^v.                                   \tag{4}
 \end{split}
$$
Here $\widehat H_j$ is for **one** connected component of the cover. The cubical construction and the signed polygon integral are due to the earlier rows. Row 1127, lines 181–205, sums crosscap choices in a twist-odd partition weight at bounded coupling. In (4) the logarithm also couples different representations, including words of arbitrarily high length.

**Bound for the representation tail.** For $\beta\ge1$ put $q=\exp[-3/(8\beta)]$. Then $a_d\le q^{d-1}$. Here is the bound from row 843, Lemma 3.1. For $n\ge1$, under the density proportional to $e^{\beta x}(1-x^2)^{n-1/2}$ on $(-1,1)$, the mean $u_n$ equals $I_{n+1}/I_n$, and $(2n+1)u_n=\beta\,\mathbb E(1-x^2)$. The integral formula follows by integrating the exponential series termwise using the beta integral; the second identity follows by integrating the derivative of $e^{\beta x}(1-x^2)^{n+1/2}$. Hence $(2n+1)u_n\le\beta(1-u_n^2)$, so $1-u_n\ge a/(2a+\beta)$ with $a=n+1/2$, by the positive root of the quadratic. This is at least $3/(8\beta)$ when $\beta\ge1$. Multiplying the successive ratios gives the claim. In particular
$$
 u=\sum_{d\ge2}b_d\le q^F/(1-q^F).
$$
On the stated family $F/\beta\to\infty$, so $u<1/2$ eventually. This is the small parameter for expanding the logarithms **on these isolated surfaces**. It requires no convergent expansion for the four-dimensional lattice at its physical coupling. [Bessel ratio proof, lines 157–167](gap-q8test-opus.md)

**Proof of (2).** Set $W_D=\sum_{J}d(S_J)$. In $\sum_J\log H_{|J|}$, the linear term in the logarithm becomes
$$
                \sum_{d\ge2} b_d(1+t_d)^s .
$$
For a word $(d_1,\ldots,d_l)$ in the $l$-th term of the logarithm, write $b_*=\prod_i b_{d_i}$, $t_*=\prod_i t_{d_i}$. The binomial sum over $J$ is exactly $b_*(1+t_*)^s$, with log coefficient $(-1)^{l+1}/l$. The series is absolutely convergent at each finite $D$ since $u<1/2$, and there are only $2^s$ choices to sum. For $l\ge2$, $|t_*|\le1/4$. The sum of absolute values of the resummed nonlinear terms is at most
$$
             (5/4)^s\sum_{l\ge2}u^l/l\le (5/4)^s .
$$
Likewise $0\le\sum_J\log\widehat H_{|J|}\le (17/16)^s\sum b_d^4\le (17/16)^s$, using $\log(1+x)\le x$ at $x\ge0$.

Every resummed linear term is nonnegative. For even $d$ its per-site factor is at most 1. For odd $d\ge3$ it is at most $4/3$. The adjoint, $d=3$, supplies at least $a_3^F(1+a_3^{94}/3)^s$ by itself. Since $a_3\to1$ and $F/s$ stays bounded, this term has logarithm $s[\log(4/3)+o(1)]$. Both error bases are strictly smaller than $4/3$. The linear sum is at most $u(4/3)^s$. Substitution in (4) proves (2), including eventual positivity. The doublet alone would have supplied $a_2^F(1-a_2^{94}/2)^s$ and would have missed the leading term.

**Proof of (3).** Put $V_D=\sum_J g_v(S_J)$. In the word just used the twist inserts $\epsilon_*=\prod_i\epsilon_{d_i}$. Only $\epsilon_*=-1$ survives the log difference, with a factor 2. For every surviving word $t_*<0$. This yields at once $|V_D|\le 2\sum_{l\ge1}u^l/l$. A stronger bound keeps the suppression at the $s$ sites.

Write $n=\sum_i(d_i-1)$, $A_*=\prod_i a_{d_i}$. There are $2^{n-1}$ ordered words of cost $n$, by inserting separators in a row of $n$ ones. Also $b_*=A_*^F\le e^{-3Fn/(8\beta)}$ and $\prod_i d_i\le2^n$. For $n\ge N=\lfloor(\log_2\beta)/2\rfloor$ bound $(1-|t_*|)^s\le1$ and sum the geometric series in $2e^{-3F/(8\beta)}$. Its tail is at most $C\exp[-cF\log\beta/\beta]$ for sufficiently late cutoffs. For $n<N$, if $A_*<1/2$, the word already costs at most $2^{-F}$. Otherwise
$$
       |t_*|=A_*^{94}/\prod_i d_i\ge 2^{-94}/\sqrt{\beta},
       \qquad (1-|t_*|)^s\le e^{-2^{-94}s/\sqrt{\beta}} .
$$
There are at most $2^N\le\sqrt\beta$ short words. Since $s\asymp F\asymp D^4$ and $\beta\asymp\log D$, all three bounds give (3). This estimates every mixed representation appearing in the logarithm. An identification of one representation label on one isolated sheet with a state of the four-dimensional Hamiltonian is unnecessary.

## Completing the local plaquette sums cancels the adjoint contribution

**PROVED.** There is a larger explicit class containing **all** the supports of (2) whose signed contribution to the **full untwisted fold** satisfies
$$
 \left|\sum_{B\subseteq S\subseteq B\cup G}d(S)\right|
      \le C\exp[-c_4 D^4/\log D] .                                 \tag{5}
$$
Here $B$ consists of the ordinary faces of the winding torus with all $s$ chosen root faces removed. Write $G_i$ for the union of the original root face and every face of its alternative filling (punctured projective plane and tube), and $G=\bigcup_i G_i$. No faces outside $B\cup G$ enter this class. The sum includes partial fillings and configurations using the original and alternative fillings together. In particular the supports in this interval other than the $S_J$ contribute **exactly** $-W_D+O(\exp[-c_4D^4/\log D])$. This cancellation holds at the original Wilson coupling with all spins, through an integral with four boundary links per patch.

**Proof.** For each $i$ the only common links of $G_i$ and $B$ are the four links on its square rim. The patches have disjoint links, and each lifts to sixteen disjoint copies. Keep all faces of $G_i$ and integrate its interior links with the ordinary positive Wilson weight $f$. The resulting positive function of the four rim links is a central function $K_i(g)$ of the boundary product. Indeed vertex gauges on a connected four-link rim set three links to the identity and conjugate the fourth. An arbitrary such rim transformation extends to a change of integration variables at the interior links. Let $m_i=\int K_i(g)\,dg>0$. After division by $m_i$, its multiplier in dimension $d$ is
$$
       b_{i,d}=m_i^{-1}\int K_i(g)\,\chi_d(g)/d\,dg,\qquad
       b_{i,1}=1,\quad |b_{i,d}|\le1 .
$$
The cost of sewing is therefore an exactly retained scalar per patch and a multiplier of absolute value at most one per transmitted representation. This argument also allows any finite positive gauge-invariant patch with this same rim, disjointness and lifting property.

To verify the claimed grouping, finite Möbius inversion on the faces of $G$ gives
$$
 \sum_{B\subseteq S\subseteq B\cup G}d(S)
    =\sum_{A\subseteq B}(-1)^{|B|-|A|}D(A\cup G).                  \tag{6}
$$
In the face adjacency graph of the punctured torus $B$, adjacency across ordinary shared edges connects all its faces. Removing separated open square disks from the torus leaves its interior path connected, and a path between face interiors can be perturbed away from vertices and made transverse to the internal edges. Equivalently, an edge path in the dual grid can go around each removed square in its disjoint collar. Every lifted component has the same property and maps onto $B$. Along the ordinary shared edges two character labels must coincide. A missing face has only the trivial character, so if $A\subsetneq B$, every ordinary face in every component has trivial label. Its integral reduces to the product of the $m_i$'s, with the correct number of copies, and $D(A\cup G)=0$.

For the full $B$, put $z_d=a_d^{F-s}\prod_i b_{i,d}$ for $d\ge2$. Gluing each $K_i$ in place of a disk gives the torus character formula with these multipliers. This use of an integrated rim density only needs its individual character integrals: glue the ordinary $f$ edges first, then use Schur orthogonality on each rim. Absolute summability follows already from the ordinary faces and, at each fixed finite lattice, from the absolute Fourier sum of each ordinary $f$. The scalar normalization on sixteen copies is $(\prod_i m_i)^{16}$ in both volumes. Formula (6) thus equals
$$
       16\log\!\left(1+\sum_{d\ge2}z_d\right)
          -4\log\!\left(1+\sum_{d\ge2}z_d^4\right).                 \tag{7}
$$
The signs of the individual patch multipliers can be arbitrary. The bound
$\sum |z_d|\le q^{F-s}/(1-q^{F-s})$ tends to zero since $F-s\asymp D^4$. Applying $|\log(1+x)|\le2|x|$ for $|x|\le1/2$ proves (5). The small parameter in (7) is the character attenuation along the remaining ordinary faces. The exponentially many support terms of (2) were summed before this bound.

**PROVED (two-rim test).** A region meeting the remaining lattice on two loops can correlate their holonomies even when both marginals are Haar. The four side faces of a unit cube, with both end rims free, give the positive annulus kernel
$$
       K_{\rm ann}(g,h)=\int f^{*4}(g u h^{-1}u^{-1})\,du .
$$
To obtain it, cut the four side faces along one vertical link, glue their other three common edges by disk convolution, then integrate the cut link $u$. Both rim holonomies separately have Haar marginal by translation invariance. Yet for every $d\ge2$,
$\int K_{\rm ann}(g,h)\chi_d(g)\chi_d(h)\,dg\,dh=a_d^4\to1$.
Convolve in $g$ and then use conjugation invariance and $\int\chi_d^2=1$. Thus replacing a two-rim patch by the product of its marginals would give zero for a correlation that tends to one, on the actual local Wilson weight. This is a K2 failure of that replacement. It gives no lower bound on a four-dimensional physical excitation.

## Allowing an interacting exterior

**PROVED.** The conclusion of (5) survives exterior interactions joining arbitrarily many rims, and allows a quantified number of exterior plaquettes to touch the gluing links. Fix the same set $B$, write $b=|B|=F-s$, and choose any spanning tree of its face adjacency graph. The link for each tree edge belongs to exactly the two neighbouring faces of $B$. Let $H$ be **any** set of plaquettes outside $B$. Erase a tree edge when a plaquette of $H$ uses its link. Let $m$ be the number of resulting tree components (one plus the number erased). For absolute constants $c_5,c_6,C>0$, at $\beta\ge1$ one has
$$
 m\log(2m)\le c_5 b/\beta
 \quad\Longrightarrow\quad
 \left|\sum_{B\subseteq S\subseteq B\cup H}d(S)\right|
          \le C e^{-c_6 b/\beta}.                                   \tag{8}
$$
The same estimate holds for $g_v$. In particular $H$ may contain all of $G$, every exterior plaquette avoiding the tree links, and extra contacts breaking up to a sufficiently small constant times $D^4/(\log D)^2$ joins on the SA ray. The other faces of $H$ can be at the full Wilson coupling. No independence of their boundary holonomies is used.

**Proof.** Write $b_i$ for the face counts of the tree components. Condition on all links except their surviving joining links. Each remaining joining link occurs only in its two incident faces. Integrating along a leaf glues its weight to its neighbour by central convolution; if needed, reverse a face using inversion invariance. Repeating leaves one factor $f^{*b_i}(U_i)$, where $U_i$ is a word in the conditioned links. Replacing any face by the constant 1 makes the whole component factor 1, since convolution with 1 takes the Haar mean. In each cover a tree has sixteen disjoint lifts, by unique path lifting. Thus the factor when all faces of one component are active is either one such kernel downstairs or the product of sixteen kernels upstairs. A twist multiplies arguments by central signs and has the same estimates. This is the dual-tree convolution already used for a single gauge plane in the lane. [Single-plane bound, lines 183–186](gap-phi-engine-astra62.md)

A sum over the interval in (8) is the mixed finite difference over $B$ of the log partition function with $H$ active, as in (6). In a component the weights of all proper subsets combine to $-1$ in this difference. The full subset has weight $+1$. It suffices to take a mixed difference over **$m$ binary variables**. Put $a=3/(8\beta)$. For $ab_i\ge1$, the character bound gives
$$
  \|f^{*b_i}-1\|_\infty\le\sum_{n\ge1}(n+1)^2e^{-ab_i n}
                      \le C_0 e^{-ab_i}.
$$
For $ab_i$ above an absolute constant the same estimate holds for the product of sixteen factors, after increasing $C_0$, by the binomial expansion. All component factors are positive at their physical endpoints, however short the component is.

Call a component long if $ab_i\ge2\log(K_0(m+1))$, with a fixed sufficiently large absolute $K_0$. Fix the on/off values of the short components and normalize the resulting positive exterior law. Write the factor of each long component as $1+e_i$, with $\|e_i\|_\infty\le\eta_i=C_0e^{-ab_i}$. On the complex polydisk $|z_i|\le R_i=(8m\eta_i)^{-1}\ge2$,
$$
 \left|\mathbb E\prod_{i\ {\rm long}}(1+z_i e_i)-1\right|
        \le e^{1/8}-1<1/2 .
$$
The branch of its logarithm at zero is bounded by 1 there. Cauchy's coefficient estimate, summing powers at least one in each long variable, bounds their mixed difference by $\prod_i(R_i-1)^{-1}$. This is at most $(16mC_0)^m\exp[-a\sum_{\rm long} b_i]$ with $C_0\ge1$. Summing the short on/off choices costs at most $2^m$. Their total area satisfies $a\sum_{\rm short}b_i\le2m\log(K_0(m+1))$. Choosing $c_5$ small enough in (8) ensures at least one long component and absorbs all costs $O(m\log(2m))$ into $ab/2$. This proves (8) for each log difference, including the fixed multiplicity in the fold. The expansion here is in the deviations $e_i$ of long conditional kernels; it puts no smallness condition on the exterior law.

**PROVED (testing a restoration at full coupling).** With all exterior plaquettes present, each tree link has four further incident plaquettes and $m=b$. One could try to produce few broken joins by sampling the maximal nonnegative constant part of each exterior Wilson factor. In the exact split $w=e^{-2\beta}+(w-e^{-2\beta})$, sample its two pieces conditionally on the Wilson links. The constant has conditional probability $e^{-\beta(1+x_p)}$. On the full $D^4$ Wilson cube the resulting $m/b$ converges in probability to 1 on the SA ray.

Indeed, restrict every link to the angle cap of radius $\beta^{-1/2}$, for $\beta\ge1$. The bi-invariant triangle inequality bounds every plaquette angle by $4/\sqrt{\beta}$. The cap bound above gives $\log Z\ge-C D^4\log(2+\beta)$, since there are $4D^4$ links and $6D^4$ plaquettes. The Wilson probability that at least $\varepsilon D^4$ plaquettes have $x_p<0$ is at most $\exp[-\varepsilon\beta D^4+CD^4\log(2+\beta)]$. Sample the constant/active labels on every plaquette, ignoring the labels on $B$ when testing (8). Among the nonnegative-trace plaquettes the conditional expected number of constant labels is at most $6D^4e^{-\beta}$. Markov's inequality and the preceding negative-trace estimate show that the total number $N_0$ of constant labels divided by $D^4$ tends to zero in probability. Each surviving join needs a constant label on at least one of its four exterior incident faces. A face has only four links, so at most $4N_0$ joins can survive, simultaneously for every choice of the tree. Since $b\asymp D^4$, even choosing the tree after seeing these labels gives $m/b\to1$ in probability. A smaller nonnegative constant split only decreases survival under the same uniform random labels. This is a K3 obstruction to this particular restoration of (8).

## A seam for the electric twist

**Incidence test specified before calculation.** Give the three spatial directions distinct time slices, $0,1,2$. For direction $i$, start at spatial coordinate $x_i=0$ and take a line of two time-$i$ plaquettes at every transverse position. Delete precisely the other temporal plaquettes using the shared temporal links of these lines. On the $3^4$ torus this must retain every one of the 27 possible twist faces, delete 54 plaquettes, and leave exactly two retained faces at each of the 27 shared links. Failure of any count invalidates the proposed simultaneous comparison of all electric twists.

**CHECKED by the Lean 4.36.0 kernel.** Enumeration of temporal plaquettes by base vertex and spatial axis gave all three counts. The local check lists the six incident temporal plaquettes at each joining link. The axiom output was

~~~text
'CruxV.seam_geometry' does not depend on any axioms
~~~

The final standalone source is [CruxV.lean](</Volumes/SANDISK SSD/lean-replay/r2417/CruxV.lean>), SHA-256 9d5ba51b0df99f4d35fb692ac9d3d6a615644f23e4344d4669d7552a3e2ecc76. Lean 4.36.0 at 611c117bfaf7 checked all five statements with its kernel and Init, using one worker, a 4000 MB limit and 70 percent free system memory at launch. The first seam-test draft failed to elaborate list notation under Init. The explicit list enumeration replayed with exit code zero. [Final kernel output](</Volumes/SANDISK SSD/lean-replay/r2417/final.log>)

**PROVED (all twists on a specified deletion of the lattice).** Fix $p>0$. In each of the four boxes $B_j\times D$, with spatial sides $n_i\in\{D,2D\}$, there is one set $J_j$ of $O_p(D^2(\log D)^2)$ plaquettes independent of $v$. Every twist face is retained. Write $\mathcal M_j=\mathcal P_j\setminus J_j$ for the retained plaquettes and $\widetilde z_{j,v}=Z^v_{\mathcal M_j}/Z^0_{\mathcal M_j}$ for the ratio of the two complete integrals at the same $\beta$. At every sufficiently late cutoff,
$$
          \max_{j,v}|\log\widetilde z_{j,v}|\le C_pD^{-p}.           \tag{9}
$$
These integrals include all links, and all retained faces have the original Wilson weight. The deleted set breaks the time homogeneity of this auxiliary lattice.

**Proof.** Set $\ell=\lceil(8\beta/3)(p+3)\log D\rceil$, which satisfies $2\le\ell<D$ eventually. Place the stack of temporal twist faces for each spatial direction $i$ at $t=t_i,\ x_i=0$, where the $t_i$ are the three distinct slices of the test. One can move a conventional stack to this slice by changing the sign of every spatial $i$-link at $x_i=0$ on the intermediate time slices. Spatial plaquettes see an even number of these signs. Only temporal $0i$ plaquettes at the two ends change weight. This change of variables preserves probability Haar.

At each of the $A_i=\prod_{h\ne i}n_h$ transverse positions, take the line of $\ell$ successive $0i$ faces based at $x_i=0,\ldots,\ell-1$ at $t_i$. Its joins are the temporal links based at $x_i=1,\ldots,\ell-1$. At each join put the four incident temporal plaquettes in the other two spatial directions into $J_j$. This deletes at most $4(\ell-1)\sum_i A_i\le48\ell D^2$ faces. At its own slice each twist face has the retained orientation. Other twist stacks and their lines use different time slices. Every joining link now occurs only in its two consecutive line faces.

The twist is still topologically detectable in this masked lattice. For $v_i=1$, hold the transverse coordinates $x_h$, $h\ne i$, outside $\{1,\ldots,\ell-1\}$. The whole coordinate $0i$-torus at that position is retained. At $t_i$ its orientation is preserved, and at $t_h$ it misses the deleted band. It intersects the $i$-twist stack exactly once and the other stacks in no plaquettes. The product of signs on a closed surface is invariant under every link sign change. Thus each of these $\prod_{h\ne i}(n_h-\ell+1)$ tori witnesses a twist that cannot be moved entirely onto the deleted faces. Their fraction among parallel coordinate tori tends to one.

Condition on all other links. Exact integration of a line gives $f^{*\ell}(g)$ or $f^{*\ell}(-g)$ according to its twist parity. Here $g$ is the ordered rim word with the conditioned links fixed. Different lines can have common conditioned links. Their interior integrations are disjoint. From the representation bound above,
$\eta=\|f^{*\ell}-1\|_\infty\le C e^{-3\ell/(8\beta)}\le C D^{-p-3}$.
The conditional ratio of the products is between $((1-\eta)/(1+\eta))^{\sum A_i}$ and its reciprocal. The same bounds survive integration against any positive common exterior. Since $\sum A_i\le12D^2$, this proves (9). Normalizing $w$ to $f$ cancels from the twist ratio. This proof estimates the whole electric twist on the masked lattice using exact conditional convolution.

**PROVED (charged weight on the auxiliary lattice).** One can choose $J_j$ invariant under time reflection. For $D\ge6$ delete also the mirror of each deleted plaquette at $D-1-t_i$, keeping the twist insertions at $t_i$. This doubles the deletion bound and leaves the proof of (9) and the surviving $0i$-tori intact. For this choice there is a positive one-period transfer $U_{\mathcal M_j}$, and the total weight of its seven non-neutral sectors satisfies
$$
  0\le\frac{\operatorname{Tr}[(1-P_0)U_{\mathcal M_j}]}
               {\operatorname{Tr}U_{\mathcal M_j}}
     =1-\tfrac18\sum_v\widetilde z_{j,v}\le C_pD^{-p}.
$$
Indeed, with $V$ the positive spatial weight and $P$ the slice gauge projection, the transfer across slice $t$ is $S_t=V^{1/2}P C_t P V^{1/2}$. Here $C_t$ is a tensor product of central Wilson convolutions and Haar projections on the links whose temporal plaquettes were deleted. Its Fourier multipliers are nonnegative. Each $S_t$ is positive and trace class, commutes with the three cut sign changes, and satisfies $S_t=S_{D-1-t}$. The ordered product is positive because the reversed factors give the adjoint of the first half, with a positive middle factor if $D$ is odd. Its cyclic trace integrates exactly the retained faces. Inserting a cut action gives the twisted trace, and its group average is the neutral projection $P_0$. Positivity and (9) give the inequality with all sector multiplicities. This is a bound for the full charged fraction of the specified auxiliary lattice. Its neutral excitations and the full physical transfer still require separate control.

**PROVED (restoration and a sufficient physical estimate).** Write $W_{J_j}=\prod_{q\in J_j}w(U_q)$, and let $\mathbb E^v_{\mathcal M_j}$ be the normalized retained-plaquette measure with twist $v$. There are no twist signs on $J_j$. Define
$$
 A_{j,v}=\frac{\mathbb E^v_{\mathcal M_j} W_{J_j}}
               {\mathbb E^0_{\mathcal M_j} W_{J_j}},\qquad
 \bar A_j=\tfrac18\sum_v A_{j,v},\qquad
 \bar z_j=\tfrac18\sum_v z_{j,v}.
$$
Restoring the Wilson plaquettes in each integral gives exactly $z_{j,v}=\widetilde z_{j,v}A_{j,v}$. Positivity and (9) imply
$$
                 |\log\bar z_j-\log\bar A_j|\le C_pD^{-p}.          \tag{10}
$$
Thus the entire electric contribution on the physical box is determined to this additive accuracy by the relative expectations of a function on the deleted plaquettes. A conventional twist already changes only $O(D^2)$ weights. What (9) controls is the full integral on a masked lattice where almost every parallel coordinate torus still detects the twist. The elementary bound $e^{-2\beta|J_j|}\le W_{J_j}\le1$ costs $2\beta|J_j|$ in the log ratio. It gives no fixed entrance budget.

Let $\theta_j^{\rm neu}$ be the neutral excited trace of the **full** transfer at time $D$ and $w_j=2^{3-j}$. A sufficient estimate at one fixed $r$, on infinitely many cutoffs, is
$$
       \sum_{j=0}^3 w_j\{\log(1+\theta_j^{\rm neu})-\log\bar A_j\}
                 \ \le\ 1/250.                                    \tag{11}
$$
For its consumer, changing the signs of the spatial links through the $i$-cut on a single transfer slice defines a commuting action of $(\mathbb Z/2)^3$. Every spatial plaquette meets the cut an even number of times. Inserting that action in the cyclic trace twists precisely the temporal plaquettes through the cut. Averaging the eight actions is the projection onto the neutral sector. Strict positivity of the finite-volume Wilson integral kernel on the gauge quotient gives a simple top eigenvalue with a strictly positive eigenfunction. The symmetries preserve that eigenfunction by simplicity and positivity, so it is neutral. Dividing the projected trace by the full trace therefore gives
$\bar z_j=(1+\theta_j^{\rm neu})/(1+\theta_j(D))$, with all eigenvalues counted with their multiplicities. For $k$ large enough that $15 C_p D^{-p}\le1/1000$, (10) and (11) give $\sum_j w_j\log(1+\theta_j(D))\le1/200$.

Finally double each of the four periods in turn. For its spatial shape the contribution in that telescope, before multiplying by $w_j$, is $2\log\operatorname{Tr}T_j^D-\log\operatorname{Tr}T_j^{2D}$. The ground factors cancel and $\operatorname{Tr}(T_j/\lambda_0)^{2D}\ge1$, giving the upper bound $2\log(1+\theta_j(D))$. Thus (11) implies $\Phi_2\le1/100$ and hence the SA scalar consumer below. The counting-trace and twist identities in this argument are the ones supplied in the brief. Equation (10) locates the missing electric estimate in the restoration of $J_j$. An upper bound on that seam cost at physical size is still a bound on the twist free energy itself to the error in (9). The neutral trace in (11) also remains open.

## Which features of Wilson theory enter

**PROVED (group dependence).** The projective-plane test in (1) uses the SU(2) square-map density at the identity. The growth in (2) uses a nontrivial real representation of dimension three and the negative square indicator of the doublet. Formula (3) uses equality of the square indicator and the action of the central element $-I$ in every irreducible. In compact $U(1)$, a charge $n\ne0$ gives $\int z^{2n}\,dz=0$ on even one crosscap. Consequently $H_j=\widehat H_j=1$ on each of the decorated supports with $j>0$ in that theory. Only the undecorated torus remains. For the circle Wilson weight its charge-$n$ multiplier is $I_{|n|}/I_0$. The same mean inequality above holds from $n=0$ with $a=n+1/2$, giving $I_{n+1}/I_n\le e^{-1/(4\beta)}$ for $n\ge0,\ \beta\ge1$. The undecorated correction thus tends to zero when $\beta\asymp\log D$. This identifies a difference from the weak compact photon theory in the actual signed calculation. The one-rim positivity and tree integration in (5) and (8) can also hold for an Abelian group with mixing of its face kernel.

For the circle face density the multiplier bound just proved gives $\|f^{*\ell}-1\|_\infty\le2e^{-\ell/(4\beta)}/(1-e^{-\ell/(4\beta)})$. Thus the deletion estimate (9) holds for the circle's eight central **sign** twists with $\ell=\lceil4\beta(p+3)\log D\rceil$. These twists measure electric charge parity in each direction. Screening on the deleted lattice alone is compatible with the compact photon's massless phase.

**PROVED (scope of the comparisons).** The same SU(2) indicator occurs on a surface in a four-coordinate sublattice in five dimensions. Thus the surface calculation by itself gives no distinction between confinement in four dimensions and the proposed deconfined five-dimensional comparison. The bare four-dimensional incidence is used in the packing, the sixteen-fold cover and the count of four extra faces per join. Reflection positivity and closeness of a plaquette weight to Wilson, as in the coexistence examples, supply neither the Wilson coefficients $I_d/I_1$ in (2)–(5) nor the link-conditional constant probability in the restoration test. No conclusion about phase selection in those examples follows. A massive free field and massless Maxwell theory have no SU(2) site multiplicative factors $t_d$ of (4). The partial bounds impose no necessary condition on their mass spectra. [Coexistence weights and Wilson test, lines 696–710](gap-select-astra62.md) · [Coexistence block comparison, lines 375–385](gap-wpar-astra62.md)

**PROVED (normalization and spectators).** If a decoupled factor is left present at every plaquette mask, it adds the same constant, at fixed $D,\beta$, to every $D(A)$. All nonempty $d(S)$, including those in (2), (5) and (8), are invariant. The factor does affect $d(\varnothing)$ and hence the total fold. For example a factor $c>0$ per connected torus shifts $\Phi_2$ by $15\log c$. A decoupled slow neutral degree of freedom can likewise change the physical transfer trace. The present Wilson calculation fixes Haar probability and the bare weight throughout.

**CITED (other groups).** Row 2080 gives the finite counting-trace propagation for compact simple groups in a fixed faithful finite-dimensional unitary Wilson representation. It takes a seed at that group's own coupling. The SU(2) representation identities above provide no estimate across a bulk transition of $\mathrm{SU}(N)$, $N\ge5$. The twist step in (3) also needs a nonidentity central element, absent for $G_2,F_4,E_8$. No other group's physical-size seed or October continuum consumer is obtained here. [Group scope of propagation, line 48](gap-phi-engine-astra62.md)

## What remains at physical size

**PROVED (exact remainder).** Let $P_D$ denote the signed class in (5), let $\mathcal P$ be the complete base plaquette set, and put
$$
 R_D=\sum_{\substack{S\subseteq\mathcal P\\S\notin[B,B\cup G]}}d(S).
$$
The equality $\Phi_2(D;\beta)=P_D+R_D$ is exact. The first unproved inequality is that for **some** fixed integer $r\ge1$, at infinitely many $k$ on the same admissible SA parameter choice,
$$
       R_{rL^k}\ \le\ 1/100-P_{rL^k}.                              \tag{12}
$$
This is the seed itself after subtraction of the explicitly bounded term. Equation (8) bounds further individual intervals without bounding the aggregate in (12). The absolute upper-bound strategy fails by (1), and even the signed sum in (2) needs cancellations from other occupied supports. Equation (5) proves one such cancellation. Neither growth estimate is a counterexample to $E(r)$.

**CITED (spectral meaning and consumer).** The physical Wilson fold includes every momentum, all eight spatial electric sectors, and all counting multiplicities of the four rectangular transfers. The estimates for plaquette supports and for the deleted lattice give no upper bound on a full excited trace $\theta_j(D)$ of the physical box. The collective low-energy weight is open. These finite-volume results select no continuum phase or field. Either (12) or its sufficient condition (11) would yield, by the SA kernel consumer, selected volume-first witnesses for the centered smeared plaquette-energy scalar, a unique vacuum and gap $\frac{2}{2^{15}r}\log(2^{18}/5041)$ in that hierarchy. A comparison with the October trajectory and its registered fields would require additional input. [Counting trace with multiplicities, lines 44–48](gap-phi-engine-astra62.md) · [SA witnesses and rate, lines 236–245](../lean/gapchain/GapChain/Stage0.lean) · [Conditional scalar gap, lines 130–139](../ym4d-cmteu-kernel-seed/GapChain/SeedConsumer.lean)

<details>
<summary>Standalone Lean source for the five finite tests</summary>

```lean
import Init
set_option autoImplicit false
set_option maxHeartbeats 0
set_option maxRecDepth 100000

namespace CruxV

-- At each longitudinal coordinate the faces are extrusions of these edges.
def vertex (n y z w : Nat) : Nat := y % n + n * (z % n + n * (w % n))

def sectionEdges (n : Nat) : List (Nat × Nat) :=
  (List.range n).flatMap fun w =>
    if w % 3 != 0 then [] else
    (List.range n).flatMap fun z =>
      (List.range n).flatMap fun y =>
        let v := vertex n y z w
        (if y % 3 == 0 && (z % 3 == 0 || z % 3 == 1)
         then [(v, vertex n (y+1) z w)] else []) ++
        (if z % 3 == 0 && (y % 3 == 0 || y % 3 == 1)
         then [(v, vertex n y (z+1) w)] else [])

structure Part where
  size : Nat
  vertices : List Nat

def join (parts : List Part) (e : Nat × Nat) : List Part :=
  let touches := fun (p : Part) => p.vertices.contains e.1 || p.vertices.contains e.2
  let adj := parts.filter touches
  { size := 1 + (adj.map (·.size)).sum,
    vertices := e.1 :: e.2 :: adj.flatMap (·.vertices) } ::
    parts.filter (fun p => !(touches p))

def inspect (n k area : Nat) : Bool :=
  let parts := (sectionEdges n).foldl join []
  parts.length == k && parts.all (fun p =>
    n * p.size == area && p.vertices.all (fun v => p.vertices.count v == 2))

theorem small_geometry : inspect 3 1 12 = true := by decide
#print axioms small_geometry

theorem covered_geometry : inspect 6 8 24 = true := by decide
#print axioms covered_geometry

-- Keep independent numerators for all states and for nonempty states.
def q : Nat := 2^192
def big : Nat := (2^24+1)^8
def occupied (d : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => (d+1) * occupied d k + d^k

theorem toy_center :
    (2^12)^16 = q ∧ (2^24)^8 = q ∧
    occupied (2^24) 8 * q = (big - q) * q ∧
    occupied (2^12) 16 * q > (big - q) * q := by decide
#print axioms toy_center

-- The subsets are generated as binary words, independently of a binomial formula.
def weights (vacuum crosscap : Int) : Nat → List Int
  | 0 => [1]
  | n+1 =>
    let rest := weights vacuum crosscap n
    rest.map (fun w => vacuum * w) ++ rest.map (fun w => crosscap * w)

theorem four_sites :
    (weights 2 (-1) 4).sum = 1 ∧ (weights 3 1 4).sum = 256 ∧
    (weights 4 1 4).sum = 625 ∧ (256 : Nat)*4^4 > 625*3^4 := by decide
#print axioms four_sites

structure Site where
  t : Nat
  x : Nat
  y : Nat
  z : Nat

structure TemporalFace where
  base : Site
  dir : Nat

def coord (p : Site) (i : Nat) : Nat :=
  match i with
  | 0 => p.x
  | 1 => p.y
  | _ => p.z

def shift (p : Site) (i k : Nat) : Site :=
  match i with
  | 0 => { p with x := (p.x + k) % 3 }
  | 1 => { p with y := (p.y + k) % 3 }
  | _ => { p with z := (p.z + k) % 3 }

def sites : List Site :=
  (List.range 3).flatMap fun t =>
    (List.range 3).flatMap fun x =>
      (List.range 3).flatMap fun y =>
        (List.range 3).map fun z => ⟨t, x, y, z⟩

def temporalFaces : List TemporalFace :=
  sites.flatMap fun p => (List.range 3).map fun i => ⟨p, i⟩

def isJoin (p : Site) : Bool := coord p p.t == 1
def twistFace (f : TemporalFace) : Bool := f.dir == f.base.t && coord f.base f.dir == 0

def deleted (f : TemporalFace) : Bool :=
  f.dir != f.base.t && (isJoin f.base || isJoin (shift f.base f.dir 1))

def retainedAt (p : Site) : List TemporalFace :=
  let adjacent := (List.range 3).flatMap fun i =>
    [TemporalFace.mk p i, TemporalFace.mk (shift p i 2) i]
  adjacent.filter fun f => !(deleted f)

def seamTest : Bool :=
  let joins := sites.filter isJoin
  let twists := temporalFaces.filter twistFace
  joins.length == 27 && twists.length == 27 &&
    twists.all (fun f => !(deleted f)) &&
    (temporalFaces.filter deleted).length == 54 &&
    joins.all (fun p => (retainedAt p).length == 2 &&
      (retainedAt p).all (fun f => f.dir == p.t))

theorem seam_geometry : seamTest = true := by decide
#print axioms seam_geometry

end CruxV
```

</details>

RESULT: PROVED by hand on every fixed aligned SA side the cancellation (5), its interacting exterior extension (8), and the reduction of the full electric twist to a restoration cost on $O(D^2(\log D)^2)$ plaquettes in (9)–(10). Lean checked five finite tests. Taking absolute values in (1) and thinning the Wilson weights to apply (8) both fail. The first unproved step is (12), the physical seed after subtracting (5). In the sufficient form (11) the cost of restoring the twist and the neutral excited trace remain open. The SU(2) mass gap is unresolved.
