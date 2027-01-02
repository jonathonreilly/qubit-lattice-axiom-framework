# Row 2349 · Sparse Haar integration on a torus with hot holes

The question is whether a comparison of two marked links survives integration over any subset of the other marks in the actual blocked Wilson density. The lane revision is `4e1300b42566f2bd5a51dd3f23ca59e401ca3d06`. The construction revision is [Sussman–Alpöge, 3932084](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/tree/3932084a9b82fc79466b4a2faad9ec032b637445).

On the coarse side $n$, $F_n$ is the terminal blocked Wilson density, $w_n=F_n/F_n(1)$, $A_n$ consists of direction-four bonds with sources in $(b\mathbb Z)^4\bmod n$, and $W_n(T)=\int w_n(U_T,1)\,d\mathrm{Haar}^T$. Write $S+i=S\cup\{i\}$ and $D_{ef}(S)=\log[W_n(S+e+f)W_n(S)/(W_n(S+e)W_n(S+f))]$.

**PROVED on paper.** The cut minimum satisfies the uniform four-value estimate (B), even if either change opens or closes a hole. After summing the marked values, their local hulls and their labels, (H) bounds the restricted $D^R_{ef}(S)$ exponentially for every earlier Haar subset. For the complete density, (J), (L) and (M) price erasure of one specified excursion with the same exterior. The first outstanding bound is the rooted sum over those normalized activities in (P), or directly the signed remainder (S). The quantitative floor test after (O) identifies two release clauses that would pay for the sum on the fixed table.

## Data and status of inputs

**CITED.** Line references marked HE refer to `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/EffectiveDensityOfAStep.lean` in the pinned release. Use the simultaneous table of row 2338, its fixed admissible $g_0$, and $\beta_k=\mathrm{betaAt}(L,M,k,g_0)=(\mathrm{renormalizedBareCoupling}(L,M,k,g_0)^2)^{-1}$ on both tori. The fine sides are $nL^k,2nL^k$, with mesh $L^{-k}$. Write $p=T.\mathrm{stepParameters}(y)$, $a=p.\mathrm{coupling}$, $\sigma=p.\mathrm{threshold}$ and $x=x_k$. On one common tail $K=\{k\ge\max(1,K_0)\}$, $y\le x\le W'=W'(g_0)$, $a x_{k-1}\le H:=a(W'+2p.B)$. Write $r=\lceil x^{1/100}\rceil$, $r_*=\lceil(W')^{1/100}\rceil$, $\delta=T.\delta_1$ and $\nu=p.rt/2^{12}$. In particular $r\ge2^{16}$. The order of choices below is table, $g_0$, radius $R$, aligned spacing $b$, then arbitrary $b\mid n$ and $k\in K$. The physical side $n$ and any aligned dyadic exponent remain free. [Lane `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmter-check-flat-flow.md:45–49,76–97`, `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean:150–151`; release `YM4 Lean/YangMills/ContinuumLimit/RunAboveTheFloor.lean:16–36,98–112`, `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/ParametersOfARenormalizationStep.lean:71–88,90–126`, HE 10–14,227–238, `YM4 Lean/YangMills/Construction/FreeEnergiesOfTheFlow/ExpansionAlongTheFlow.lean:6–9`, `YM4 Lean/YangMills/Construction/TheStatementsProvedTogether/FromSimilarityCarriesTheInfiniteLatticeProof.lean:107–109`.]

