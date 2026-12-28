# UV235. Bounded Wilson readings on one logarithmic trajectory and their ultraviolet spectrum

28 December 2026 UTC. Same-lineage working proof. Use [PN144 §1](wp144a.md)'s November selection and exact history, [RB143i §4](blocking143i.md)'s locality, [GL143i §§1–6](gaussian143i.md)'s normalized tile comparison with PN144's rectangular variant, and the uniform symbol bounds in [MS143i §1](signal143i.md). The positive-time statements use [MT200](match200.md) and [SH229 §§2–3](shell229.md) in the volume-first order of [AP233](pins233.md). The transitive construction and these estimates remain unverified. No phase, gap or empirical premise.

[FO148i](fold148i.md) and [CW148i §4](window148i.md) already give a bounded nonstatic band on suitably chosen runs with the period sent to infinity at fixed mesh. Here a single choice of the delays supplies infinitely many small physical scales, **separated products of all fixed orders** on them and uniform spectral estimates for growing packets. The test uses overlapping fine-link averages. A common ordinary subsequence supplies a nonstatic matched subspace of smeared, finite-radius observables in §3. The limiting products concern a further short-distance limit. They do not identify the physical field at fixed distances.

## 1. Choices on one schedule

Use probability Haar on SU(2), cost $\beta(1-\operatorname{ReTr}U_p/2)$ once per positive face in four dimensions. Write $m_i$ for the inverse spacing at level $i$, $m_0=1$, and $L_p$ for the physical periods. Select one run as below. At each depth $N$ choose **any** cluster value $x_N$ of $\beta(N,p)$ as $p\to\infty$. Compactness at each $N$ and
$$
 x_N/\log m_N\longrightarrow 11/(3\pi^2)
$$
follow from the history band and uniform running with $N\to\infty$. Use any translation-invariant Wilson Gibbs law at $x_N$, including mixtures. For spectral consequences take the unselected stationary spatial limit of AP233 with both spatial half weights, integration of time links and each cylinder's own Perron divisor. In particular $H$ below generates physical time translations on the buffered completion, with $-m_N\log R$ at cutoff. It is unrelated to the heat-bath generator on field configurations.

Let $i=i_j$ be the first occurrence of stage $j$ after the first stage, and use all sufficiently large $j$. The calendar tends to infinity with increments at most one. In level-$i$ lattice units, the support of a conditional reading of a spatial $12$ plaquette after the steps from $N$ down to $i$ has radius at most
$$
 d_j=4(j+8),\qquad
 2+\sum_{h=1}^{N-i}(j+h+6)3^{1-h}\le d_j .
$$
Here each earlier block ratio is at least three. As in PN144, all site tags, conditional bond tags and terminal link noises can be sampled with separate random numbers. Thus the readings at mutually disjoint enlarged boxes have conditionally independent outputs given the fine field. A reading at a given point may average many mutually overlapping paths. The conditional mean is gauge invariant, even in time and covariant under level-$i$ translations, which on fine links are translations by multiples of $r=m_N/m_i$.

At stage $j$ choose an even integer $k_j$, a multiple of $j!$, with $k_j/d_j\ge j$. Write $\ell_j=k_j/m_i$. Below we choose $k_j$ and an integer $R_j\ge1$ using just the data of stage $j$, before specifying delays. Impose
$$
 \widehat\beta_i\ge T_j,\qquad m_i\ge j^2 k_j R_j                         \tag{1}
$$
for thresholds $T_j$ specified below. This gives $\ell_j\to0$. These requests fit the numerical predicate of PN144. Given the sheet, rolls, protection and existing delays, take the pointwise maximum in each later stage $j$ of the old beta entry with $T_j$, and of the old scale entry with $\log(j^2 k_j R_j)$. Payment at $i-1$ gives the inequalities already there for the hatted coefficient and log inverse spacing. Each request is finite at its own stage. No uniform stage bound or increasing bar on a fixed run is used. Deterministic choices from the stage data, such as the first eligible integers, make this a predicate on levels. Take the run with this predicate before extraction. There is no assertion for a previously chosen trajectory.

