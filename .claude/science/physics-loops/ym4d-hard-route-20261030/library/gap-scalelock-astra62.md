# Repo search

Row 2061 at `2da7e433d`. I searched `origin/main` (`8b11ae2bb95e`) and `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141` for scale lock, first-passage calibration, fixed box coupling, the two-box ratio, running or background-field coupling and least root. “Scale lock” matched a historical Poisson note. The release names `betaAt L M`, `bare_root_with_window_data`, `NoEscapingLevel`, `secondStep T`, the trial pole and a two-point comparison of passage indices gave no hits on these refs.

- **CITED.** On main and PR 10141, `research/ym4d/library/in1.md`, Theorem 12, gives $g^{-2}<X_J\le g^{-2}+B_\sharp$ and $\beta/(J\log L)\to11/(3\pi^2)$ on admitted hard-constraint runs of unbounded depth. Main's `cl1.md`, line 59, imports the window. In the same directory on main and PR 10141, `t0-tree.md`, AII-T-b, transfers subsequential torus limits under a torus floor and a kernel bound. Its tuned-family identification is conditional.
- **CITED.** On PRs 10114 and 10133, `.claude/science/toe-ruleset-20261021/agents/ym4d-existence/EXISTENCE.md`, ES3, assumes tuning at unit scale. PR 10134's `parts/upper-chain.md`, Text 14 in this lane, uses first-passage distance for regular cells.
- **CITED.** Rows 1449, 1451/1453 bound the release's terminal inverse coupling on the whole tail. Row 1456 distinguishes the two block maps and proposes a bounded difference of passage indices. Rows 1461/1462 give a bounded error about the bare centre (1). Row 1940, Test A, leaves the physical identification open. [Terminal window](sa-ym4-lean-trajectory-check-astra62.md) · [Block maps](prior/sa-ym4-lean-flow-vs-ca-opus.md) · [Bare centre](gap-crux-direction-astra62.md#a-bounded-interval-of-bare-inverse-couplings) · [Test A](gap-crux-solve-fable.md)
- **CITED.** Row 2035 proves the ratio if the two coordinates are known stops on one run. Rows 2032/2034, 2049 and 2054 consume fixed parameters. Check 2057 and row 2048 leave M2a open. The November 8 digest treats earlier UV obligations. Registry FIRST-PASSAGE-OFFSETS concerns an account bare offset, and 9.13 concerns its tuned family. The row-specific prior file is absent. [Two-side test](gap-cub6-astra62.md) · [Check 2057](gap-weakchain-check-opus.md) · [M2a, row 2048](gap-crux-skeleton-combined.md#L632-L644) · [Prior digest](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)

**Finding.** On both original boxes, the calibration gives a compact weak interval for the release's running inverse coupling and for a coupling measured with two local energy probes at first passage. A length defined by a fixed value of the normalized covariance stays between two positive constants in physical units. Under the account's finite-torus two-point hypotheses, its first-passage index on the same bare inputs differs from the release cutoff by only a bounded number of steps. The precise relation to the four-box Wilson response remains open.

## What the two constructions already give

**CITED.** The account and outline are by Ethan Sussman and Levent Alpoge, with Claude and Codex. Tadeusz Bałaban supplied the block transformation and the coupling renormalization cited in CA-I 606–625 (CMP 109, 119). For its run from bare inverse coupling $b$, CA-I Lemmas 4.19 and 4.2 give

$$
\lambda_\sharp(j-i)-c_5\le X_i-X_j\le B_\sharp(j-i),\qquad
g^{-2}<X_J\le g^{-2}+B_\sharp .
$$

Here $b\ge g^{-2}+B_\sharp$, $0\le i\le j\le J$, and $J$ is the first index with $X_J\le g^{-2}+B_\sharp$. The arithmetic is proved for the stated increments and defined prefixes. Its application to the actual hard-constraint run in Proposition 4.19 assumes (H1)–(H6), (a)–(h) including (a′), and the earlier representations. Part (b) cites two proofs incomplete at a marked step. Under those hypotheses the same increments apply on each admitted torus through $J$. CA-I Corollary `4.19:cor-windows`, already ported in P5, places $X_{J-l}$ in $(g^{-2}+\max(0,\lambda_\sharp l-c_5),\,g^{-2}+B_\sharp(l+1)]$. It gives simultaneous limits at fixed integer lags along a subsequence. CA-III Lemma 9.13 treats the account's tuned bare values $a_n(X)$ under its frozen-pair and matching hypotheses. CA-II Lemma 7.3 labels the nonconvergence of first-passage offsets outstanding. Neither identifies the release root. [Bałaban source record](lit-balaban.md) · [Outline index](sa-index/README.md) · [Indexed obligations](sa-index/obligations.md) · [Arithmetic port, §2](port/p1-base.md) · [P5, fixed-depth windows](port/p5-induction.md#L612) · [CA-III, 69264–69295](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L69264-L69295) · [CA-II, 65470–65489](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L65470-L65489) · [CA-I, 56342–56385](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L56342-L56385) · [CA-I, 56419–56523](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L56419-L56523) · [Outline, 20027–20041](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20027-L20041)

**CITED.** In the Lean release let $X_j(b)$ denote `TotalDensityFlow.coupling` after $j$ steps from $b$. The release selects $g_K$ as the least positive root in $g$. Thus $b_K=\beta_K=g_K^{-2}$ is the *greatest* positive root in inverse coupling. On the torus of physical side $2L^M$, the connected covariance of the two specified plaquette-energy smears, separated by three physical units, equals $r(g_0)=c_{\rm ref}g_0^4>0$. Use the common refined table with the no-escape property, as in check 1462. Fix a height $H$ from its root theorem, the resulting $M,\delta$, and one $0<g_0<\delta$. Rows 1451/1453 (BND) give
$$
 H\le X_K(b_K)\le W(g_0)<\infty\quad(K\ge K_0).
$$
The lower bound comes from the root theorem. No-escape at the same positive response gives the upper bound on the full tail. BND-2 gives a first passage $J(K)$ for *this* bare inverse coupling at a fixed threshold, with $0\le K-J(K)\le D$. It does not require $J(K)=K$. On every admitted prefix the release gives $\lambda(j-k)-c_r\le X_k-X_j\le 2B(j-k)$ for $k\le j$, with $B=T.B$. These bounds permit either sign for a single step. These results apply to the release witnesses. The total real function `betaAt` by itself puts no conditions on arbitrary choices of $L,M,g_0$. [Stage 0, definition of betaAt](../lean/gapchain/GapChain/Stage0.lean#L150-L152) · [Release data used in the local Lean consumer](../lean/gapchain/GapChain/PurIo.lean#L404-L438) · [BND and BND-2](sa-ym4-lean-trajectory-check-astra62.md)

**CITED.** Put $d=11\log L/(3\pi^2)$. For the common refined table, let $a_j$ be its one-loop term, $z_j$ its second-step term, $|z_j|\le Q$, and $|\sum_{j=u}^{v-1}(a_j-d)|\le 2c$ on every interval. At each fixed admitted positive response, rows 1461/1462 give
$$
 B_k=\sum_{j<k} a_j+\frac1d\sum_{j<k}\frac{z_j}{k-j},
 \qquad |b_k-B_k|\le C \quad(k\ge k_0).                       \tag{1}
$$
The constants can also be chosen on a closed interval of positive reference levels inside the calibration range. The centre in (1) retains the actual second-step table. This is stronger than the leading slope in `coupling_limits_at_offset`. That declaration itself takes a sequence of first-passage pairs with a fixed lag. [Row 1461, (1)–(2)](gap-crux-direction-astra62.md#a-bounded-interval-of-bare-inverse-couplings) · [Row 1462, step 2](gap-crux-direction-astra-check-opus.md) · [Local use of the refined recurrence](../lean/gapchain/GapChain/PurIo.lean#L101-L137)

## A fixed change of box size at the same bare action

**PROVED from (1).** Write $H_v=\sum_{j=1}^v1/j$, $H_0=0$. For every integer $v\ge0$ and $k\ge k_0$,
$$
 |b_{k+v}-b_k-dv|\le 2C+2c+\frac{2Q}{d}H_v.                      \tag{2}
$$
The one-loop difference costs at most $2c$. In the second sum the $v$ new entries cost at most $QH_v$. The weight lost by the old entries is
$$
 \sum_{j=1}^k\left(\frac1j-\frac1{j+v}\right)
 =H_k+H_v-H_{k+v}\le H_v.
$$
The two root errors cost $2C$. This proves (2), also when individual $z_j$ have different signs. Row 1876, Theorem 3.3, and its check 1884 already bracket the root change at a sufficiently wide stride. Equation (2) bounds the error around $dv$ at every stride. [Stride comparison, check 1884, F8](gap-iaem-carbon-check-opus.md#L265)

For $t=2L^{m_t}$ put $k_t=K+m_t-M$. At late $K$, $k_t\ge k_0$ and $tL^K=2L^{M+k_t}$. On this very torus, $b_{k_t}$ calibrates the same reference test in its rescaled units. Its separation in the original units is $3L^{m_t-M}$. Equation (2), applied in the correct index order, bounds
$$
 |(b_{k_t}-b_K)-d(m_t-M)|
 \le 2C+2c+(2Q/d)H_{|m_t-M|}.                                    \tag{3}
$$
Thus retuning either box to the same scaled reference response costs a bounded change in **bare inverse coupling**, at every late cutoff. The unit change preserves incidence, Haar measure and action and pulls each smear back by the inverse dilation. The weak chain evaluates both boxes at $b_K$ itself. [Exact dilation of the Wilson integrals](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20084-L20111)

There is one direct test at the original $b_K$. Write $R_k(b)$ for the reference covariance. If $v=M-m_t>0$ and $dv>2C+2c+(2Q/d)H_v$, then $b_K>b_{k_t}$ by (2). It follows that $R_{k_t}(b_K)<r(g_0)$. Indeed $R_{k_t}$ is continuous, tends to zero at positive infinity and attains $r(g_0)>0$ for the last time at $b_{k_t}$. Any larger value to its right would force another crossing. This estimate is one-sided, and the condition on $v$ must be checked for the chosen box. Row 1461 proves the continuity and cold limit at each fixed cutoff. [Last-root comparison](gap-crux-direction-astra62.md#a-bounded-interval-of-bare-inverse-couplings)

For a proposed constant $\kappa$ in a two-loop subtraction, (1) also gives
$$
 b_K-dK-\kappa\log K
 =\frac1d\sum_{j=1}^K\frac{z_{K-j}-d\kappa}{j}+O(1).             \tag{4}
$$
Indeed $\log K\le H_K\le1+\log K$ by integrating $1/x$ on each unit interval. The remaining one-loop error is bounded. At fixed $t$, replacing $K\log L$ by $\log(tL^K)$ adds a constant, and $\log\log(tL^K)=\log K+O(1)$. A bounded remainder for the **specified** coefficient is therefore equivalent to boundedness of the weighted sum in (4). The first-passage window alone does not establish the equivalence claimed in row 2048 between a physical lock and that subtraction. The known bound $|z_j|\le Q$ alone gives only $O(1+\log K)$ for the remainder. For example a constant table $z_j=z$ contributes $(z/d-\kappa)\log K+O(1)$. This last calculation tests the inference from a bounded table. It gives no drift rate for the Wilson table.

## Which scale the release can lock

**PROVED from the release bounds.** Fix $s=2L^m$, $m\ge1$, and $q=L^i\ge256$ as in row 2032. A block step multiplies the mesh by $L$. To read both boxes on one coarse cube of side $h_b=2L^p$ in lattice units, the required indices are
$$
 j_s=K+m-p,\qquad j_{qs}=K+m+i-p .
$$
Indeed $h_b L^{j_t}=tL^K$. The mesh at the readout is $t/h_b$. The choice $p=M$ gives the reference-box indices $k_t$ of (3). Reading both boxes at index $K$ would give the same mesh and the same scalar $X_K$. It would leave different numbers of sites on the two coarse cubes. Rows 1830 and 1876 already distinguish a coupling at a fixed stop from one at the full box period. [Row 1830, reference geometry](gap-step1-uniform-astra62.md) · [Check 1884, F2](gap-iaem-carbon-check-opus.md#L104)

For example, fix $p=m+i+r$ with integer $r\ge0$. The two lags $r_t=K-j_t$ then equal $r+i$ and $r$, respectively. Both indices lie in the supplied prefix for $K\ge r+i$. At zero source put $U_{t,K}=X_{j_t}(b_K)$. BND and the interval drift give
$$
 H+\lambda r_t-c_r\le U_{t,K}\le W(g_0)+2B r_t,\qquad
 U_{s,K}-U_{qs,K}\le 2Bi.                                          \tag{5}
$$
Choose $r$ so that $H+\lambda r-c_r\ge\max(u_{\rm w},2Bi)$ for any prescribed inverse-coupling floor $u_{\rm w}>0$. Then both scalars lie in one compact weak interval, and $U_{s,K}\le2U_{qs,K}$. This is the required direction since $x_t=4/u_t$. It holds for every late $K$ on the same $b_K$. The scheme choice $h_b$ fixes the physical scale factor $1/h_b$. Taking $r$ larger changes that factor.

If instead a prescribed $h_b$ puts a stop past $K$, the floor must allow the extra steps. For example let $p\le m$ and $v=m+i-p$. If $H-2Bv>\max(y_F+2B,u_{\rm w},2Bi)$, where $y_F$ is the table's flow floor, the same scalar conclusion holds at the prescribed stops. Induct on $0\le l\le v$. The value at $K+l$ lies between $H-2Bl$ and $W(g_0)+2Bl$. The lower bound keeps the prefix above $y_F$ for the next defined step, whose absolute size is at most $2B$. Summing the $i$ steps between the boxes gives the ratio as in (5). One may choose a sufficiently high $H$ **before** choosing the reference witnesses $M,\delta$. Raising $H$ after those witnesses have been fixed would require a new premise. [Run domain and root quantifiers, row 1451](prior/sa-ym4-lean-trajectory-opus.md) · [Geometry, CA-I 405–421](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L405-L421)

### A measured coupling on both Wilson boxes

**PROVED from the release's coupling tie.** There is an operational example on the very two finite Wilson cubes, with no change to $b_K$. Put $W_0=W(g_0)$ from BND. Choose one passage threshold $w>W_0+B_s$ so large that $g=(w-B_s)^{-1/2}\le\gamma$, where $B_s,\gamma$ are the release witnesses. The same table supplies its comparison constant $C_T$ for all these $g$. Since $b_K\to\infty$ and $X_K\le W_0$, at every late $K$ there is a first crossing $1\le J\le K$ of $w$ from above. Here the release gives $w-B_s<X_J\le w$. Put $\rho_K=K-J$. Interval drift on the original run proves
$$
 \frac{w-B_s-W_0}{2B}<\rho_K\le\frac{w-H+c_r}{\lambda}.
$$
The left inequality follows from $X_J-X_K\le 2B\rho_K$, and the right one from $X_J-X_K\ge\lambda\rho_K-c_r$. Thus $J\to\infty$ for fixed $w$.

In passage units the physical side $t$ becomes $tL^{\rho_K}=2L^{m_t+\rho_K}$. It is still an admitted torus side, and its lattice has exactly $tL^K$ sites per direction. The tie requires a side at least $\exp((\log w)^3)$. The lower bound on $\rho_K$ meets this requirement on **both** boxes for all large enough fixed $w$. Indeed $\log s+[(w-B_s-W_0)/(2B)]\log L$ eventually exceeds $(\log w)^3$, since $e^v\ge v^4/24$ for $v=\log w>0$. The integer upper bound on $\rho_K$ is finite after $w$ is chosen. Any depth threshold for this finite set of sides is met by all sufficiently late $K$. [First-passage quantifiers, row 1451](prior/sa-ym4-lean-trajectory-opus.md#L76) · [Common comparison constant](../lean/gapchain/GapChain/PurIo.lean#L405-L419) · [Exact dilation of the test functions](../lean/gapchain/GapChain/Offset.lean#L47-L65)

On each such torus take the release's two specified tent functions, of scale $w^{1/95}$ in passage units. Let $Z_{t,K}>0$ be their connected energy covariance and $A_{t,K}^{\rm tent}$ the release amplitude times their torus kernel. In these units the measured inverse coupling is $U^{\rm tent}_{t,K}=\sqrt{A_{t,K}^{\rm tent}/Z_{t,K}}$. The tie gives
$$
 (1-\epsilon)X_J\le U^{\rm tent}_{t,K}\le(1+\epsilon)X_J,\qquad
 \epsilon=C_T(w-B_s)^{-1/100}.
$$
The same $X_J$ applies on both boxes. Therefore $U^{\rm tent}_{s,K}/U^{\rm tent}_{qs,K}\le(1+\epsilon)/(1-\epsilon)\le2$ once $\epsilon\le1/3$. Both measured values lie in $[(1-\epsilon)(w-B_s),(1+\epsilon)w]$ on the entire late tail. The ratio of the two endpoints tends to one as $w$ increases. This proves a compact, arbitrarily weak window with arbitrarily small *relative* width for this specified prescription. Its physical probe size is $w^{1/95}L^{-\rho_K}$, common to both boxes and allowed to vary with the passage offset. The chain's action variance integrates over all separations. The measured tent coupling supplies a candidate weak parameter. Applying it to that variance still needs an observable comparison. [Coupling tie and its normalization, check 1453](sa-ym4-lean-trajectory-check-astra62.md#L74)

**PROVED, a reference length measurable without blocking.** Use two fixed passage thresholds $w$ and $4w$, taking $w$ large enough that $B_s\le w/8$ and both relative errors are at most $1/8$. At either threshold $v$ the physical tent scale is $a_v=v^{1/95}L^{-(K-J_v)}$. The lag bounds above put all these scales in a single fixed interval $[a_-,a_+]\subset(0,s/12)$ on both boxes. For the upper endpoint use $sL^{K-J_v}\ge\exp((\log v)^3)>12v^{1/95}$ and the fact that only finitely many lags occur. The step bound gives $J_w-J_{4w}>(3w-B_s)/(2B)$, so $a_{4w}<a_w$ for large $w$.

For $a\in[a_-,a_+]$ let $Z_t(a)$ be the Wilson covariance of those tents drawn at physical scale $a$, and $A_t(a)>0$ their free amplitude. The kernel has degree $-8$ and the two volume elements together have degree $8$, so the normalized covariance $Z_t(a)/A_t(a)$ agrees in physical and passage units. At $a_{4w}$ it is below $(2w)^{-2}$ and at $a_w$ it is above that value. At fixed cutoff $Z_t(a)$ is continuous in $a$ because each of the finitely many plaquette weights is continuous in $a$. The free integral is continuous too, since its supports stay a positive distance apart. The level set of the normalized covariance at $(2w)^{-2}$ thus has a largest point in $[a_-,a_+]$. This defines a length from a Wilson measurement. At every late $K$ that length lies between $a_-L^K$ and $a_+L^K$ in lattice units. The measurement gives a physical reference length with bounded scale error. The susceptibility test (8) uses a different measurement. [Tents and kernel, row 1846](gap-weak-cumulant-astra62.md#the-size-of-the-signal-on-the-prescribed-tents)

### Comparing the release cutoff with the account's first passage

**PROVED conditional on CA-I's admitted run and CA-II's finite-torus two-point bounds.** Fix a common admitted $L$ and one sufficiently weak *account* passage coupling $g_c$. Write $N=N(b_K,g_c)$ for its first-passage index at the release's bare input $b_K$. Suppose clause (0) of the account and the hypotheses of CA-II Theorem 8.18 (C9) hold on this family. For the comparison it suffices that the finite bounds (a)–(b) hold on **one** fixed admitted account torus $S_c=2L^{m_c}$. Then
$$
                         |N(b_K,g_c)-K|\le D_c                        \tag{C}
$$
for some finite $D_c$ on the entire late tail. The two block transformations can be different. The observation shared by them is the covariance of the same two weighted sums of Wilson plaquettes.

**Inputs.** For height-one bumps of a fixed admitted shape, C9 bounds that covariance between $c_1/(1+h)^2$ and $C_1/(1+h)^2$ at large witness depth $h$. This follows directly from its bounds (b) with fixed $g_c$, $\lambda_\sharp>0$, $B_\sharp>0$, and positive kernel bounds. In account units, $h=h(\delta)$ is the least integer with $C_W(h)L^{-h}\le\delta$, where $\delta$ is the test scale. For fixed $g_c$ the room $C_W(h)\ge1$ grows at most as a fixed power of $\log(2+h)$. Minimality gives $\log_L(1/\delta)\le h<1+\log_L(1/\delta)+\log_L C_W(h-1)$ when $h>0$. Thus $h/\log_L(1/\delta)\to1$ as $\delta\downarrow0$. C9 requires $h\ge\max(s_W,s_{\rm vol}(g_c,m_c))$ and $N-h\ge k_W$. Its antecedents include the horizon and two witness propositions, the flow, reflection positivity and the continuum kernel. The account and port retain open inputs in these propositions. This use is on the finite lattice. [CA-II, test class and depth](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L68376-L68424) · [CA-II, finite-torus theorem](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L144922-L145008) · [Port P9, C9 and hypotheses](port/p9-witness.md#L313)

For the release's height-one tents at a threshold $w$, the radii are $99w^{1/95}/100$, with a flat core of half that radius. The centres are $7w^{1/95}/2$ apart. The gap between supports is $(38/25)w^{1/95}$. After dilation to scale $\delta$ these tents are in the account's class at $\delta$. A single positive shape constant works since each flat core has volume $|B_4(1)|(99/200)^4\delta^4$ and the Lipschitz constant is $200/(99\delta)$. Choose the shape constant first, then $g_c,m_c$. On a side exceeding $12w^{1/95}$, all cross-distances use Euclidean representatives. The integral against the inverse-eighth kernel is bounded above and below by positive constants independent of $w$ because each support has volume proportional to $(w^{1/95})^4$ and each cross-distance is between two positive constants times $w^{1/95}$. Use the two flat cores for the lower bound. Thus the release tie bounds the covariance between $c_2/w^2$ and $C_2/w^2$ for large $w$ at every positive first passage and every torus above its floor. This imports the shape and the tie from rows 1453 and 1846. [Row 1846, prescribed pair](gap-weak-cumulant-astra62.md#the-pair-that-calibration-reads) · [CA-I, bare observable](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L452-L480)

**Proof of (C).** The two-sided drift at the account passage and its bounded endpoint imply $cK\le N\le CK$ with fixed $c,C>0$ for large $K$, because $b_K/K\to d>0$. Suppose along a sequence that $v=|N-K|\to\infty$. Put
$$
 l=\left\lceil16\,\frac{(\log(2+v))^3}{\log L}\right\rceil,\qquad
 j_0=\min(N,K)-l,\qquad w=X_{j_0}(b_K).
$$
Here $l\to\infty$, $l/v\to0$ and $j_0$ is positive and of order $K$. By the release interval estimates, $w$ is bounded above and below by positive constant multiples of $K-j_0=l+(K-N)_+$. In particular $w\to\infty$. At this threshold take the release's *first* crossing $J\le j_0$. It is positive since $b_K-X_{j_0}\ge\lambda j_0-c_r>0$. Also $0\le j_0-J\le c_r/\lambda$, since $X_J\le w=X_{j_0}$ and the same lower drift applies between $J$ and $j_0$. This uses the tie at $g=(w-B_s)^{-1/2}\le\gamma$ with its common $C_T$. It allows thresholds depending on $K$.

Set $e=N-J=l+(N-K)_++O(1)$. In release passage units use torus side $S_c L^e$. The fine torus is then exactly the account torus of lattice side $S_c L^N$, with the same bare weight. As $w\le C'(v+l)$, eventually $\log w\le2\log(2+v)$. Thus $e\log L\ge l\log L\ge(\log w)^3$. This verifies the release's large-volume floor. In account units the tent scale is $\delta=w^{1/95}L^{-e}$, so $\log_L(1/\delta)=e-\log_L(w)/95\sim e$. The fixed volume floor on the account side is met since $h(\delta)\sim e\to\infty$. For the other depth condition, $N-e=J$ is bounded below by a positive multiple of $N$, while $h-e=o(e)$ and $e\le N$. Hence $N-h\to\infty$. These checks keep the account torus fixed even when the release floor grows with $K$.

The two covariance bounds now concern precisely the same integral. Dilation fixes every test value at its plaquette barycentre. The normalized trace, product Haar law and $b_K$ coincide. It follows that $w$ and $1+h$ bound one another up to fixed positive factors. Yet their sizes are $l+(K-N)_+$ and $l+(N-K)_+$, respectively, up to fixed factors. The larger is of order $v$ and the smaller of order $l=o(v)$. This contradiction proves (C). If the account supplied $b_K=dN+\kappa\log N+O(1)$ on these passages, (C) would transfer that bound to $dK+\kappa\log K$ on the full release tail. This two-loop premise is additional to (C). [Exact dilation](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20088-L20110)

At the fixed stops $j_t=K-r_t$ of (5), choose $r>D_c$. Their distances below the account passage are between $r_t-D_c$ and $r_t+D_c$. The account's fixed-depth bounds at the start of this note give a compact interval there, uniformly in $K$. The upper drift between stops is $B_\sharp i$. Choose $r$ so the lower endpoint at $qs$ exceeds both $B_\sharp i$ and the prescribed weak floor. This proves the two-box ratio for the account's running coordinate **on the release's bare inputs**, under the stated CA hypotheses. To apply an account theorem on the two original tori, its torus floor in passage units must also hold there. For example $m\ge m_{\mathbb T}(g_-(g_c))+D_c$ suffices since their exponents in those units are $m_t+K-N$.

One can now fix the probes in **physical** units at a small fraction $\alpha$ of each box side. On both original boxes use height-one tents as above, at scale $\alpha t$, and measure $U^{\rm loc}_{t,K}=\sqrt{(9/\pi^4)\mathcal K_{\rm free}/Z_{t,K}}$ with their free kernel and their actual covariance. Under C9 on the indicated tori, this coupling lies between positive constant multiples of $\log(1/\alpha)$ for all small fixed $\alpha$ and all sufficiently late $K$. Indeed (C) leaves just finitely many offsets. At each offset the scale in account units is $\alpha tL^{K-N}$, the torus is fixed, and $h/\log_L(1/\alpha)\to1$. The kernel stays between two fixed positive constants by the tent bounds above. Use the smallest and largest constants across that finite list. This proves compactness for fixed physical tests under C9. Its two-sided constants alone do not yield the factor two for this readout. The stronger relative-error assertions in outline Theorem 7.1(i), **if granted**, give $U^{\rm loc}_{t,K}/\log(1/\alpha)\to11/(3\pi^2)$ uniformly on the allowed late cutoffs as $\alpha\downarrow0$. In that formula the field normalization tends to one, the torus remainder tends to zero on each of the finitely many tori, and $\log(1/(\alpha tL^{K-N}))=\log(1/\alpha)+O(1)$. This suffices for the ratio too. [Outline, stronger two-point law](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L25972-L25985) · [Port P9, scope of the two-sided rate](port/p9-witness.md#L493)

### Fixed poles for the release scalar, including a bare source shift

**PROVED from the cited release estimates.** There is a choice of two constants before $K$ for which even the shifts $b_K+z$, $0\le z<\infty$, can be compared in the norm of row 2035. In this paragraph a large lag is a choice of RG scale. Fix the table, $g_0,m,i$, then choose $r$, and then take $K\ge\max(K_0,r+i)$. Take
$$
 u_s=d(r+i),\qquad u_{qs}=dr .
$$
For $r\ge i$ these satisfy the ratio. For each $\eta>0$ one can choose $r$ so large that on both boxes
$$
 \left|X_{j_t}(b_K+z)-(u_t+z)\right|\le\eta(u_t+z)
 \quad\hbox{for every such }K\hbox{ and every }z\ge0.               \tag{6}
$$

Row 1461's estimate in the proof of its (2) gives
$|X_{K-l}(b_K)-dl|\le C_0(1+\log l)$ uniformly in $K\ge l$ on the late tail, for $l$ sufficiently large. To handle the shift, put $a=\lambda/2>0$ and take $r$ large enough that $H+\lambda l-c_r\ge al$ and $al$ exceeds the release's `runFloor` for $l\ge r$. At every $j\le K-r$, the original run truncated at $j$ is tuned to $X_j=X_j(b_K)$ above that floor. Apply `tuned_branch_of_le` to $b_K\le b_K+z$ on this prefix. With $Y_j=X_j(b_K+z)$ it supplies a tuned run and $3z/4\le Y_j-X_j\le5z/4$. This uses the floor condition specified in check 1884, F8. [Row 1461, endpoint estimate](gap-crux-direction-astra62.md#a-bounded-interval-of-bare-inverse-couplings) · [Check 1884, F8](gap-iaem-carbon-check-opus.md)

For either run the refined step has the form $X_j-X_{j+1}=a_j+z_j/X_j+e_j$ with $|e_j|\le A X_j^{-5/4}$. The table entries $a_j,z_j$ are common to both runs. Write $\Delta_j=Y_j-X_j$. Subtract the two steps. For $l=K-j>r_t$ this gives
$$
 |\Delta_{j+1}-\Delta_j|
 \le \frac{5Qz}{4a^2l^2}+\frac{2A}{(al)^{5/4}} .
$$
Indeed the reciprocal difference is $|\Delta_j|/(X_jY_j)$, and $Y_j\ge X_j\ge al$. Sum from $j=0$ to $j_t-1$, using $\Delta_0=z$. Integrating the decreasing powers on $[r_t,\infty)$ bounds the two sums. Hence
$$
 |\Delta_{j_t}-z|
 \le \frac{5Qz}{4a^2 r_t}+\frac{8A}{a^{5/4}r_t^{1/4}} .
$$
Add the zero-shift error $C_0(1+\log r_t)$ and divide by $dr_t+z$. The result is at most
$$
 \frac{5Q}{4a^2r_t}
 +\frac{8A}{da^{5/4}r_t^{5/4}}+\frac{C_0(1+\log r_t)}{dr_t}.
$$
It tends to zero with $r_t$, uniformly in $K,z$. This proves (6). [Refined step as used in Lean](../lean/gapchain/GapChain/PurIo.lean#L114-L137) · [Common-table check, row 1462](gap-crux-direction-astra-check-opus.md)

Let $p_u(z)=3d/(u+z)^3$, $a(u)=3d/(2u)$, and $\|f\|_w=\int_0^\infty z|f(z)|\,dz$. Integration gives $\|p_u\|_w=a(u)$. For $0<\eta<1$ equation (6) bounds the cost of replacing $3d/X_{j_t}(b_K+z)^3$ by $p_{u_t}(z)$ by
$$
 \left[(1-\eta)^{-3}-1\right]a(u_t).                                \tag{7}
$$
Both pointwise bounds follow by cubing the two positive endpoints in (6) and taking reciprocals. Convexity of $v^{-3}$ shows that the endpoint $1-\eta$ gives the larger absolute change from one. Choose $\eta$ with $(1-\eta)^{-3}-1\le1/16$, then choose $r$ as above. This pays at most $a(u_t)/16$ on both boxes. The release scalar now has a fixed pole with room in the printed $a(u_t)/8$ budget. In particular, if its measured susceptibility $G_{K,t}$ obeys $\|G_{K,t}+3d/X_{j_t}(b_K+\cdot)^3\|_w\le a(u_t)/16$, then the triangle inequality proves (8) with these fixed constants. For a chain stated with free trial parameters this completes their choice. For a chain stated with a prescribed measured coupling it leaves the identification of that coupling.

## The lock the Wilson comparison uses

**CITED.** Row 2032 writes $x_t=\bar g(t)^2$ in canonical units. Row 2035 fixes $u_t=4/x_t$ before taking $K$ large and uses $d$ as a trial decrement. Neither definition gives a measurement, a boundary condition for a coupling measurement, or a block map that returns $\bar g(t)$ from $b_K$ on that cube. Row 2045, U1, proposes a background boundary response in a different scheme. It labels the matching as a conjecture. The release's $X_j$ is a large-torus Hessian coefficient of the blocked log density relative to its value at the identity. Its `CouplingTie` bounds a two-smear Ursell value on sufficiently large tori at passage, using tents at the scale of the threshold. The four-box test below sums action covariances over all separations. The hard-constraint account takes a coefficient of the localized regular part after Bałaban's block step. Equality of their bare Wilson actions fixes the normalization only at step zero. [Row 2032, (6)](gap-step1-cub-astra62.md#what-a-cutoff-uniform-step-would-need) · [Row 2035, source estimate](gap-cub6-astra62.md#a-source-estimate-sufficient-for-6) · [Row 2045, U1](gap-crux-sketch-astra62.md) · [Readout, row 1454](prior/sa-ym4-lean-a1-opus.md) · [Block maps, row 1456](prior/sa-ym4-lean-flow-vs-ca-opus.md) · [Coupling tie, corrected in row 1453](sa-ym4-lean-trajectory-check-astra62.md)

Fix one set of release witnesses, one admitted $s=2L^m$ and $q=L^i\ge256$. For $t=s,qs$ let $n=tL^K$. Use $M_a=2L^{6K+r_K}$ where $r_K$ is the least nonnegative integer with $L^{r_K}\ge1+b_K$. The subscript distinguishes this auxiliary side from the calibration index $M$. On the four *periodic Wilson cubes* put
$$
 \mathcal D f=f(Ln)-f(n)-(n/M_a)^4[f(LM_a)-f(M_a)],\quad
 G_{K,t}(z)=\mathcal D V(b_K+z),\quad
 V_b(B)=\operatorname{Var}_{b,B}(A_b).
$$
Here $A_b$ is the sum of $1-\tfrac12\operatorname{Re}\operatorname{Tr}U_p$ over geometric plaquettes, and $F_B(b)=\log\int e^{-BA_b}\,dU$ with product Haar probability. The operator $\mathcal D$ acts on $b$ at fixed inverse coupling. The printed lock calls for two fixed $u_s,u_{qs}$, chosen independently of $K$, in $[u_{\rm w},u_{\max}]\subset(0,\infty)$, with $u_s\le2u_{qs}$. The same two constants enter the pressure test (P), the action-sublevel test (A), the susceptibility test (S) and the pressure increment (6) of the earlier rows. The hypothesis requires one $K_1$ for both comparisons and every $K\ge K_1$, on the original $b_K$. At the (S) link the *additional* Wilson estimate is
$$
 \|G_{K,t}+p_{u_t}\|_w\le a(u_t)/8.                                 \tag{8}
$$
The direct comparison requires $u_t>0$. If it is obtained by substituting the fixed-cube response of row 2035, use the stronger floor $u_t\ge u_*(d,h)>d$ of check 2057 for that reference cube $h$. When $h$ is chosen independently of $h_b$, this is a fixed lower threshold. If the two cubes must coincide, $u_*(d,h_b)$ changes with the chosen block side. Taking $r$ large does not by itself prove that threshold. The action laws in (P) and (A) and their common value $b_K$ also stay fixed by the definitions. [Check 2057, §§1.1, 1.3, 1.5, 4.1](gap-weakchain-check-opus.md)

**PROVED, precision of a fixed pole.** For $u,v>0$ the two positive poles are ordered pointwise. Thus
$$
 \|p_u-p_v\|_w=|a(u)-a(v)|.
$$
For instance $\int_0^\infty z/(u+z)^3\,dz=1/(2u)$ by writing $z=(z+u)-u$. If the same Wilson response passes (8) with both $u$ and $v$, the triangle inequality gives $|a(u)-a(v)|\le(a(u)+a(v))/8$. Hence $\max(u,v)/\min(u,v)\le9/7$. This directly tests a scheme-independent reading of the proposed lock. Apply (5)–(7) with large $r$ and with $2r$ on the same two original boxes. On the larger box the two fixed release comparison parameters are $dr$ and $2dr$. Both have the all-cutoff flow control. Their ratio is two. The same Wilson response cannot pass (8) with both. This proves that scalar locking on an unspecified block mesh cannot select the physical pole. Whether either pole passes for Wilson remains open.

More generally, suppose an independent measurement supplies a running box parameter $U\in[l,h']$ on the full cutoff tail. If it gives a bound $\|G+p_U\|_w\le\epsilon a(U)$ with $0\le\epsilon\le1/8$, then changing to a fixed $u$ costs at most
$$
 \frac{\|G+p_u\|_w}{a(u)}\le\epsilon\frac{u}{U}
                                  +\left|\frac{u}{U}-1\right| .
$$
The right side is at most $1/8$ for every $U\in[l,h']$ exactly when
$$
 \frac{(1-1/8)h'}{1-\epsilon}\le u\le
 \frac{(1+1/8)l}{1+\epsilon}.                                       \tag{9}
$$
This follows by bounding both linear functions of $u/U$ in $|u/U-1|$. For a moving-pole error of $1/16$, (9) has a solution precisely when $h'/l\le135/119$. With zero error the threshold is $9/7$. Impose (9) at each side together with $u_s\le2u_{qs}$ and the chosen weak floor. A compact interval of unspecified width alone gives no such fixed-centre guarantee. For the two-tent measurement above, $w/U^{\rm tent}_{t,K}\to1$ as the chosen threshold increases, uniformly on its admitted tail and over both sides. Thus $u_s=u_{qs}=w$ passes the triangle bound with a sufficiently large fixed $w$ if the Wilson response admits that measured pole with relative error at most $1/16$. That last comparison remains open.

**PROVED, a uniform cubic step from a moving-pole estimate.** One can instead use moving $U_{t,K}$ in (8) if that estimate is proved for them. Suppose $u_{\rm w}\le U_{t,K}\le u_{\max}<\infty$ and $U_{s,K}\le2U_{qs,K}$ at every late cutoff. In row 2035 the two endpoint errors are independent of $U$. They are $|D_\infty|=o(1)$ and at most $24(L^3+1)b_K n^4/M_a=o(1)$. Make both at most $a(u_{\max})/16$ on the two sides. Then (8) with the moving parameters gives the quarter bound at each side with $f_K=p(b_K)$, the infinite-volume log partition function per site. For $\Phi_K(t)=q^4F_{b_K}(tL^K)-F_{b_K}(qtL^K)$, row 2032's subtraction gives
$$
 \Phi_K(Ls)-\Phi_K(s)\le
 -a(u_{\max})(3q^4/4-5/2)<0 .
$$
Indeed the smaller-side increment is at most $-3a(U_{s,K})/4$ after bulk subtraction and the larger-side one is at least $-5a(U_{qs,K})/4$. Their weights are $q^4$ and $-1$, and $a(U_{qs,K})\le2a(U_{s,K})$. Thus the final cubic step can use compact moving parameters with a uniform Wilson estimate. Equations (8)–(9) specify what it takes to use the *printed fixed* parameters. [Endpoint bounds, row 2035](gap-cub6-astra62.md#a-source-estimate-sufficient-for-6) · [Cubic subtraction, rows 2032/2034](gap-step1-cub-check-opus.md)

The constants in the implications (P) to (A) to (8) also allow $u\in[l,h']$, $0<l\le h'<\infty$. In row 2049's upper-tail bound (1), replace $a$ by $a(l)$ and $e^{-uT/2}$ by $e^{-lT/2}$. The bound tends to zero uniformly, so one tail cutoff pays $a(h')/16$. At each fixed cutoff let $\mu$ be the eight-copy action law. On $0<v<E<1/h'$ the positive comparison density $g_u(v)=v/[2(1+\log(1/(uv)))^{3/2}]$ is at least $g_l(v)$. Row 2049's (4) bounds the signed part by $C_K\mu([0,E])E^2/\log^2(1/E)$. The positive convolution with $(3d/2)v^2e^{-uv}$ costs at most $(d/2)E^3\mu([0,E])$. Meanwhile $J_l(E)=(\mu*g_l)([0,E])\ge c_{K,l}\mu([0,E])E^2/\log^{3/2}(1/E)$. Choose one $E_-$ so the first two bounds sum to at most $a(h')J_l(E)/16$ for $0<E\le E_-$. In row 2054 one may now use $J_l(E_-)>0$, the smallest amplitude $a(h')$ in the tolerance, and the largest $a(l)$ in the total-variation bound. The two comparison densities have upper masses $3d/l^3$ and $1/(4l^2)$. The first mass comes from integrating the exponential, the second from $g_u(v)\le v/2$ on $(0,1/u)$. These choices work across the interval in the pressure-grid proof at fixed $K,t$. The grid size and its mesh can still depend on $K,t$, as allowed in (P). The pressure inequalities on that grid remain hypotheses. [Row 2049, energy cuts](gap-suscept-astra62.md#L114-L128) · [Lower cut](gap-suscept-astra62.md#L287-L303) · [Row 2054, grid choices](gap-actionA-astra62.md#L121-L145)

## Testing the missing identification

**PROVED, a scalar matching condition.** Suppose a box scheme specifies an inverse coupling $U^{\rm box}_{t,K}$ by a Wilson observable at $b_K$. A sufficient *scalar* input is a comparison
$$
 |U^{\rm box}_{t,K}-X_{j_t}(b_K)|\le E_t\quad(t=s,qs)
$$
on the whole tail at the fixed stops of (5). It need not estimate a four-box variance. Put $l=\min_t(H+\lambda r_t-c_r-E_t)$. If $l\ge\max(u_{\rm w},2Bi+E_s+E_{qs})$, the measured values lie between $l$ and $W+2B(r+i)+\max_t E_t$. Also $U^{\rm box}_{s,K}-U^{\rm box}_{qs,K}\le2Bi+E_s+E_{qs}\le U^{\rm box}_{qs,K}$. These inequalities prove the compact moving lock and the ratio for that scheme. Check both errors at the chosen $h_b$. Bounds depending arbitrarily on $h_b$ cannot be treated as fixed while increasing $r$.

**PROVED, exact scalar test for the pressure increment.** Use the bulk pressure $p(b_K)$ furnished by row 2035. For either side the pressure difference defines a number on the original bare action,
$$
 B_{K,t}^{\rm box}=p(b_K)(L^4-1)(tL^K)^4-
                   [F_{b_K}(LtL^K)-F_{b_K}(tL^K)].
$$
Row 2032's pressure increment at this bulk is exactly $|B_{K,t}^{\rm box}-a(u_t)|\le a(u_t)/4$. More generally, for readings $b_{K,t}^*$, tolerance $0\le\tau<1$, and common tail $K\ge K_1$, put
$$
 I_t(\tau)=\left[\frac{\sup_{K\ge K_1} b_{K,t}^*}{1+\tau},
                  \frac{\inf_{K\ge K_1} b_{K,t}^*}{1-\tau}\right]
               \cap[a(u_{\max}),a(u_{\rm w})].
$$
One fixed pair of weak parameters passes the scalar test and its two-box ratio **if and only if** both intervals are nonempty and $\min I_{qs}(\tau)\le2\max I_s(\tau)$. Indeed $|b^*-a|\le\tau a$ is exactly $b^*/(1+\tau)\le a\le b^*/(1-\tau)$, and $u_s\le2u_{qs}$ is $a_{qs}\le2a_s$. Use $b^*=B^{\rm box}$ and $\tau=1/4$ for the cubic consumer. This is an operational formulation of its fixed-parameter requirement at the stated bulk.

There is a sharper necessary test for the susceptibility input (8). Put $D_{K,t}(B)=\mathcal D F_B$ and $A_{K,t}=D_{K,t}(\infty)-D_{K,t}(b_K)$ with the limit at fixed $K$. Row 2035's integration by parts gives $A_{K,t}=-\lim_{T\to\infty}\int_0^T zG_{K,t}(z)\,dz$. Thus (8) implies the same interval test with $b^*=A$ and $\tau=1/8$. It only tests the signed integral. Equation (8) bounds its absolute error before integration. Neither test has been evaluated on the whole Wilson tail. [Row 2035, bulk and source endpoints](gap-cub6-astra62.md#a-source-estimate-sufficient-for-6)

**PROVED, a check on importing a different coupling law.** Even exact tuning in one scalar scheme and two-sided one-loop drift in a second scheme do not imply a compact band in the second. Fix $H,d,\alpha>0$. Take $b_K=H+dK$ and $X_j=b_K-dj$, so $X_K=H$. On the *same* starting value let another autonomous step subtract $d$ in the coordinate $F(v)=v+\alpha\log(v/H)$, that is, $Y_0=b_K$ and $F(Y_{j+1})=F(Y_j)-d$. The increasing function $F$ maps $(0,\infty)$ onto the real line. Through $K$ all $Y_j\ge H$ since
$$
 F(Y_K)=H+\alpha\log(b_K/H)\ge F(H).
$$
The mean value theorem gives $d/(1+\alpha/H)\le Y_j-Y_{j+1}\le d$, with decrement tending to $d$ at large $Y_j$. In fact the decrement is $d-\alpha d/Y_j+O(Y_j^{-2})$. For a drop $w\le d$ use $d=w+\alpha\int_0^w(Y_j-v)^{-1}dv$ and bound the difference of the integral from $w/Y_j$ by $d^2/[2Y_j(Y_j-d)]$ for $Y_j>d$. At $K$, the last display and $Y_K\ge H$ give $Y_K\le H+\alpha\log(b_K/H)$. Substituting this upper bound back into $Y_K=H+\alpha\log(b_K/H)-\alpha\log(Y_K/H)$ gives
$$
 Y_K=\alpha\log K+O(1+\log\log K).
$$
This is an actual drift in the scalar example. Both flows have the same bare input and leading decrement. The different second terms cause the drift. It is a counterexample to importing the scalar conclusion on that evidence. It makes no assertion of drift for either of the two Wilson constructions.

## Summary

**PROVED from the cited release results.** At every late cutoff, the same bare action gives a compact weak interval and the two-box ratio for the release scalar and for the specified tent measurement on both Wilson boxes. A fixed covariance level also defines a measurable reference length between fixed positive multiples of $L^K$ in lattice units. Equations (6)–(7) give fixed poles for the release scalar on the full positive bare shift. Equation (3) bounds the retuning of each rescaled box. Equation (4) gives the table sum needed for a specified two-loop subtraction.

**PROVED conditional on the account.** With CA-II's finite-torus two-point bounds and their stated antecedents, the account first-passage index differs from the release cutoff by $O(1)$ on the same inputs. Equation (C) transfers its weak running window to the release trajectory and gives a compact window for fixed-fraction local probes on admitted boxes.

**ARGUED.** The remaining issue in M2a is the definition and matching of the physical box coupling. The release tunes one smeared covariance and also bounds the different pair of tents. The weak chain specifies its coupling by its role in the Wilson response. Its cited rows supply neither a separate finite-box readout with a bound such as (5), nor the estimate (8) that would validate trial poles directly. The $9/7$ test shows quantitatively why a change of block scale can matter to this distinction. **GUESSED.** A fixed weak-box prescription on the calibrated Wilson law satisfies the required bounds. The lock for the chain's specified pressure and susceptibility, its failure, and a nonzero drift of that coupling each remain unproved.

The new arguments are by hand. They use the displayed analytic inequalities and ordinary real arithmetic. There was no numerical run or new kernel proof. The release is cited at `3932084a9b82` through the local Lean consumers and the named source readings. This note grants no scientific status.

RESULT: The release running coupling and a measured two-tent coupling on both Wilson boxes satisfy the compact weak lock and ratio at every late cutoff. Under the account's finite-torus two-point hypotheses, its first passage differs from the release cutoff by O(1). M2a for the coupling in rows 2032–2054 remains open at its identification with a Wilson measurement. No physical drift or failure is proved.