**CHECKED by Claude Opus 5.5 in row 2347, on paper.** The baseline identity (1), cold comparison, low-order estimates and the implication from background-uniform (14) to the signed sum (13) have that check. Equation (12) and the matching of hull states have no such verdict. The following arguments use the release statements directly. [Lane `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteu-sparse-haar.md:19–37,97–154,156–205`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteu-check-sparse-haar.md:7–24,105–123`.]

## The cut minimum

**PROVED · Hot boxes, including the periodic face.** Distances are the torus sup distance of bond sources. In each of the three transverse directions the positively oriented plaquette based at the source of a marked direction-four bond, and the one based one step back, read that bond. Their holonomies are $u$ or $u^{-1}$, both with defect $\|u-1\|$. No plaquette reads two marks. All other defects vanish. The filter for hot plaquettes is $\sigma\le\mathrm{defect}$ and the cold predicate is strict. Thus equality selects a hot mark. Put $d_0=g.\mathrm{upper}(0)$ for the lump grid of $p$. Symmetry gives $g.\mathrm{lower}(0)=-d_0$, and $2^{14}\le 2d_0+1<2^{15}$. All corner offsets belong to $\{-1,0,1\}^4$ inside this interval. Interval constancy gives the same central interval at each offset. The center of every marked block is its source $s$, since $L\mid b$. Changing a coordinate representative $c$ to $c+n$ preserves `offsetFromCentre` and translates the two integer interval ends by $n$, since $L\mid n$. In particular the corner represented by $n-1$ at a face has offset $-1$ and selects the interval centered at $n\equiv0$. The whole torus of sites used by `torusHotLumps` has side $(n/L)L=n$. There is exactly one lump $B_{d_0}(s)$ per hot source. The cut deletes exactly the union of $B_Q(s)$ over hot sources, $Q=d_0+2^{12}$. [Release `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/FieldsOnATorus.lean:39–49,83–92`, `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/LumpsOnATorus.lean:29–48`, `YM4 Lean/YangMills/Construction/HoleBesideASecondHole/CutsLumpsBasesAndContours.lean:27–55`, HE 78–79,153–158.]

**PROVED · Orthant test.** Take $m_0=1024$, an integer $R\ge Q+2r_*+4$ and $b>16R$. Lift $B_{2m_0}(z)$ to an integer box. Distinct deleted boxes, including periodic copies of the same box, are separated by at least $b-2Q>4m_0$, so this patch meets at most one. Its projection in each coordinate cannot extend beyond both ends of that deleted interval, since $2Q>4m_0$. If the patch extends below the lower end choose the minus sign in that coordinate, if it extends above the upper end choose plus, and otherwise choose either. Take arbitrary signs if there is no box. For every retained $q\in B_{m_0}(z)$ and every allowed signed displacement $h$ of norm at most $m_0$, the point $q+h$ stays in the patch. If the patch meets a box, choose a coordinate in which $q$ is exterior. The sign already selected in that coordinate keeps $q+h$ exterior. This is a single sign vector for all $q,h$ at the given $z$, as required by `IsOrthantRegular`. For a one-site corridor, take a retained $q$ whose two first-coordinate neighbors lie in the opposing deleted boxes. At $z=q$ either choice of first sign allows the step into its deleted neighbor. This control explains the separation hypothesis. [Release `YM4 Lean/YangMills/Construction/ColdChainAtEveryLevel/ChartsChainsAndShares.lean:9–17`.]

**PROVED · Fixed-region equality and the switch.** Let $D=D(U)$ be the retained cells and $U^0$ set every hot mark to one and preserve the cold marks. The two fields agree on every bond internal to $D$. At depth zero every retained plaquette reads only such bonds. At depth $k\ge1$ take the frame of depth $k-1$ and extent $n$. At its top level the centered cube has side one, so `sitesOfCells` is exactly the retained top sites and `innerBonds` consists of their internal bonds. In the last infimum of `minimalAction` the earlier action is independent of the top field, and each top `blockFit` reads the top field only at its own internal bond. The allowed previous fields are the same. Thus every objective in this infimum is identical, giving $A_{D(U)}(U)=A_{D(U)}(U^0)$ at every depth. The region on the right is held fixed. It need not be $D(U^0)$. In the depth-zero switch with a distant nonidentity cold link $v$, the cost with $u$ hot (including equality) is $6(1-\operatorname{Re}\operatorname{tr}v/2)$. With $u_-$ just below threshold it is this number plus $6(1-\operatorname{Re}\operatorname{tr}u_-/2)$. The distant star is entirely retained. The four-value difference obtained by also switching $v$ to one vanishes. In general at depth zero the cut is exactly the sum of the six plaquette costs of each cold mark. [Release `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/FieldsOnATorus.lean:83–101`, `YM4 Lean/YangMills/Construction/ColdChainAtEveryLevel/LevelsAndFields.lean:61–82,89–103`.]

**CITED and applied · Regional shares.** For $k\ge1$, $A_D(U^0)=\sum_z s_z(D,U^0)$ with $s_z=\mathrm{levelShare}(a,L,k,D,z,U^0)$. The release's share-sum statement quantifies over **every** $D$ on sides $n\ge2$. In a common minimizing history, every plaquette contributes four quarter shares and every bond contributes two half shares. Several shares can go to the same cell. The chosen minimizer is common to all sites and attains the recursively minimized action. Thus no minimization of independent site costs enters the sum. [Release `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/SharesAndCostsOfAStep.lean:13–21`, `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/SharesAddToTheAction.lean:7–9`, `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/SharesAddToTheActionProof.lean:39–97`, `YM4 Lean/YangMills/Construction/TheStatementsProvedTogether/FromGaugeFixingOfTheStepProof.lean:158–159`.]

**PROVED · Four top fields on one torus.** On each region the shadow field $U^0$ is cold at $s=\sigma$, for every nontrivial star has defect strictly below $\sigma$. The frame is admissible ($n\ge64$), $0<\sigma\le\sigma_A$ and `T.Admissible.chain` applies with $m_0$ above. If the regions agree on every site of $B_m(z)$ and the shadow fields agree on bonds with **both** endpoints in $B_m(z)$, $2m+2<n$, its order-zero clause gives

$$
 |s_z(D,U^0)-s_z(D',V^0)|\le N(0)\sigma^2 e^{-\delta m}. \tag{A}
$$

At order zero the iterated derivative evaluates the share itself. Now allow two arbitrary values at each of $e,f$, with all other marks fixed at any values. Put $d=d(e,f)$, $t_z=\max(d(z,e),d(z,f))$, $m_z=\lfloor t_z/2\rfloor$. Then $t_z\ge d/2\ge b/2$, $t_z\le n/2$, $m_z+Q<t_z$ and $2m_z+2<n$. Changing the farther mark changes region membership only inside its $Q$-box and the shadow field only at that bond. Compare it twice, at the two values of the nearer mark. The total site error for $xA$ is at most $2W'N(0)\sigma^2 e^{-\delta m_z}$. For $\lambda>0$ put $J_\lambda=2e^\lambda\sum_{v\in\mathbb Z^4}e^{-\lambda\|v\|_\infty/4}$. Using $t_z\ge d/2$, $t_z\ge d(z,e)$ and shortest coordinate representatives on the torus gives $\sum_z 2e^{-\lambda m_z}\le J_\lambda e^{-\lambda d/8}$. In particular,

$$
 |\Delta_e\Delta_f[xA_{D(U)}(U)]|
 \le W'N(0)\sigma^2 J_\delta e^{-\delta d(e,f)/8}. \tag{B}
$$

This holds with any number of other hot or cold marks and across a threshold switch at either root. At depth zero additivity gives zero directly. The two-region hypothesis, signs, strict cold inequality and $\sigma^2$ in (A) are explicit in the source. [Release `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/ParametersOfARenormalizationStep.lean:90–115`, `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/ConstantsOfTheColdChain.lean:9–22`, `YM4 Lean/YangMills/Construction/ColdChainAtEveryLevel/PropertiesOfTheColdChainForm.lean:8–21,45–68`. Compare the release's cut-share application in `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/FourCornersProof.lean:335–358,379–402`.]

In particular let $D_+$ be the retained torus after deleting the hole of a single $u_+$ at or above the threshold at $e$, let $u_-$ be just below it, and keep the distant cold value $v$ at $f$. Writing the two arguments of the cut action in the order $e,f$, (B) gives at positive depth

$$
 \left|x\big[A_{D_+}(1,v)-A_{\rm full}(u_-,v)
                -A_{D_+}(1,1)+A_{\rm full}(u_-,1)\big]\right|
          \le W'N(0)\sigma^2 J_\delta e^{-\delta d(e,f)/8}.
$$

Here $A_{D_+}(1,1)=0$ by the flat chain. This compares the *change caused by* $v$ in the two domains, including the hole at threshold equality.

## The sum over components confined to one marked ball

**PROVED · Product support.** Fix any one set of witnesses for the terminal `HasExpansion`, which is a statement for all volumes. Write $Z_R(S)$ for the integral of $D_q/F_n(1)$ with the release sum and product label measures, keeping only states in which each component meeting a hot lump lies in $B_R(s)$ of that mark. A hot site variable is $\xi_s=(u_s,X_s,\omega_s)$. Its choices are $\|u_s-1\|\ge\sigma$, an $r$-connected subset $X_s$ of $B_R(s)$ containing $B_{d_0+2r}(s)$, and $\omega_s\in\Omega^{X_s}$. A cold variable has $\|u_s-1\|<\sigma$, empty support and the unique empty label. Write $*$ for the pinned cold value $1$. The mandatory thickening of each lump is connected. Every component must meet a hot lump. Balls of different marks have mutual distance at least $b-2R>r$, so the union of an arbitrary collection of the allowed local choices has exactly its specified components, and restriction recovers all the variables. Counting supports and applying finite product measure factorization gives precisely the release sum on this restriction. [HE 56–61,78–94,125–146,153–172.]

**PROVED · Positive and finite one-site normalization.** Let $\Phi_s(\xi_s)$ be the factor read with this mark alone, and put it equal to one for a cold variable. All internal bonds of $X_s$ and all its labels are fixed by $\xi_s$, so `reads_class` gives this same factor in every exterior. The identity map on $X_s$ identifies the product label measures. For a congruent component on another aligned side `one_rule` gives the same local factor, including zeros, since both sides exceed $2R+2$, the block positions agree and the fields and labels on the component agree. The site-density sums require the comparison in (F). Remove $\Phi_s=0$ locally before any logarithm. On the resulting product support write

$$
 V(\xi)=-xA_{D(U)}(U)+\sum_z\phi_z(U,Y,\omega),\qquad
 V_s(\xi_s)=V(*,\ldots,\xi_s,\ldots,*).
$$

Here $V(*)=0$ by `empty` and the flat trial chain. Form the one-site measure

$$
 d\rho_s(\xi_s)=e^{V_s(\xi_s)}\Phi_s(\xi_s)\,
       d\lambda_s(u_s)\,d\# X_s\,d\mu^{X_s}(\omega_s),\qquad M_s=\int d\rho_s.
 \tag{C}
$$

The local support restrictions are understood. Absorbing the entire one-mark weight keeps the factor with the nearby site densities inside the label integral that the release bounds. The Borel conditions on the state weight and product label space give measurability. Positivity and `sum` give $M_s\le\int w_n(u_s,1)d\lambda_s\le e^{2H}$ at positive depth for probability Haar by the actual last bond kernel. A uniform lower bound uses the open cold ball $B_\eta(1)$, $\eta=\min(\sigma/2,1/(1+H))$. At a single such mark the unique hull is empty, so the restricted one-mark mass includes the full Wilson density there. The integrand in (1) is at least $e^{-H\eta}\ge e^{-1}$ since $|\langle m,u-1\rangle|\le\|u-1\|$. Hence

$$
 M_s\ge m_*:=e^{-1}\,\mathrm{Haar}(B_\eta(1))>0
 \tag{D}
$$

for probability Haar, while a pin gives $M_s=1$. Write $p_\eta=\mathrm{Haar}(B_\eta(1))$. This also works with the sharper $\eta$ using $h=a x_{k-1}$ at that cutoff. It supplies mass on the actual table even if a specified hot value or hot shape has zero restricted mass. On positive local support write $V_{\rm int}=V-\sum_s V_s$. The normalized site laws $\pi_s=\rho_s/M_s$ are independent reference measures, and exactly

$$
 Z_R(S)=\left(\prod_{s\in S}M_s\right)
             \int e^{V_{\rm int}(\xi)}\prod_{s\in S}d\pi_s(\xi_s),
 \qquad \xi_{s\notin S}=* . \tag{E}
$$

All finer levels and the base average are already in this state expansion. [HE 133–146,153–189; `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/LumpsOnATorus.lean:60–78`; lane `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteu-check-sparse-haar.md:45–55`.]

**PROVED · Interaction of the remaining site densities.** In the four corners choose independent admissible local variables at $e,f$ and identical variables elsewhere, all with positive local factors. Change the farther variable at each $z$ exactly as for (B). Its entire possible support, field change and labels lie in its $R$-ball (the changed bond has its source there). Since $m_z+R<t_z$, the fields agree on internal bonds, membership agrees throughout the comparison box, and the labels there agree. Centers are the same site, so `SameBlockPosition` holds. Also $m_z\ge r/64$. The two applications of `forget` cost at most $2e^{-\nu m_z}$ at this site, even when the nearer variable switches between a cold state and a hot one. An empty comparison state has $\phi_z=\mathrm{centered}\,f_z$. The `forget_cold` bound applies when its box is empty and its field agrees there. No bound on an individual $\phi_z$ inside a hot component is used. Consequently, with $C_0=W'N(0)\sigma^2J_\delta+J_\nu$ and $2\gamma=\min(\delta,\nu)/8$,

$$
 |\Delta_i\Delta_j V_{\rm int}|=|\Delta_i\Delta_j V|
       \le T_{ij}:=C_0 e^{-2\gamma d(i,j)},\qquad i\ne j. \tag{F}
$$

This also proves cancellation of the two separate one-component factors in a four-corner comparison. The release's own `FourCornerBound` explicitly requires that no component meet both thickened change sets. [HE 104–124,159–189; `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/FourCorners.lean:11–42`.]

**PROVED · Averaging an arbitrary subset on the restriction.** One explicit fixed choice is the least positive multiple of $8L$ satisfying $b>16R$, $b\ge\max(Lp.n_0,n_A(g_0))$ with the fixed scalar threshold of row 2338, and

$$
 B_0\sum_{v\in\mathbb Z^4\setminus\{0\}}e^{-\gamma b\|v\|_\infty}\le\tfrac12,
 \qquad B_0=e^{C_0}-1 .
 \tag{G}
$$

The series decreases to zero, so the spacing is finite. When using the earlier rank comparison, include the fixed spacing conditions of row 2346 in this minimum. All hold for sufficiently large multiples of $8L$. Shortest displacement representatives on each torus embed the mark grid in $b\mathbb Z^4$. Put $T_{ii}=c_{ii}=0$, $c_{ij}=e^{T_{ij}}-1\le B_0 e^{-2\gamma d(i,j)}$ for $i\ne j$. Thus $\sum_j e^{\gamma d(i,j)}c_{ij}\le1/2$. In (E) updating one exterior site $j$ changes the log of the unnormalized density at $i$ by a function of oscillation at most $T_{ij}$. Upon normalization the likelihood ratio is in $[e^{-T_{ij}},e^{T_{ij}}]$, giving the stated total variation bound $c_{ij}$. Also $\Delta_i V_{\rm int}$ from $*$ vanishes with all other sites pinned. Telescoping (F) in those sites bounds its magnitude by $u_b:=\sup_i\sum_jT_{ij}\le1/2$. This proves finiteness and positivity of (E) for finite volume, irrespective of the range of a one-site log weight on label space.

Hold $e$ at $*$, choose two positive-support boundary variables at $f$ (one may be $*$) and couple the two Gibbs laws on $S$. Starting from any coupling of the equilibrium marginals, update a uniformly chosen site in both using a maximal conditional coupling. Each variable takes values in a finite union of finite products of standard Borel label and group spaces. For conditional densities $p_1,p_2$ use their common part $\min(p_1,p_2)$ on the diagonal, then the product coupling of the two normalized residuals on the remaining mass. This measurable update has disagreement probability equal to total variation. For the disagreement probabilities $p_i$ the updated site has bound $c_{if}+\sum_{j\in S}c_{ij}p_j$. For $|S|>0$ the maximum of $e^{\gamma d(i,f)}p_i$ after a random update is bounded by its previous maximum times $1-1/(2|S|)$ plus $B_0/|S|$. Iteration with both marginals stationary gives limiting upper bounds $2B_0e^{-\gamma d(i,f)}$. For $S=\varnothing$ the comparison involves only $e,f$. For the root observable

$$
 G_e=\int e^{V_{\rm int}(\xi_e,\xi_{-e})-V_{\rm int}(*,\xi_{-e})}\,d\pi_e
$$

we have $e^{-u_b}\le G_e\le e^{u_b}$ and oscillation in coordinate $i$ at most $e^{u_b}T_{ei}$. Compare its means by the coupling and include the direct change at $f$, then use the lower bound before taking the log. The difference of the two log insertion ratios is at most

$$
 e^{2u_b}\left(T_{ef}+2B_0\sum_{i\in S}T_{ei}e^{-\gamma d(i,f)}\right)
 \le C_R e^{-\gamma d(e,f)} . \tag{H}
$$

The last constant is uniform by the grid sum and the triangle inequality. The factor $M_e$ cancels. In (E) set $B(v)=\int e^{V_{\rm int}(*,\xi_S,v)}\,d\pi_S$ with all other marks pinned. Integrating $f$ averages those ratios with the probability measure $B(v)\,d\pi_f(v)/\int B\,d\pi_f$. The average lies between the extremal ratios. This proves (H) for $D^R_{ef}(S)=\Delta_e\Delta_f\log Z_R(S)$, with full probability Haar on the chosen marks, on all aligned sides and $K$. This is a result for a specified positive part of the Wilson expansion. [Regional inputs HE 144–189; compare the cold-only heat bath in lane `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteu-sparse-haar.md:160–181`.]

## Erasing a component in a common exterior

**PROVED · Join versus split.** Put two hot marks on the grid, keep the exterior field fixed, and compare their two mandatory boxes $X_e^0,X_f^0$ with one admissible connected $X$ containing both boxes and a connecting path. With the very same $U$, $D(U)$ and the cut action are identical in both states. `reads_class` factors out every unchanged exterior component. Inside, the numerator contains $\Phi_X(u_e,u_f,\omega_X)$ and the denominator $\Phi_{X_e^0}(u_e,\omega_e)\Phi_{X_f^0}(u_f,\omega_f)$. No congruence identifies these supports, and the first label integral ranges over the bridge sites as well. There is an exact Wilson control. At depth zero choose a bare coupling and spacing with disjoint $2r$-thickenings separated by more than $r$, and use the release's point-label Wilson witness. For an exterior with all other marks pinned (a distant cold mark also works), the split state is its minimal hull and has weight $\exp(-\beta A_{\rm Wilson}(U))>0$. The joined state is admissible but differs from that minimal hull, so its weight is exactly zero. This disproves a statewise identification, including equality of zero sets across a join. It gives no lower bound or nondecay for a positive-depth joined state. [Release `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/WilsonWeightHasTheExpansionProof.lean:16–25,29–52,60–72,834–852`; HE 80–87,161–172.]

At positive depth, for fixed hot values and fixed exterior $E=(U_{\rm ext},Y',\omega')$, the direct join-to-split test, when its denominator is positive, is the ratio

$$
 \frac{\displaystyle\int_{\Omega^X}\Phi_X\,
          \exp\!\left(\sum_z\phi_z^{\,Y'\cup X}\right)\,d\mu^X}
      {\displaystyle\int_{\Omega^{X_e^0}\times\Omega^{X_f^0}}
          \Phi_{X_e^0}\Phi_{X_f^0}\,
          \exp\!\left(\sum_z\phi_z^{\,Y'\cup X_e^0\cup X_f^0}\right)
          d\mu^{X_e^0}d\mu^{X_f^0}} .
$$

Each integrand uses its own labels together with the identical exterior labels. The common cut action and unchanged component factors have canceled. The release price gives upper estimates on label integrals, while this denominator needs a lower estimate if the test is used relatively. The cap reference in (L) avoids division by a fixed hot-state mass.

**PROVED · Cost of a connected support.** Let $X$ be one nonempty $r$-component, $h$ the number of hot lumps contained in it, $\ell=\mathrm{excessLength}(p,r,X,U)$, and $q=h+\ell$. Every hot lump meeting $X$ lies entirely in $X$ by mandatory thickening and connectivity. The $h$ designated centers cover the part of $X$ in their closed $4r$-balls. By the definition of $\ell$, its complement in $X$ has a cover by $\ell$ more closed $4r$-balls (the minimum is attained on the finite torus, and the empty remainder needs zero). Centers may repeat, be unused, or lie outside $X$. Assign each point of $X$ one covering center. Along an $r$-chain consecutive assigned centers are at distance at most $4r+r+4r=9r$. Its used-center graph is connected and has at most $q$ vertices. A simple path between the centers assigned to the two endpoints has at most $q-1$ edges. The endpoint costs are **both** $4r$, giving

$$
 d(s,t)\le4r+9r(q-1)+4r=9rq-r,\qquad s,t\in X. \tag{I}
$$

In particular the proposed $h+\ell\ge d/(9r)$ holds on the torus including across a face. For many roots in one component use this one cover and one spanning tree, with total tree length at most $9r(q-1)$. Summing (I) over all pairs would spend the same balls repeatedly. If the component fails the $R$ restriction, some attached root sees a point of it farther than $R$, including a possible one-root extension. [HE 78–94; `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/LumpsOnATorus.lean:44–51`.]

**PROVED · A relative label integral for a specified excursion.** Fix an exterior $E=(U_{\rm ext},Y',\omega')$ with positive component factors. Let $I$ be the $h$ hot sources carried by $X$ in $Y=Y'\sqcup X$. Erase the whole component and pin these sources to one, retaining every other field value, even a cold mark in $X$, and every label of $Y'$. Call the erased field $U'$ and write $\phi'_z=\phi_z(U',Y',\omega')$. The remaining hot thickenings belong to the unchanged components, each of which still meets its original hot lump. This proves admissibility of the erased state. Their factors agree by `reads_class`. Write $N_X=\{z:d(z,X)<r/4\}$, $D'=D(U')$, and $A'=A_{D'}(U')$, $A=A_{D(U)}(U)$. With $D_q'=D_q(U',Y',\omega')>0$, define the fixed-exterior ratio

$$
 a_X(U\mid E)=
 \frac{\int D_q(U,Y,\omega'\sqcup\zeta)\,d\mu^X(\zeta)}{D_q'} .
$$

All functions here are on the same side and at the same cutoff. Applying `price` with $P=\{X\}$ gives

$$
 a_X(U\mid E)\le
 \exp\!\left[-x\sigma^2(\kappa h+\kappa_1\ell)
       +x(A'-A)-\sum_{z\in N_X}\phi'_z
       +\sum_{z\notin N_X}e^{-\nu\lfloor d(z,X)/2\rfloor}\right]. \tag{J}
$$

Indeed, when $\Phi_X=0$ the numerator integrand is zero. Otherwise the entire near sum $\sum_{N_X}\phi_z$ with $\Phi_X$ is precisely what `price` integrates, using the same exterior label in `glueLabel`. If the product label space on $X$ is empty its integral is zero. Otherwise an arbitrary extension supplies the original label argument of `price`. On $N_X^c$ compare each state with the erased state by `forget` with $m=\lfloor d(z,X)/2\rfloor$. Then $r/64\le m<d(z,X)$ and $2m+2<n$. The box sees the same field, support and labels. These exterior differences are uniform in the labels being integrated. This proves (J) even if other components are large. With a sole hot mark and identity exterior it gives the per-support estimate (12) because $A=A'=0$, $\phi'=0$, and the last sum is at most $e^\nu S_{\nu/4}|X|e^{-\nu r/16}$, where $S_t=\sum_{z\in\mathbb Z^4}e^{-t\|z\|_\infty}$. Integrating a hot cap multiplies this common bound by its Haar mass. It is essential that the near sum of the *denominator* is present for a general exterior. [HE 125–146,153–189,197–210; compare `YM4 Lean/YangMills/Construction/HullsInEveryVolume/TheArrayPaysItsLumpsProof.lean:50–86`.]

**PROVED · An unrestricted one-mark mass check.** With all other marked values fixed cold at $V$, let $F'=F_n(1_e,V)>0$. There are no exterior hulls. In the hot sector of $e$, every nonempty component must meet the same connected hot lump, so the state has exactly one component. Sum over **all** its supports and integrate all its labels. HE $\mathrm{sum}$ identifies the answer with $\int_{\rm hot}F_n(u_e,V)\,d\mathrm{Haar}(u_e)$. In (1) tilt the same positive pinned law by the insertions for $V$. The field ratio at that single link is bounded above by $e^{2H}$, uniformly in $V$. Thus the sum divided by $F'$ is at most $e^{2H}$. For arbitrary fixed marked fields at the other links, summing all their states in numerator and denominator likewise bounds the full hot-to-cold-cap ratio at $e$ by $e^{2H+H\eta}/p_\eta$, because each $u$ in the cold cap costs at most $H\eta$ against the pin. These two estimates control the total mass. The diameter weight and the conditioning on a fixed labeled exterior in (P) require further information. [HE 83–87,144–146; lane `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteu-sparse-haar.md:19–31`.]

**PROVED · Terms in (J) on the sparse grid.** After erasure the shadow $U^0$ is unchanged and $D\subset D'$. Enlarging the retained region adds nonnegative plaquette or bond costs to each history. Hence $A'\ge A$. Adding or erasing a single hot mark when all others are pinned has cut cost zero. Telescope its change against the other marks, using (B), then erase the $h$ marks successively. This yields

$$
 0\le x(A'-A)\le h u_b^A,\qquad
 u_b^A=\sup_i\sum_{j\ne i} W'N(0)\sigma^2J_\delta e^{-\delta d(i,j)/8}\le\tfrac12 .
$$

For $z\in N_X$, $d(z,Y')>3r/4$ whenever $Y'$ is nonempty. The erased field agrees with $U^0$ away from the remaining hot marks, which are in $Y'$. Thus `forget_cold` at radius $\lfloor r/2\rfloor$ compares $\phi'_z$ with $\mathrm{centered}\,f_z(U^0)$ with error at most $e^{-\nu\lfloor r/2\rfloor}$. Put $\lambda=p.rt/2^{10}$. By turning cold marks on one at a time along their shortest unit-speed group arcs, the first-derivative bound in `ColdExpansion.decay` gives

$$
 |\mathrm{centered}\,f_z(U^0)|
 \le \pi p.E\sum_{i\ {\rm cold},\,u_i\ne1}e^{-\lambda d(z,i)} .
$$

All intermediate plaquettes remain cold because each star reads just one mark. The generator has unit norm and the arc length is at most $\pi$. This bound also holds for changing a single cold mark from one, with $\pi$ replaced by its arc length. [HE 10–17,29–43,175–189; `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/FieldsOnATorus.lean:63–76`, `YM4 Lean/YangMills/Construction/ColdChainAtEveryLevel/LevelsAndFields.lean:89–100`.]

There are at most $(8r+1)^4 q$ sites in $X$ and $(9r+1)^4 q$ in $N_X$ by the cover in (I). Let $j_X$ count **all** grid sources within $b/8$ of $X$, including the $h$ hot ones. The contributions of the cold sources among these are bounded by $F_0 j_X$, $F_0=\pi p.E S_\lambda$. Every other cold source is at least $b/16$ from each $z\in N_X$ and hence contributes, in total, at most $F_1(9r+1)^4 q e^{-\lambda b/32}$, $F_1=\pi p.E S_{\lambda/2}$. The same shortest-representative sum used after (J) bounds the exterior error. Define

$$
 \begin{aligned}
 E_0(r)&=e^\nu S_{\nu/4}(8r+1)^4e^{-\nu r/16}
                      +(9r+1)^4 e^{-\nu\lfloor r/2\rfloor},\\
 E(r,b)&=E_0(r)+F_1(9r+1)^4e^{-\lambda b/32}.
 \end{aligned}
$$

Then the three corrections to the negative price in (J) are bounded above by $h u_b^A+F_0 j_X+q E(r,b)$. The same cover controls the number of nearby marks by

$$
 h\le j_X\le 1+36r(q-1)/b. \tag{K}
$$

Assign to each source counted in $j_X$ a point of $X$ within $b/8$, then its used center. Different sources have centers separated by at least $b-2(b/8+4r)\ge b/2$. A traversal of the one center tree in (I) has length at most $18r(q-1)$ and visits all these centers. The successive first visits give (K).

**PROVED · Haar mass in the erased reference state.** At a fixed pair of hot values a proposed split denominator can vanish. For an integrated mark we can use its cold sector in the reference instead. For each erased site integrate an independent replacement $v_i$ in $B_\eta(1)$, with $Y',\omega'$ and all other marked values unchanged. Denote the resulting integral over the $h$ sites by $I_{\rm cap}(E,I)$. All exterior factors remain positive. In the cut minimum at positive depth a single top-bond replacement within this cold ball keeps the domain and costs at most $xa\eta$ by the last `blockFit`, since its contour average has norm at most one. To compare the two sums of $\phi$, for $d(z,i)<r/4$ use `forget_cold` twice at radius $\lfloor r/2\rfloor$ (the other hulls are farther than $3r/4$), then the cold single-arc bound with length at most $\pi\eta/2$. For $d(z,i)\ge r/4$, apply `forget` with $\lfloor d(z,i)/2\rfloor$. These arguments allow every other erased site to have already received its replacement. Consequently the absolute single-replacement log cost is at most

$$
 J(r)=aW'\eta+\tfrac{\pi}{2}\eta p.E S_\lambda
        +2(2r+1)^4e^{-\nu\lfloor r/2\rfloor}
        +e^\nu S_{\nu/4}e^{-\nu r/16}.
$$

Writing $p_\eta=\mathrm{Haar}(B_\eta(1))$, put $K_{\rm cap}=\max_{2^{16}\le r\le r_*} J(r)-\log p_\eta$ with integer $r$. Probability Haar on the unit three-sphere has radial density $(2/\pi)\sin^2\theta$. The angles $0\le\theta<\eta$ lie in the ball and satisfy $\sin\theta\ge2\theta/\pi$. Thus $p_\eta\ge8\eta^3/(3\pi^3)>0$. Integrating the pointwise lower estimate gives $I_{\rm cap}(E,I)\ge e^{-K_{\rm cap} h}D_q'$. In particular the normalization cost per erased mark is finite at fixed $g_0$, even for a fixed positive exterior state. [HE 175–189; `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/LumpsOnATorus.lean:52–71`, `YM4 Lean/YangMills/Construction/ColdChainAtEveryLevel/LevelsAndFields.lean:89–100`; the release also exports the cubic ball bound at `YM4 Lean/YangMills/Construction/TheStatementsProvedTogether/FromSimilarityCarriesTheInfiniteLatticeProof.lean:99–100`.]

For the numerator $I_X(E,I)$ integrate the $h$ original values over their hot Haar sector, and integrate the labels on $X$, holding the same exterior. For compatible values $h,\ell$ are constant on a fixed hot/cold mask. Incompatible states have weight zero. Haar mass of the hot sector is at most one. Combining the preceding estimates gives an activity ratio for the actual expansion,

$$
 \frac{I_X(E,I)}{I_{\rm cap}(E,I)}
 \le \exp\!\left[-x\sigma^2(\kappa h+\kappa_1\ell)+q E(r,b)
                  +F_0j_X+(u_b^A+K_{\rm cap})h\right]. \tag{L}
$$

The denominator is also a lower bound on the admissible locally restored mass whenever it includes these cold replacements. No lower bound on a product of hot component factors was required. The same-exterior comparison integrates the $X$ labels only once. The right side allows one-root excursions and a chain carrying many roots.

## Counting excursions and the condition needed for two roots

**PROVED · Conditional odds with a fixed exterior.** The following representation makes it possible to test one excursion without changing the sampling law of its neighbors. Give each base mark its local state as in (C), before inserting any weights. Give each possible connected support $X$ that can violate the radius restriction one extra variable, vacant or occupied. When occupied it stores its labels and the actual values at **all** grid sources $K_X=A_n\cap X$, including cold sources. It must meet the original hull conditions and violate the restriction for its attached hot marks. All other occupied supports, including local hot supports, must be farther than $r$. At $i\in K_X$ the base variable must be a cold value $v_i\in B_\eta(1)$. Integrate this unused value with $1_{B_\eta}\,d\lambda_i/\lambda_i(B_\eta)$, where $\lambda_i$ may be a pin, Haar, or their equal mixture. Elsewhere use the base variable as the actual state. Occupied long variables have measure $d\mu^X\prod_{i\in K_X}d\lambda_i(u_i)$, vacancy has mass one. Use the actual $D_q/F_n(1)$ of the assembled field and labels as the weight. Shapes and the occupied set determine each other uniquely from the components of a physical state. The extra cold integrations have mass one. This reproduces exactly the full Wilson integral. In particular it also represents sites integrated with Haar beside any set of pinned sites.

Fix the other variables. If occupation of $X$ is possible, vacancy is possible too. Removing $X$ makes the $v_i$ at its sites the actual cold values. Every other component retains all its internal fields and labels, hence its nonzero factor. Define $\alpha_X$ to be the supremum of the conditional **occupied mass divided by vacant mass**, over admissible fixed exteriors and the indicated choices of site measures, at the given $n,k,R,b$. Ignore identically zero supports. This is a ratio of integrals, so zero labels in the occupied integral cause no division by zero. The definition gives a bound even if the supremum is not attained. Reapply (J) with these $v_i$ in the reference. First erase the hot marks at cost at most $h u_b^A$. Changing the resulting field at the sources in $K_X$ to $v_i$ keeps its domain fixed and increases $xA$ by at most $aW'(\sigma+\eta)|K_X|$, by the last-bond estimate. The far comparison uses the same $X$. The near comparison is now with the cold shadow of this reference, and has the same $F_0j_X+qE(r,b)$ bound. The extra cap normalizations cost at most $p_\eta^{-|K_X|}$. Split the inner probability over its compatible hot masks or bound it by the largest of the estimates on the masks. Thus

$$
 \alpha_X\le
 \max_{\text{compatible hot masks in }X}
 \exp\{-x\sigma^2(\kappa h+\kappa_1\ell)+q E(r,b)+D_0 j_X\},
 \quad D_0=F_0+\tfrac12+aW'(\sigma+\eta)-\log p_\eta .                 \tag{M}
$$

With no compatible mask the odds are zero. Formula (M) conditions even on the retained cold replacement values. It pays for the normalization of the reference before an absolute value is taken. The constants in (M) are fixed by the table and $g_0$. The quantities $x,r,h,\ell,q,j_X$ retain their displayed dependence.

**PROVED · Rooted support count.** Fix a site $z\in X$ and the number $q$ from (I). The first used center is within $4r$ of $z$. A tour of the center tree takes at most $2(q-1)$ steps, each of length at most $9r$. Record its displacements, padding with zero steps. Every used center is visited. Among the encodings with at most $q$ distinct centers, all choices of $X$ are subsets of at most $q(8r+1)^4$ sites. Thus the number of shapes admitting such a cover is at most

$$
 (8r+1)^4\exp[q\,s(r)],\qquad
 s(r)=(8r+1)^4\log 2+8\log(18r+1).                                      \tag{N}
$$

This overcounts deliberately. Counting a mask as well costs at most $2^{j_X}$ per shape. The bound also covers wrapping supports, since displacement representatives on a torus need no more choices than in the integer lattice. Every excluded $X$ has diameter greater than $R$, including a component attached to only one mark. By (I) and (K), $j_X/q\le9r_*/R+36r_*/b$ for these supports. This step is where choosing $R$ and then a more widely spaced grid can pay for a large but fixed per-mark loss.

**PROVED · A sufficient numerical test.** Set

$$
 m=\inf_{k\in K}\big\{x_k\sigma^2\min(\kappa,\kappa_1)-s(r_k)-E_0(r_k)\big\}.
 \tag{O}
$$

If $m>0$, first take $R\ge Q+2r_*+4$ large, then choose $b$ satisfying (G) and

$$
 (D_0+\log 2)(9r_*/R+36r_*/b)
       +F_1(9r_*+1)^4 e^{-\lambda b/32}\le m/4 .
$$

After (M) and (N) the exponent is at most $-3m q/4$, including possible masks. For instance take $\rho=c=m/(72r_*)$. Inserting $|X|e^{\rho\operatorname{diam}X}$ costs at most $(8r_*+1)^4q\,e^{m q/8}$, and $q>R/(9r_*)$. A convergent geometric series gives a constant $C$ independent of $R,b,n,k$ and the bound

$$
 \sup_z\sum_{X\ni z}|X|\alpha_X e^{\rho\operatorname{diam}X}
      \le C e^{-cR}.                                                       \tag{P}
$$

The same proof with $R$ replaced in the tail of the series by $\max(R,d)$ prices individual components of diameter at least $d$. Equation (P) is a condition on a single erased component in a **common fixed exterior**. A summable estimate directly on the left can improve on the support count (N).

**CITED · What the chosen table supplies.** The relative hot cost in (M) is $x\sigma^2\kappa$ per lump and $x\sigma^2\kappa_1$ per excess ball. The retained cap mass in (D), (L) and (M) depends on $H$ and $\sigma$. Increasing $b$ reduces the per-mark loss by (K) and leaves $s(r)+E_0(r)$ per ball. At fixed $T$, $x\sigma^2\min(\kappa,\kappa_1)$ eventually dominates these terms as $x\to\infty$, since $r=\lceil x^{1/100}\rceil$ and $\nu>0$. On the requested tail $y\le x_k\le W'$. The cited table gives no inequality placing the left endpoint above this further threshold. In particular the release's support-count theorem at parameters has its own existential floor and concerns step supports $(\mathrm{bad\ bonds},Y_t)$ with their specified weights. The concrete step proof uses floor inequalities internally. Its return statement exports the new expansion, drift and uniqueness. The run-table field $\mathrm{coeff}$ exports cold response bounds. A scored price would require a compatible scored hull witness on this same flow. The proof of the no-escape predicate uses scored towers internally and exports the no-escape conclusion for each run table. I have not derived (O) or (P) from these table facts. The sign of $m$ on the fixed Wilson flow remains undetermined. [Release `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/ParametersOfARenormalizationStep.lean:64–88,127–154`, `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/FloorsOfTheParameters.lean:7–9`, `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/FreeClassesOfAStep.lean:7–24`, `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/ClassesAreCountedAtTheParameters.lean:9–16`, `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/ExpansionReturnsAtDrawnParametersProof.lean:23–42`, `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/TheExpansionReturns.lean:7–10`, `YM4 Lean/YangMills/ContinuumLimit/RunAboveTheFloor.lean:22–36`, `YM4 Lean/YangMills/Construction/ResponseInTheExpansion/TowerAtTheParameters.lean:22–27`, `YM4 Lean/YangMills/Construction/ResponseInTheExpansion/ExpansionOfTheResponse.lean:12–34`, `YM4 Lean/YangMills/ContinuumLimit/FixedReferenceLevelBound.lean:77–87`. Lane `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmter-check-flat-flow.md:76–95`.]

**PROVED · A specific release inequality that would settle the price test.** On the fixed tail it suffices to recover the $\mathrm{chain\_tail}$ and $\mathrm{log\_powers}$ clauses of $T.\mathrm{FloorConditions}(C,c',x_k)$ with $C\ge1$. Here is an explicit conversion. At $m_0=\lceil(r-1)/64\rceil\le r/32$, the first nonnegative term of $\mathrm{chain\_tail}$ gives $4e^{-120\nu m_0}\le e^{-\nu m_0}$. Thus $1/\nu\le119r/(32\log 4)<4r$. Since $\|v\|_\infty\ge\|v\|_1/4$,

$$
 S_{\nu/4}\le(1+2/(e^{\nu/16}-1))^4\le(1+32/\nu)^4\le(129r)^4.
$$

In $E_0$ the product $e^\nu e^{-\nu r/16}\le1$. In (N) use $\log2\le1$, $\log(18r+1)\le19r$. It follows that $E_0(r)+s(r)\le 2^{50}r^8\le r^{12}$ for $r\ge2^{16}$. Meanwhile $\mathrm{log\_powers}$ and $\log x\ge1$ give $r^{12}\le x^{1/6}\le x\,T.\mathrm{gasRate}\le x\sigma^2\min(\kappa,\kappa_1)/256$. This leaves a uniform positive margin in (O). The internal step proof actually takes (at its own threshold) $C=2^{40}L+4p.n_0+2^{17}$. Retaining these two clauses **for the already selected table** would therefore suffice throughout (M)–(Q). Existence of some large floor for the same $T$ alone does not locate $x_k$ above it. [Release `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/ParametersOfARenormalizationStep.lean:66–67,141–142,151–154`, `YM4 Lean/YangMills/Construction/ClusterExpansionOfAStep/ExpansionReturnsAtDrawnParametersProof.lean:30–41`, `YM4 Lean/YangMills/ContinuumLimit/TuningAtAdmissibleTables.lean:45–71`, `YM4 Lean/Formulation/FixedObservableContinuum.lean:71–101`.]

**PROVED · Why a rooted activity estimate would cover all intervening marks.** Here is a finite-volume comparison from (P). It also gives a test at a single fixed $R,b$. Use an index $i$ for each base or possible excursion variable in the representation of (M). Set $P_i=B_R(i),a_i=1$ for a base, and $P_i=X,a_i=\alpha_X$ for an excursion of support $X$. These $P_i$ are the sets on which a variable can change the assembled state. Let $c_{ij}$ be the supremum of total variation distances of the conditional law at $i$ when just the exterior variable $j$ is changed. There are table constants $C_2,\beta>0$, independent of $R,b,n,k$, with

$$
 c_{ij}\le C_2 a_i \sum_{v\in P_i,w\in P_j} e^{-\beta d(v,w)}
 \qquad (i\ne j).                                                         \tag{Q}
$$

For $d(P_i,P_j)\le 8(Q+2r_*+4)$ use total variation at most one for a base. For an excursion both conditionals have occupied probability at most $a_i$, so the distance is at most $2a_i$. Absorb the fixed range into $C_2$. Farther apart, admissibility and the positive support for the variable at $i$ are identical under the two exterior choices. Indeed conflicts are intersection or distance-$r$ constraints on the component supports, or membership of a base in a component that requires its replacement value in the cap. All such conditions for $i,j$ are vacuous at this distance. The internal field for every nonzero component factor is stored entirely at its own variable. Its factor and the per-cap normalization cancel in a mixed log difference on common positive support.

For the other factors put $t_z=\max(d(z,P_i),d(z,P_j))$. Compare the farther change twice at radius $\lfloor t_z/2\rfloor$, using (A) and HE $\mathrm{forget}$. Fields, region membership, support and labels agree there. A changed hot mark only affects its $Q$-box. This gives a sum bounded by $C\sum_z e^{-s d(z,P_i)-s d(z,P_j)}$, $s=\min(\nu,\delta)/4$. Bound the two exponentials by sums over $v\in P_i,w\in P_j$ and split each exponent in half. The triangle inequality and the summable torus kernel bound the sum over $z$ by $S_{s/2}e^{-s d(v,w)/2}$ for each pair. Denote this last bound, with its constants, by $T_{ij}^{\rm ext}$. Normalize a base update against its allowed pinned value. A log likelihood oscillation of $T_{ij}^{\rm ext}$ bounds total variation by $\min(1,e^{T_{ij}^{\rm ext}}-1)\le(e-1)T_{ij}^{\rm ext}$. For an excursion normalize the active integrand against its vacant weight. Its odds measure has total mass at most $a_i$, in both environments. For $T_{ij}^{\rm ext}\le1$, their odds densities differ in $L^1$ by at most $a_i(e^{T_{ij}^{\rm ext}}-1)$, and normalization of vacancy plus odds costs at most a factor two. For $T_{ij}^{\rm ext}>1$ use $2a_i$. This proves (Q). The complete finite Gibbs measures have finite mass by (1). If an exceptional frozen base environment has infinite update integral, assign the pinned update there. The far four-value comparison against the pinned state makes integrability equivalent on the two far environments. There is positive cold-cap mass at every feasible base update, and (M) bounds each excursion update. Thus this choice of conditional versions preserves (Q) and agrees almost surely with the Gibbs kernels. [HE 118–146,153–189.]

For several discrepancies, clear each differing variable to its safe value (pinned base or vacant excursion), then reverse the clearing path for the desired configuration. All intermediate exteriors are admissible and the unaffected component factors stay positive. Removing an excursion reveals only cold cap variables. Clearing a captured base leaves its owner's field intact. This costs at most $2c_{ij}$ for each differing $j$. Compare $f$ pinned with $f$ Haar, with $e$ assigned the half-pin, half-Haar measure in both systems. The sites of $S$ have full Haar and the other marks are pinned. At the same exterior the change of site measures affects only the update at base $f$, by at most one, and updates of excursions containing $f$, by at most $2\alpha_X$. The factor from an already occupied support or a cap normalizer common to both values of the updated variable cancels. These statements make sense even for boundary values of zero measure under one of the two priors.

For clarity, choose $0<\zeta<\min(\rho,\beta/2,c/4)$ and $M_R=(2R+1)^4$. Put $v_i=1$ for a base and $v_i=K_R=\max(1,16C_2 S_{\beta-\zeta}M_R e^{2\zeta R})$ for an excursion. Use weights

$$
 w_i=a_i|P_i|v_i e^{-\zeta d(f,P_i)} .
$$

The weighted row sum is $\sum_{j\ne i}2c_{ij}w_j/w_i$. For $v\in P_i,w\in P_j$, $d(f,P_i)\le d(v,w)+\operatorname{diam}P_j+d(f,P_j)$. Thus all excursion columns together cost at most $2C_2 S_{\beta-\zeta}K_R\sup_w\sum_{X\ni w}|X|\alpha_X e^{\zeta\operatorname{diam}X}/v_i$. This is at most $1/8$ for a sufficiently large fixed $R$ under (P), because $2\zeta<c$. A site lies in at most one base ball. The base columns in an excursion row cost at most $2C_2 S_{\beta-\zeta}M_R e^{2\zeta R}/K_R\le1/8$. In a base row other bases cost at most

$$
 2C_2 M_R e^{2\zeta R}
     \sum_{\|v\|_\infty\ge b-2R}e^{-(\beta-\zeta)\|v\|_\infty}.
$$

Increase $b$ once to make this at most $1/8$, taking the least multiple of $8L$ satisfying this inequality and the earlier spacing bounds. Then every weighted row sum is below $1/2$. Equivalently, at a single fixed choice of $R,b,\zeta$ the displayed finite-volume tests suffice if the excursion-column supremum has the indicated bound uniformly on the tail. This condition counts one-root extensions, multi-root components and their possible chains.

Random-site heat-bath updates now give the comparison exactly as in (H), starting with any coupling of the two equilibrium laws. The single-update source divided by $w_i$ is at most two. With $N$ indices the recurrence for $\max_i p_i/w_i$ has multiplier at most $1-1/(2N)$ and additive term $2/N$. Its limiting upper bound is four. The event that the actual link at $e$ equals one is determined by base $e$ and the excursion variables containing $e$. Its two probabilities therefore differ by at most $4(w_e+\sum_{X\ni e}w_X)\le C_R e^{-\zeta d(e,f)}$, by (P). In the mixed prior the odds of a Haar draw versus a pin equal $W_n(S+e)/W_n(S)$, with $S$ replaced by $S+f$ in the other system. Haar gives no atom to the identity. Equation (1) places both odds in $[e^{-H},e^{2H}]$. On the resulting compact probability interval, the log odds have bounded derivative. This proves (14) **conditional on the rooted odds test**, and exhibits how interactions outside all the changed supports enter through (Q). It uses a joint coupling of the actual exterior laws.

## What remains in the full Wilson sum

**PROVED · Exact remaining contribution.** Use a parameter $t\in[0,1]$ and write $Z_T(t)$ for the full weight with Haar at $T\subseteq A_n$ and each state multiplied by $t^N$, where $N$ is the number of components violating the radius restriction. Thus $Z_T(0)=Z_R(T)>0$ and $Z_T(1)=W_n(T)$. For a specified shape $X$, put

$$
 B_X(T,t)=
 \frac{\displaystyle\int 1_{\{X\ {\rm is\ a\ violating\ component}\}}\,
           t^{N-1}\,d{\cal W}_{T}}
      {Z_T(t)} .                                                          \tag{R}
$$

Here $d{\cal W}_{T}$ denotes counting admissible supports and integrating $D_q/F_n(1)$ over the Haar sites and the common product label measure. Evaluate the numerator only on $N\ge1$. At $t=0$ retain $N=1$. For finite $n$ all coefficients are finite and nonnegative by (1) and HE $\mathrm{sum}$, and these are finite polynomials before division. Differentiating $\log Z_T(t)$ counts every excursion in the state once. Hence the **actual** two-link difference is

$$
 D_{ef}(S)=D^R_{ef}(S)+
    \int_0^1\sum_X
       [B_X(S+e+f,t)-B_X(S+e,t)-B_X(S+f,t)+B_X(S,t)]\,dt .             \tag{S}
$$

In particular the still-needed signed estimate concerns normalized ratios. An excursion in (R) can carry both roots, one root, or neither. In the last case its exterior site densities and other components may still transmit the interaction. A bound on the probability of an excursion somewhere, even at every fixed set of marked values, would not estimate this signed sum uniformly in the volume.

**CHECKED by Claude Opus 5.5, row 2347, on paper.** On the full Wilson density the two-root difference with no other integrated marks already decays, and the fixed-number version pays a rate depending on $|S|+2$. Together with (H) this bounds the signed remainder of (S) at any fixed number of earlier links, with the corresponding constants. For arbitrary $S$ the last kernel alone gives $|D_{ef}(S)|\le3H$ by taking the difference of two log insertion odds in $[-H,2H]$. The first missing quantitative input in the excursion proof is the summability of the common-exterior odds in (M) at the scale in (P), or a signed bound directly on the integral in (S). The tests (O) and (P) are sufficient. The rank implication for (13) runs in the direction stated in row 2347. The full signed sum and the limit $16\log W_n(A_n)-\log W_{2n}(A_{2n})\to0$ remain open on this table. [Lane `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteu-sparse-haar.md:19–31,97–113,137–154`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteu-check-sparse-haar.md:105–123`.]