**Fine-law transfer.** On an auxiliary prescribed torus of side $m_N L_p$ use the history at its own $y=\beta(N,p)$. Its effective coefficient $b$ at level $i$ lies between $\alpha/2$ and $2\alpha$, where $\alpha=\widehat\beta_i$. Its exact normalized output has the GL143i representation at that level. GL143i applies with this stage held fixed as the requested threshold on $\alpha$ increases. Its proof only uses comparability of $b,\alpha$, the displayed regular, forced and path budgets there, and the fixed stage constants. The effective kinetic symbol can vary. In particular no uniform Gaussian approximation as $j$ grows has been imported.

On the auxiliary fine torus keep the internal links of the infinite law at $x_N$ in an open box, using independent Haar wrap links. The entropy relative to the periodic law at $y$, per level-$i$ site, is bounded by
$$
 C\big[(x_N+y)r^4/(m_N L_p)+r^4|x_N-y|\big].                        \tag{2}
$$
Condition on the exterior. The action differences cost $O((x_N+y)(m_NL_p)^3)$ at the seam and $O(|x_N-y|(m_N L_p)^4)$ elsewhere. Comparing both normalizers costs the same again. Use convexity, then data processing under the **same** history kernels at $y$. At fixed $N$ choose one sufficiently late $p_N$ approaching $x_N$ for all $i_j\le N$ and all finite tests below. Both terms can be made arbitrarily small despite the factor $r^4$. In GL143i §5 one first takes the exponential tilt small for a desired tolerance, then makes the entropy per site and tile error small compared to that tilt times the tolerance. Take $m_i L_{p_N}\ge\lceil\log^5\alpha\rceil^2$ and use the tiles of PN144 §3. In spatial and temporal averaging the proportion of tested windows hitting the seam vanishes with $p$ at this fixed $N$. All other windows have identical expectations by fine translation invariance and locality, also for simultaneous readings. This proves the finite-list Gaussian comparison to any requested precision by the choices of $T_j$ and $p_N$. The latter is uniform over the Gibbs laws at $x_N$. No convergence rate of $\beta(N,p)$, no interchange of the two volume orders and no equality with the mesh-first field follows.

## 2. The separated products

For each $i_j\le N$ let $F$ be the fine conditional mean of $X=\exp(-b|\operatorname{Im}U_{12}|^2)$ at level $i_j$ in the auxiliary history just fixed. Use this local function on the actual infinite law at $x_N$. Normalize by **its own** separated return
$$
 s^2=\operatorname{Cov}(F,\tau_{k_j r e_0}F),\qquad
 Y=(E F-F)/s .
$$
The sign is chosen for a positive square in the limit. For sufficiently large $j$ the estimates below give $s>0$ and $\|Y\|_\infty\le B_j=C k_j^4(1+2/a_j)^{5/2}$ with absolute $C$, where $a_j>0$ is the direct quadratic coefficient at stage $j$. In particular the bound is uniform in $N\ge i_j$ but grows with $j$.

For every fixed list of distinct rational points $z_h\in\mathbb Q^4$, evaluate $Y$ at $k_j r z_h$ in fine links for sufficiently large $j$. Take any common free ultralimit in $N$ at each fixed $j$, then $j\to\infty$. The product expectation tends to the Wick pairing of
$$
             \prod_h \frac{\pi^2}{\sqrt6}
                     \sum_{a=1}^3 :\!B_a(z_h)^2\!: ,
 \quad
 E[B_a(z) B_c(w)] = \delta_{ac} W(z-w),\qquad
 W(z)=-\frac{\partial_1^2+\partial_2^2}{4\pi^2}|z|^{-2}.            \tag{3}
$$
This means sum over cross-site pairings only. There is no assignment to coincident points. In particular the normalized temporal two-point value is $t^{-8}$, and the three-point value on distinct collinear times is $24\,6^{-3/2}\prod_{h<l}|t_h-t_l|^{-4}$. A quadratic Gaussian observable already gives a nonzero third moment.

