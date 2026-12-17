# LS41. A test on one fixed surviving Wilson signal, with typical acceptance

17 December 2026 UTC. Lead41 with signalcheck41, explicitly selected OpenAI GPT-6.3 Astra at max. Same family, no independent or formal verification. The Wilson application uses [QC41](curl41.md) and its stated hypotheses, including the earlier local estimates. The finite inequality in §1 uses none of those estimates.

The test uses translates of **the given word** at its original physical scale. No rate of convergence of its cutoff correlation at growing time is needed. On the indicated adverse trajectories it discriminates typical pairs of histories from independent ones, even if the word has arbitrarily little weight in any particular low band. The spacing and the threshold may be searched simultaneously without paying for independent paths at each trial.

## 1. Finite bound including a possible extra vacuum

Take ordinary four-dimensional isotropic pure Wilson SU(2) with probability Haar, weight proportional to $\exp[-\beta\sum_p(1-\operatorname{Re}U_p)]$, half trace. Use the even spatial side $n$ and infinite time first at each cutoff. Let $R$ be the actual Perron-normalized stationary transfer, $H=-a^{-1}\log R$, $\pi$ its slice law. Take a centered real gauge-invariant future cylinder $F$, $|F|\le1$, contained in a spacetime cube of side $h$ in lattice units, lifted without wrapping and with $h\ll n$. Its prediction on the time cut is $g$. Use a reflected copy before time zero, a forward copy after $u$ steps, $u\ge1$. For each pair draw two conditionally independent signs of means half the corresponding readings, with separate coins for every placement. Thus
$$
      \mu=\mathbb E[\sigma_i\tau_i]=\langle g,R^u g\rangle/4\ge0 .
$$
Fix $N$ spatial translates with separation at least $8Dh$ in periodic maximum norm, $D\ge 4$. Let $P$ be the law of both strings on one path, $Q$ the product of their **actual** marginal laws. For either one-site sign, let $B_i$ be its conditional mean given all raw links avoiding a concentric cube of side $Dh$, using the corresponding reflected or forward support. Take $v$ to bound $\mathbb E B_i^2$ on both sides. Set
$$
 p_i=\mathbb E[\sigma_i\mid \sigma_{<i}],\qquad
 r_i=\mathbb E_P[\tau_i\mid \sigma_{<i},\tau_{<i}],\qquad
 S=N^{-1}\sum_i(\sigma_i-p_i)\tau_i
$$
in one fixed public order. Then, in natural logs,
$$
 \mu\le v+\sqrt{8 I/N},\qquad I=D_{\rm KL}(P\Vert Q)
              \le\log Z_{2u}^0,\qquad Z_{2u}^0=\operatorname{Tr}_{0}R^{2u}.
                                                                    \tag{1}
$$
Indeed each predictor is a projection of the corresponding $B_i$ by the tower property with independent coins. The preceding supports are spatially exterior regardless of $u$. Thus $\mathbb E_P p_i\tau_i=\mathbb E_P p_i r_i\le v$ by Cauchy. Under $Q$ condition on the entire second string and expose the first in order. The summands have conditional mean zero and magnitude at most two. Integrating the tilted variance twice gives
$\mathbb E_Q e^{tNS}\le e^{2Nt^2}$.
Jensen on the likelihood gives $I\ge N(\mu-v)_+^2/8$. The upper bound is [HI39](heat39.md)'s endpoint argument. The two channels use only contractible gauge-invariant readings, hence descend to the gauge and flat-sign quotient since the flat signs on each lifted box are local gauge changes. The neutral cut density $K_u^0$ relative to independent stationary orbit slices has squared integral $Z_{2u}^0$. The two conditional channels are independent given the two slices, and are the same under both endpoint laws. Use data processing and Jensen.

**A different sufficient estimate.** Suppose on one matched sequence $a\downarrow0$, $L=na\to\infty$, $2au\sim C_*\log L$, $C_*>0$, this test on each of a total family of bounded centered words of bounded physical support admits
$$
 D\asymp L^\xi,\quad 0<\xi<1,\quad
 N\gtrsim (L/D)^3,\quad
 v\le L^{-\theta\xi+o(1)},\quad I\le L^{\delta+o(1)},
 \quad\theta>0,\quad 0\le\delta<3(1-\xi).