**PROVED · Scope of the sparse observable.** If a positive multiplier depends only on the holonomy of a winding loop of untouched links, the multiplier takes its flat value at every field sampled by every $W_n(T)$. For a straight direction-one winding loop, $1+t(1-\operatorname{Re}\operatorname{tr}U_{\rm loop}/2)$ with $t>0$ equals one on every sampled configuration and changes the full positive-density integral, since a nonidentity loop has positive Haar mass. Thus (13) tests precisely the specified sparse grid.

## Verification

**CHECKED by the row author against source.** The source checkout used for the release has revision `3932084a9b82fc79466b4a2faad9ec032b637445` and the lane has revision `4e1300b42566f2bd5a51dd3f23ca59e401ca3d06`. The regional statements and the two Wilson test cases above were checked against their definitions. Equations (A)–(S) are hand arguments, with (O)–(Q) explicitly conditional where indicated. An independent check of this row is pending.

The integer sublemmas are in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteu-cut-hulls/CutHullsArith.lean`. The Mini's SSH transport was unavailable from this sandbox, before the memory check or a Lean job could run. There is no kernel output, including no observed `#print axioms` output, for this row. For the lead's replay, put the file in the designated `r2349` folder, require at least 40 percent free memory on `memory_pressure`, and run the following Lean 4.36.0 command there.

```sh
~/.elan/bin/lean -j1 -M 4000 CutHullsArith.lean
```

RESULT: The hand proofs establish the mixed cut-cost bound (B), uniform decay for the restricted Haar sum (H), and the same-exterior excursion bounds (J), (L) and (M) for the actual Wilson expansion. Matching one joined hull to two separate hulls fails even at bare Wilson weight. The first unproved step for the full density is summability of the normalized excursion odds in (P) on the fixed calibrated table, or a direct cancellation estimate for the signed term in (S). The unrestricted bound in (14) and the limit in (13) remain open here.