Here are details of uniformity and normalization. For a fixed stage let $v$ be the one-color Gaussian variance and let $C$ be the zero-diagonal matrix of cross-site one-color covariances from GL143i (5) at offsets $k z_h$. Write $D=1+2v\le 1+2/a_j$. As $k$ increases through the multiples needed for this list, $k^4 C_{hl}\to W(z_h-z_l)$ off the diagonal uniformly over the allowed symbols. This is MS143i (2)'s Fourier argument in an arbitrary fixed direction. The multiplier's leading part is $(p_1^2+p_2^2)/|p|^2$ and the remainder on a rescaled annulus of radius $\rho$ is $O_j(\rho)$ through six derivatives. Sum $C_j\rho^5\min(1,(k|z_h-z_l|\rho)^{-6})$ dyadically. The high-frequency cutoff on the leading homogeneous distribution costs $O_j(k^{-6})$ by integrating six derivatives away from zero.

For Gaussian readings the mean is $\mu=D^{-3/2}$. For $n$ distinct sites the expectation of $\prod_h k^4D^{5/2}(\mu-X_h)$ equals
$$
 k^{4n}D^n\sum_{A\subset[n]}(-1)^{|A|}
                       \det(I+2C_A/D)^{-3/2}.                     \tag{4}
$$
In the expansion about zero of $\det(I-2C\,\mathrm{diag}(t_h))^{-3/2}$ the coefficient of $\prod_h t_h$ is the pairing of the unnormalized sums of squares with covariance $C$. This follows from the Gaussian generating function first on positive definite matrices and then by polynomial identity in the covariance entries. Zero diagonal deletes all self-pairs. In (4) set the active $t_h=-1/D$ and the others zero. Inclusion-exclusion leaves only monomials using every site. Degree $n$ has positive sign after both sign factors and gives exactly the pairing at covariance $k^4C$. Higher degrees after scaling are $O_{j,n,z}(k^{-4})$, by uniform analyticity on a fixed ball in $C/D$ and $D\ge1$. Disjointness gives the product identity for the fine conditional means. Apply (2) at each fixed $k=k_j$, paying the full scaling factor per site. The same estimates for sublists replace $\mu$ by $EF$. At unit temporal separation this gives $k_j^8D^5s^2$ arbitrarily close to $6/\pi^4$. It yields $B_j$ and (3) by division.

To make all these choices simultaneous, enumerate the rational lists, imposing error $1/j$ on the first $j$ at stage $j$ and requiring divisibility by every denominator used. Include the finite extra tests below. First choose offsets, then $k_j$ for disjointness and the symbol and determinant estimates, then $T_j$ for the scaled GL143i tolerances, then the run. One can take a slack factor of two in every tolerance. At each fixed $j$ the marks and all finite products are bounded raw families, so the corresponding positive-time reflected products belong to the buffered space whenever placed a positive distance from the plane. For the tangent limit (3), fixed distinct positive-time points and their reflected copies have this property for large $j$. Only the separated Gram functions are asserted.

## 3. Spectral windows and the physical heat

Use $d=j^6$, $\epsilon=16^{-d}$, $p=j^3$ and spatial centers $R_j\{0,\ldots,j-1\}^3$ in the units of (3). Put the $p$ marks at these centers and time $1/2$ in the same units. Their physical span fits inside a box of side $O(1/j)$ by (1). Take $R_j$ so large that the cross two-point limits from (3) between distinct centers at time separations $1,\ldots,d+1$ are at most $\epsilon/(4p)$, possible by $|W(z)|\le C|z|^{-4}$. Include all the pairs at those offsets and all diagonal lags with tolerance $\epsilon/(4p)$ in §2. For $V_j$ sending the coordinate vectors to the $p$ reflected states in the same completion, this gives
$$
 \|V_j^* e^{-h\ell_j H} V_j-(1+h)^{-8}I_p\|\le\epsilon ,
                      \qquad h=0,\ldots,d .                        \tag{5}
$$
Indeed the matrix norm costs at most $p$ times the entry error. The time placement leaves a buffer since $d_j/k_j\le1/j$. Every listed distance is an exact integer multiple of the fine mesh. The same conclusion holds on all sufficiently large stationary cylinders at each fixed $N\ge i_j$, using their own means and denominators. Otherwise take a subsequential local limit, a translation-invariant Gibbs law, contradicting the spare tolerance above. At fixed $N$ bounded measurable local readings pass by total variation on finite sets. Conditioning on the incident links gives uniformly bounded and equicontinuous local densities at that fixed finite coupling, so weak convergence of the marginals suffices.