$$
Use the same exponents for every member, rescaling each once by a fixed constant. Then (1) excludes all limiting spectrum on the closed span below
$$
           \frac{\min(2\theta\xi,\,3-3\xi-\delta)}{C_*}.           \tag{2}
$$
For a smaller energy $E$, the cutoff mass in $[0,E]$ is at most $4 e^{auE}\mu=o(1)$. Positive-time Gram matching passes compact spectral tests by polynomial approximation in $e^{-H}$ with zero constant. This includes energy **zero** on these centered readings, since no time or space difference was taken. If the estimates hold at $\xi=(3-\delta)/(3+2\theta)$ the edge is $2\theta(3-\delta)/((3+2\theta)C_*)$. Any such edge on the whole vacuum complement bounds every return ratio over increment $s>0$ after every limiting wait by $e^{-s\,\mathrm{edge}}$. One may replace the information premise by the same log-heat bound. This tests the full complement only with the stated totality and nontrivial matched construction. A shared static bit can cost one bit of heat but makes $v$ of order one if observed at all sites. An invisible extra coordinate defeats totality.

## 2. The actual exterior cost on the QC41 trajectories

Put $a=1/m$, $L=n/m=m^{\ell+o(1)}$ with $0<\ell<\infty$, and
$$
                 m^{40/37+\delta_0}\le\lambda=\sqrt\beta\le m^9
                    \qquad (\delta_0>0).                          \tag{3}
$$
Keep the hypotheses of QC41. First we record a uniform form of the comparison it uses. At any admissible outer chart side $M$ with $M^{40/37+\delta_1}\le\lambda\le M^{10}$ for fixed $\delta_1>0$, $n/M\to\infty$, and central side $l\le cM$ for sufficiently small absolute $c$, the mean total variation from the symmetric reference on all the central chart coordinates is bounded by
$$
                C(l/M+M^{-.07}).                                 \tag{4}
$$
This is averaged over the original exterior of the chart cube, as in [RL40 (2)](relative40.md). In particular the original central raw links have at most twice this bound against their own marginal, given the exterior, by orbit projection, Haar restoration and the triangle inequality.

Here are the uniformity details. The moments in QC41 (5) and SH40 (13) are at scale $M$ itself, with no interior scale in their proofs. For the first-norm tree estimate one can use [CR41 §4](cr41.md) at $M$ with any fixed strict power slack, with spatial periods divided by $M$ diverging. In [SH40 §§5–6](shield40.md), [OA40 §5](annulus40.md) and RL40 §1 use the QC41 cutoffs. Thirty contractions give bounded expected $B(W,J^+)$ since $M^2(CM^{-.07})^{30}=o(1)$. One further step gives expected energy error $O(M^{-.07}+M^2/\lambda^2)$, with the restoration errors decreasing faster than any power. The harmonic part costs $Cl/M$ in SH40 (20). In the **last** translation keep the local action estimate at side $8l$ but split the determinant at a fixed small fraction of $M$, inside $J^-$. For unit energy variations supported in side $4l$, $\|v'\|_2\le Cl$ by SH40 (4). The near term costs $Cl M\lambda^{-2} B(W',J^-)$ by SH40 (11). The far term by OA40 (2) costs $C(l/M)\lambda^{-2}\|W'\|_{2,Q_{\rm box}}$. The translated discrepancy is $(1-\chi)W'$, so these determinant estimates use the old pair and hold before taking the conditional square root. Their average is $O(lM/\lambda^2)$. No constant depending on the moving ratio $M/l$ is left. The chart failures have the same negligible cost since the translated field stays inside three times the inner cutoff on success. This proves (4), also for finite exterior windows first and then for the full Perron exterior by conditional approximation.

Choose $0<\kappa<1$ such that $(1+\ell\kappa)(40/37)<40/37+\delta_0$, put $A=L^\kappa$ and take $M\asymp m A$ dyadic. The required upper power holds too. Use $h\asymp m$ and $D=o(A)$, with fixed factors in the margins as needed. Then
$$
              v\le C D^{-4}+C(D/A+M^{-.07}).                      \tag{5}
$$
Indeed $B_i$ is a bounded gauge-invariant reading of a **collar** around the side-$Dh$ cube. Integrate all links not in the exterior by their Wilson conditional density. Plaquettes touching those links can read exterior links only in a fixed-width collar. This identity holds at finite periods by the action, and passes to the cylinder on every finite exterior window containing the collar, then by conditional convergence. The mean can be chosen gauge invariant by change of variables. The auxiliary coins were already integrated. Thus (4) applies to the union of the original reading and the collar with error $e=O(D/A+M^{-.07})$. In the symmetric reference, use RL40 (3) and §3 with interior side $h$ and observed collar outside a concentric side comparable with $Dh$. The Hilbert–Schmidt cost is $O(D^{-1})$. For $x=\mathbb E B_i^2=\mathbb E\sigma_i B_i$ the transferred estimate reads
$$
                x\le C(D^{-2}+M^{-.07})\sqrt{x+Ce}+Ce .
$$
Use the bounded coin mean as the first test. Both true means are zero. Solving gives (5). Using the same comparison with a chart ending **before** the collar would not justify this argument.

## 3. Typical likelihood for the original word

Let $u=O(m\log L)$, $\mu>0$ and $\log(1/\mu)=o(\log L)$. This includes $2au\sim C_*\log L$ for **each** real centered word of positive limiting reflected norm in QC41, along its compatible subsequence. Indeed any fixed band $(0,E)$ has limiting positive mass. Test on a compact subinterval, obtaining $\mu\ge c_E e^{-auE}$ eventually, then let $E\downarrow0$. No uniform lower weight in the word or matching at times growing like $\log L$ is assumed.

Use $D\asymp C_0\mu^{-1/4}$ with a sufficiently large fixed $C_0$ and pack $N\asymp(L/D)^3$ locations. Then
$$
     P(S\ge\mu/2)\to1,\qquad Q(S\ge\mu/2)\le e^{-N\mu^2/32}.
                                                                    \tag{6}
$$
In particular the exponent is at least $cL^3\mu^{11/4}$, hence $L^{3-o(1)}$. These are the two strings of the **same** original fixed-scale reading, even when its low weight becomes visible only very late.

To prove the true probability, any bounded readings at the sites in side $O(m(D+\log L))$ boxes have pairwise covariance at most $C((D+\log L)/A+M^{-.07})$ when separated by a sufficiently large multiple of $M$, by (4). This applies also to products of the two signs and to $B_i^2$, at their respective locations. In any subset of at least $N/(2K)$ indices, the variance of their average is at most
$$
 \varepsilon_K=C\left((D+\log L)/A+M^{-.07}+K(A/L)^3\right),          \tag{7}
$$
since at most $C(A/D)^3$ positions can be near each site. For $K=\lceil\mu^{-2}\log L\rceil$, (7) is smaller than every fixed power of $\mu$ times $o(1)$. Thus the raw pair average is $\mu+o_P(\mu)$.