Let $\gamma(dt)=t^7 e^{-t}\,dt/7!$ on $[0,\infty)$. For **every interval**, with either convention on endpoints,
$$
 \big\|V_j^*\mathbf1_I(\ell_j H)V_j-\gamma(I)I_p\big\|
                    \le C j^{-3}.                                 \tag{6}
$$
To prove this, take any unit coefficient vector. The spectral measure of $x=e^{-\ell_j H}$ on its image has moments through $d$ within $\epsilon$ of those of $x=e^{-t}$ under $\gamma$. Fold $\theta=\arccos(2x-1)$ to the circle with both signs equally likely. The reference density in angle is bounded, since it is proportional to $(-\log x)^7\sqrt{x(1-x)}$. The $q$th cosine discrepancy is at most $6^q\epsilon$. Indeed $T_q(2x-1)$ has its roots in $(0,1)$, so its coefficient absolute sum is $|T_q(-3)|\le(3+\sqrt8)^q$. This includes the constant with bound one. Thicken the target arcs by $d^{-1/2}$ and convolve their indicator with the probability Fejér kernel of degree $d$. The missed mass at any point of the original arcs is $O(d^{-1/2})$ by the kernel bound $C/((d+1)\theta^2)$ away from zero. For the reference measure the enlargement and convolution cost $O(d^{-1/2})$ by its bounded density and the same tail. Comparing the two convolutions costs $O(d6^d\epsilon)$ by the cosine bounds. Apply also to the complement, using (5) at zero. This proves (6) by quadratic forms. It also bounds any individual atom by $O(j^{-3})$. At finite cutoff interpret any transfer-null component at $x=0$.

Thus for every interval of width $1/j$ contained in $[1,2]$ the projected $p$ columns have Gram eigenvalues between $c/j$ and $C/j$ eventually. This is a lower in shrinking **relative** windows at physical energies of order $1/\ell_j$, which diverge. The condition number there is bounded. Across all fixed positive intervals the individual scaled spectral measures tend to $\gamma$. There is no uniform estimate for all raw directions. In particular this approximation cannot settle a fixed physical low-energy window.

Fix one sufficiently large $j$ henceforth. A column uses a mark of raw norm at most $B_j$. Translate it into the AP233 box with its center $\ell_j/2$ from the near face. From (6) on $[1,2]$, positivity after subtracting the entire kernel, and [AP233 (1),(3)](pins233.md) with its growing list removed at fixed $K$, one obtains
$$
               b_K\ge c B_j^{-2}\exp(-2K^2/\ell_j)>0
                            \qquad(K\ge4).                        \tag{7}
$$
The rounding of the lag costs $o(1)$ on this fixed band. No growing wait at cutoff was used to take the limit. Equation (7) proves nontriviality on this particular all-family completion given the named inputs, and at most $2/\ell_j$ for the edge. It gives no positive lower bound for the edge.

On the finite stationary cylinders place the center as above and divide by $B_j$. The three spatial second differences of [GA30](activation30.md) at step $R_j\ell_j m_N$ use 27 columns. Their coefficient squared norm before division is $(3/8)^3$. Hence $c_u\ge c B_j^{-2}\exp(-2u/(m_N\ell_j))$ for all positive integers $u$ by (6) on $[1,2]$. For GA30's $M\ge2$ using an enclosing width of order $R_j\ell_j m_N$, (GA30.2) at $t=u$ gives
$$
        \log\operatorname{Tr} R^{2u}\ge
        c' M B_j^{-4/3}\exp(-4u/(3m_N\ell_j))-6 .                 \tag{8}
$$
The local gauge-invariant marks are flat-neutral on sufficiently large cylinders by moving the cut outside the contractible support. This also permits the neutral trace. The lower can be weak at logarithmic periods. The upper on physical heat remains open. It has no consequence for a heat-bath update trace.

### An ordinary matched subspace at fixed physical distances

Here one can dispense with the ultralimit for a specified subspace. Use the actual volume-first laws above. **One subsequence of depths** supplies all moments of all compactly smeared readings at each fixed stage and their mixed products, with arbitrary finite real physical translations. It also supplies a nonstatic, separable, positive-time translation representation. The states in (5) belong to it. This is a matching for finite-radius observables. The radius is physical and fixed for a given stage.

Indeed write $\rho_j=d_j/m_{i_j}$. For every real compactly supported continuous $f$ take
$$
        Y_{j,N}(f)=m_N^{-4}\sum_{x\in\mathbb Z^4} f(x/m_N)\,\tau_x Y .
$$
Retain any finite product, without imposing spacetime separation. Take a countable uniformly dense list on each compact cube, graded by support and including arbitrary fixed stages in the indicated range. All mixed moments have common convergent subsequences by diagonal extraction and the bound $B_j$ per point. The limiting absolute bound per smeared factor is $B_j\|f\|_1$ by the Riemann sums. Telescoping products extends convergence to every such test. Both translated tests and rounded translations of the reading give the same limits by uniform continuity. Signed coordinate images may be included as separate letters, with reflection acting on both the test and the letter. Translation invariance and the inherited reflection symmetries pass by these same estimates. This uses exact translation of the fine local function even when the center misses the auxiliary coarse grid.

Use products whose test supports lie strictly above $\rho_j$ in time for each respective letter. The full supports then have positive buffers. Reflection positivity and contraction pass to every Gram matrix. The limiting reflected completion embeds isometrically in SH229 for every ultralimit along this subsequence. It is separable by the same approximation with positive margins, and forward translations preserve it by the translated-test identity. As the semigroup is self-adjoint it is a reducing subspace, so the spectral comparisons restrict to it. Strong continuity also follows by translation continuity in the test norm.

To include a column in (5), approximate its center by positive unit-integral tests in balls of radius $\eta$ tending to zero. At a fixed stage there is a buffer of some $a>0$ uniformly for all such supports and small displacements. For the transfer eigenvalue $x$ and principal spatial angles $q$, the MT200 cone gives $|1-e^{iq_l}|\le C(1-x)$, by the cone on $x\ge1/2$ and trivially otherwise. Hence every lattice displacement of length $\le\eta m_N$ changes a buffered point vector by at most
$$
 C B_j\eta m_N\sup_{0\le x\le1}x^{\lfloor a m_N\rfloor}(1-x)
                          \le C B_j\eta/a .
$$
For backward displacement start at the earlier vector. The smearing masses tend to one. This gives norm convergence in the common completion after mesh passage. For products with strictly disjoint ordered time supports the point approximation also works. In each reflected or mixed pairing move the last suffix, then each preceding suffix, by the relative displacements required to change the centers, up to an overall translation. Each cut leaves a fixed gap across which reflected Cauchy and the displayed spectral bound apply to the whole displaced suffix, paying the product of the sup norms. Thus the change of any such pairing tends to zero. This includes the strictly time-ordered words of (3) at each sufficiently late stage for a fixed list. The same subsequence throughout proves ordinary convergence for these words.

It follows from (6) that this matched subspace has a positive-energy vector already at a fixed stage and arbitrarily many independent positive-energy states. No uniform small-radius estimate on the raw norms, full rotational covariance, identification with the November native fields, or totality in the all-family space follows.

## 4. Conditioning, adverse cases and decision

There are $p^2(d+1)$ return entries before translation reductions. An additive error $\eta$ on each normalized entry adds $O(pd6^d\eta)$ to the discrepancy proof. For measurements of the unscaled bounded $F$, the denominator is at least $B_j^{-2}$ in squared units. An absolute error $c\epsilon/(p B_j^2)$ in the means and unscaled pair expectations suffices, using the unit-return normalization and bounded normalized target correlations. With exact draws and exact conditional readings, Hoeffding and a union bound would cost $O(p^2 B_j^4\epsilon^{-2}\log(2p^2(d+1)/\delta))$ independent fields for failure probability $\delta$. This excludes producing the laws, computing the conditional readings, locating thresholds and determining $p_N$. No effective bound on those operations. In particular an operator condition number for projected columns does not price moment inversion.