**Time location of the cylinder.** Estimate (7) as displayed uses a patch within $O(m\log L)$ of its cut, as for the fixed buffered words above. For a future cylinder shifted farther from the cut there is an additional step, pointed out by sparsecheck41. Apply (4) first at dyadic $M'\asymp m\sqrt A$, still within its power window. If the two patch centers are separated by at least $2M'$ the other patch is exterior and centering gives $\mu\le C(m/M'+(M')^{-.07})$. This is polynomially small in $L$, impossible under the hypothesis on $\mu$ for all sufficiently large indices. Thus the product is contained in a box of side $O(M')$. In (7) use $D/A+A^{-1/2}$ in place of $(D+\log L)/A$ for this case. All error comparisons used below persist. The same correction in [SP41](sparse41.md) uses $D^2/A+A^{-1/2}$.

For either corresponding preceding filtration $\mathcal F_{i-1}$ let $Y_i=B_i^2-\mathbb E B_i^2$. Then
$$
  \left\|N^{-1}\sum_i\mathbb E[Y_i\mid\mathcal F_{i-1}]\right\|_1
                        \le C(\sqrt{\varepsilon_K}+K^{-1/2}).       \tag{8}
$$
Indeed test against any $|V|\le1$, put $H_i=\mathbb E[V\mid\mathcal F_i]$, and split the order into $K$ almost equal blocks. Freeze $H_{i-1}$ at each block start. The frozen terms cost at most $\sqrt{\varepsilon_K}$ by (7). The mean squared difference from the frozen martingale is at most $2/K$ by orthogonality of increments, since each block has weight at most $2/K$. Cauchy proves (8). No adaptedness of the collar readings is used.

By conditional Jensen, $p_i^2$ and $r_i^2$ are bounded by the projections of the corresponding collar squares, the first onto preceding left signs, the second onto preceding pairs. Their averages are therefore at most $CD^{-4}+o_P(\mu)$ by (5),(8). In the joint order the average of $p_i(\tau_i-r_i)$ is $O_P(N^{-1/2})$. Thus the subtracted average $N^{-1}\sum p_i\tau_i$ costs at most $CD^{-4}+o_P(\mu)$ in magnitude by Cauchy. Take $C_0$ sufficiently large. This gives (6) with the exponential bound from §1. With fixed $C_0$ this proves a one-sided threshold, without claiming $S/\mu\to1$.

By restricting to the region where the likelihood is small, (6) yields, with probability tending to one under the respective true laws,
$$
 \log(dP/dQ)\ge cL^3\mu^{11/4},\qquad
 \log K_u^0\ge cL^3\mu^{11/4}.                                    \tag{9}
$$
For example true mass with the event in (6) and endpoint log density below $N\mu^2/64$ is at most $e^{-N\mu^2/64}$ by applying the common channels on that region. For (1) the same order follows directly from (5).

**One test without knowing the overlap.** Start with a regular mesh of spacing a fixed multiple of $h$, trimmed to half the torus, and use dyadic submeshes of spacings $8\cdot2^j h$ for $j\ge0$. Use each submesh's own true left predictors. For $t_k=2^{-k}$, $k\ge0$, sum
$$
        2^{-j-k-2}\exp(t_k N_j S_j-2N_j t_k^2)
$$
over $j,k\le\lceil 3\log_2 L\rceil$ with nonempty meshes. Its expectation under the product of true full-string marginals is at most one, with no independence between submeshes. Under the true pair law its log is at least $cL^3\mu^{11/4}$ with high probability by the term with $2^j\asymp C_0\mu^{-1/4}$ and $\mu/32\le t_k\le\mu/16$. This is an exact probability-law test. Computing one marginal predictor by rejection of fresh whole histories at a prescribed prefix of length $i-1$ costs between $(4/3)^{i-1}$ and $4^{i-1}$ independent histories in expectation, even before estimating the conditional mean to high precision. Independent replicas multiply log-likelihood costs in expectation by their count. Reusing one path does not produce such replicas.

## 4. Discrimination and limits

For each $u\asymp m\log L$ an additional **rescaled** comparison takes $m'$ dyadic comparable with $u$ and $L'=n/m'$. Under (3) with strict slack, QC41 applies also at $m'$ with some smaller slack. Take its bounded rotation-averaged magnetic character with a nonzero second degree, as in LC40 §6. Its centered vacuum return at the bounded rescaled gap stays uniformly positive by the fixed-time Gaussian limit and monotonicity. Thus (6)–(9) at that scale give a typical endpoint lower bound $c(L/\log L)^3$, independent of whether a separately supplied word survived. This order was already available for selected packets in [BC40](contrast40.md) in a narrower window. The fixed-word result in §3 is different.

On a true matched gap $\Delta>0$, a unit bounded probe has **limiting** return at most $e^{-\Delta T}$, while a centered massless control with positive weight in every low positive band violates every common positive threshold. A uniform cutoff version at $C_*\log L/2$ would bound $\mu\le L^{-C_*\Delta/2+o(1)}$. The distinction between these two orders matters. For example a fixed squared overlap $2^{-100}$ on an energy $1/L$ eventually dominates a unit weight at energy one. Replacing that overlap by $e^{-\sqrt{\log L}}$ can leave a gapped limiting probe but still dominate its logarithmic-time cutoff return. No small-overlap estimate on selected readings controls unobserved sectors. The actual Wilson comparison in §3 uses positive **limiting** weight, not the converse.

**Reading and checks.** Reused HI39, BC40, [ET41](et41.md), [SY41](sy41.md), the distinct [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) source records. In the simultaneous comparison one sample persists across scales, and in the Dedekind application a common baseline is paid separately from the fresh increments (ET41 sources). Here the history, spatial origin and law are common while the coins are private. The estimates use only the Wilson conditional law, common color, the stated chart calculations and elementary martingale inequalities. No divisibility, product law on sites or arithmetic height bound enters. See [diagnostic](last41.py) and [output](LAST41.txt). Next test (5) outside the chart by bounding just the predicted collar square of a centered physical mark. A slow hidden sector may fail that test even at negligible heat cost.