For a gapped control take physical energy $E$ with density proportional to $E^7$ above a fixed mass $\mu>0$, normalized after buffering by $e^{-\ell_j E}$. For a gapless control take $\mu=0$. The scaled probabilities differ by at most $(\mu\ell_j)^8/8!$ in total variation, and the scaled return moments differ by at most the same bound, including at arbitrarily late nonnegative lags. The scale requests can make this smaller than $\epsilon$. A static direct summand off the marked span or an unseen positive diagonal with levels $1/n$ leaves (5) unchanged. With positive weight $\epsilon/4$ mixed into a marked probability, any such hidden law also costs at most $\epsilon/4$ per moment. It can determine the long-time rate. These controls concern spectral inference only.

**Decision.** Keep (7) for the volume-first completion on the selected trajectory. Retire finite ultraviolet packets alone for the edge upper test. Next estimate an actual cross Gram on the same laws. For a candidate physical set of buffered fields with column map $W$, require a nonvanishing singular value of $(W^*W)^{\dagger/2}W^*\mathbf1_{[1,2]}(\ell_j H)V_j$ at one fixed $j$, uniformly before passing to a total span. This is the overlap with the orthogonalized candidate states, so the small eigenvalues of their Gram must be charged. A bound on the complementary projections of **all** generators is still needed for totality. The clock selection and volume-first move require independent checking. Field identification, simplicity and the AP233 exponential upper remain open.

## 5. Primary comparison and verification

At [OpenAI's November revision][tree] inspected [ConstructionRun 14–28][run], [PeriodSelection/Run 100–115][period] and [Campaign/Clock 35–38][paid]. The numerical request has a universal quantifier over sheets and permits a pointwise increase of delays after the ratios, including at every later stage. The selector returns the predicate on that same run. [Intent 109–164][intent] and [History 53–146, 192–240][hist] give payment at the preceding step, stage growth, the band, normalized pushes and running. Compare [Family 24–45][family], [Scale 21–52][scale], [Patch 41–55, 93–179][patch] and [Block 31–72, 118–158][block]. The conventions are [Law 29,58][law], [MatrixGroup 116–122][mat] and [Colors 173–184][colors] as in RB143i. Only the indicated mathematical interfaces are used, without a Lean replay.

For the outside method inspected Chi-Fang Chen, Jorge Garza-Vargas, Joel A. Tropp and Ramon van Handel, [A new approach to strong convergence, §4.2 (4.1), Lemma 4.4](https://arxiv.org/pdf/2405.16026), and Will Hide, Davide Macera and Joe Thomas, [Spectral gap with polynomial rate for Weil-Petersson random surfaces, Proposition 3.2 (3.10)–(3.11) and §3.2](https://arxiv.org/pdf/2508.14874). They apply polynomial estimates to individual Chebyshev modes before extending to smooth spectral tests. The second work also separates the trivial eigenvalue before applying its spectral cutoff. The Wilson input here has no polynomial-in-inverse-size trace law, geometric expansion, small outlier count or genus parameter. Thus there is no transfer of their spectral upper. The finite-degree argument above keeps the exponential cost of converting power moments to cosine coefficients. The comparison gives compressed interval estimates only.

Compared AP233, GA30, MS143i, PN144, BN144, FO148i, CW148i, MV144, HG217, MC218 and PS224 at 015ff497. Searches on main and open PRs for Wilson terminal tuning, shooting nonstatic, spectral Chebyshev, Wick tangent and shrinking energy windows returned no corresponding proof in the displayed material. The description of open #10114 reports a two-step identity-chart result and open all-depth construction. No novelty inference. [Finite diagnostics](outside235.py) test normalization, Wick contractions, polynomial conditioning and adverse spectra.

[tree]: https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean
[run]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Independent/ConstructionRun.lean
[period]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Integration/PeriodSelection/Run.lean
[paid]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/R2I/Campaign/Clock.lean
[intent]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Price/Intent.lean
[hist]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/History.lean
[family]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Source/Construction.lean
[scale]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Lattice/Scale.lean
[patch]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Patch.lean
[block]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Block.lean
[law]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Wilson/Law.lean
[mat]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Gauge/MatrixGroup.lean
[colors]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Gauge/Colors.lean
