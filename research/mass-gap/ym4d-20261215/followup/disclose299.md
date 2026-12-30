# ED299. A single masked Wilson record loses even nonstatic readings

30 December 2026 UTC. Working calculation on [CH298 §§1–3](common298.md), [BR298 §3](bridge298.md) and [ST227 (2)](tilt227.md). Same family. Write $d_p=1-\chi_2(U_p)/2$ and $H_p=\beta d_p$ for isotropic pure SU(2) with probability Haar. Read one CH298 display on an inner four-cube of radius $r-2$ with any tangential surface pins at $2r+2$, or any Gibbs mixture as in [VM298](vac298.md). Also allow a whole periodic four-torus of periods divisible by eight, all growing, or the two short tori of CH298 with the same divisibility requirement. Use $N$ sites in the observed region, $\rho=(5/8)^q$, $B=N\rho^4$, $\beta\to\infty$, $\beta=O(\log N)$ and $B\le\beta^2$. Then $q\ge c\log N$.

## 1. Two distinct losses

Let $Y$ be the observed raw links and $D$ their single display. For every square integrable gauge-invariant $h(Y)$,
$$
      \operatorname{Var} E[h\mid D]
       \le C(B/\beta^2+N^{-3})\operatorname{Var} h .                 \tag{1}
$$
This excludes bounded-norm lifts at $B=o(\beta^2)$ even for a **single** nonstatic physical reading with gauge-invariant raw representative and **centered** reflected norm bounded below. Indeed an averaged display observable representing that reading, even after projection onto gauge invariants, must have variance at least its centered raw variance divided by the multiplier in (1), by duality. Reflected norm is bounded by raw norm. The same obstruction holds to approximation in reflected norm by gauge-projected predictions, by triangle inequality. This is independent of ergodicity. Multiple factorizations of the same links can evade it by VM298 §4.

For the two geometries let $P_a$ have density $R_a=\widehat Q^{(a)}/Q^{(a)}$ on common reference arrays as in CH298. Then
$$
  \int(\sqrt{R_1}-\sqrt{R_0})^2
       \le C(B/\beta^2+s^3\rho^4+N^{-3}).                           \tag{2}
$$
Consequently the common ratio in CH298 (2) tends to one **under either planted law** if $B=o(\beta^2)$ and $s^3\rho^4=o(1)$. At diverging $B$ this assertion need not transfer to unweighted reference arrays. The same estimate without the seam term holds between any two interior laws above on the same observed graph. VM298's Hellinger argument then controls every prior, with the same linear multiplier for independent fresh configurations.

## 2. Good displays and tilted masks

For a single ordered pair let $M_d=(\pi_d(UV)+\pi_d(VU))/2$ in the irreducible unitary representation of dimension $d$. The displayed Fourier matrix is the product of $q$ such matrices times the unitary residue. Call an edge good if every product in dimensions $2\le d\le\lceil\beta^2\rceil+2$ has operator norm at most $\beta^{-30}$. Goodness uses just the pairs. Its failure probability is $O(N^{-A})$ for any fixed $A$ even given all raw links.

Indeed for any nontrivial irrep and unit vector $v$, $\|M_d v\|^2=1-\|v-\pi_d(C)v\|^2/4$ for a relative commutator $C$. Its Haar density has bounded second norm by BR298 §4. The orbit of $v$ is connected and reaches distance at least one from $v$ since its Haar mean vanishes. It packs $c/\epsilon$ disjoint balls of radius $\epsilon$ centered on the orbit by taking centers at distances $3j\epsilon$ from $v$. They have equal orbit mass, so the commutator probability of the ball about $v$ is $O(\sqrt\epsilon)$ by Cauchy. Thus $\sup_{d,v} E\|M_d v\|^{2k}\to0$ as $k\to\infty$. Apply this bound to independent factors from the right, use Markov on each basis column at $\beta^{-30}/\sqrt d$, then sum over columns and dimensions. At fixed sufficiently large $k$ the exponential in $q$ defeats every specified power of $N$ and the polynomial in $\beta$. The pairs are independent Haar under every planting.

On a good edge averaging any normalized one-link density proportional to $\exp(u\cdot x)$, $|u|\le6\beta$, costs $1+O(\beta^{-15})$ uniformly in the residue. Indeed truncate its exponential at degree $\lfloor\beta^2\rfloor-2$ with superpolynomial uniform error by Taylor and the normalizer at least one. Its irreps have dimensions at most degree plus one by tensoring the fundamental. Their Fourier matrices have operator norm at most two by the first norm. Fourier inversion costs at most $2\beta^{-30}\sum_{d\le\beta^2+2}d^2$. Successive replacements work also for arbitrary already displayed links, since all remaining raw single-link conditionals are mixtures of these densities, including when any face coupling is reduced to $\beta/2$. Equivalently change each Haar integration separately to the corresponding discrete ordering measure with the other variables held fixed.

We will also integrate with the reference pair law tilted independently by $a^2/(5/8)$ at selected pairs, where $a$ is the fundamental quaternion length in CH298 (6). For any nonconstant irrep the one-pair mean squared norm on every unit vector is at most $\gamma<1$ under either law by the same ball estimate and bounded tilt. Thus on a fixed finite edge list the order average of any mean-zero Haar function has squared second norm at most $\gamma^q$ times the input squared norm, even with this tilt on any sublist. Integrate the independent Haar residues last. Different representation types are orthogonal there, and on each matrix coefficient block the input Fourier matrix is multiplied by the averaged representation matrix. Use the preceding estimate on columns or rows (inversion preserves the pair law up to reversing the two factors), and tensor independence. Every nonconstant block pays at least one such loss.

## 3. The action on any remaining set

For any earlier good displays, any subset $F$ of observed faces and the corresponding posterior,
$$
 \sum_{p\in F} E[d_p^2\mid{\rm past}]
     \le C|F|/\beta^2+CN\beta^{-12}.                                 \tag{3}
$$
Indeed for every subset $S$,
$$
 E[\exp((\beta/2)\sum_{p\in S}d_p)\mid{\rm past}]
    \le \exp(C|S|+E_0),\qquad E_0=C(N\beta^{-15}+\beta r^3).
$$
Omit the surface term for tori. Use the two partition comparisons of §2, then ST227 (2) on the raw torus, for disconnected tori by multiplication. For pins compare to a periodic box of periods divisible by eight enclosing the free domain by a bounded collar. Condition on all links outside the free domain. Only $O(r^3)$ action terms can change with the exterior, each by at most $2\beta$, so normalized probability ratios cost $\exp(C\beta r^3)$ independently of the pins. Average over the periodic exterior. Mixtures retain the bounds. Since $\beta=O(\log N)$, $E_0=O(N\beta^{-12})$.

For $n_a=\#\{p\in F:d_p\ge a\}$, expand the product of indicators with positive coefficients to get
$$
  E[\exp(\beta a n_a/4)\mid{\rm past}]
      \le e^{E_0}(1+C e^{-\beta a/4})^{|F|}.
$$
For each subset use the exponential bound and Markov. Apply Jensen and integrate $2a E[n_a\mid{\rm past}]$ from zero to two for (3). The additive error is paid only once per set.

## 4. Local disclosure

Disclose candidate next edge $e$. Split previous displays into $L$ on edges within line-graph distance five of $e$, and $W$ on all other earlier edges. Conditional on $W$, the raw law on $L,e$ has Haar density $p\le K^{|L|+1}$, $K=C(1+\beta)^{3/2}$, by successive conditioning as in CH298. The same symbols denote edge sets or displays. The conditional raw measure and its weighting by any invariant $h$ are invariant at vertices incident to no edge of $W$. Change those vertex gauges before revealing $W$. This includes every vertex of a connected support through $e$ of at most four edges. Hence Fourier terms using $e$ have size at least four, with equality only for completed plaquettes. A tree would have a leaf. The fundamental square invariant space is spanned by the Haar unit vector $\chi_p=\chi_2(U_p)$.

Let $R,R_-$ be the conditional display densities of $(L,e)$ and $L$ relative to product reference. Use $b_p=\mathcal A\chi_p$, omitting CH298's factor two. Then
$$
 R-R_-=\sum_{p} E[\chi_p\mid W] b_p+J,\qquad
       \int |J|^2\le C\rho^4\beta^{-20}.                              \tag{4}
$$
Sum only over completed plaquettes. All omitted supports pay squared multiplier at most $\rho^4\max(\rho,(8/9)^q)$ by CH298 (3), beating all powers of $\beta$ even with the polynomial input norm. For the signed measure weighted by $g=h-E[h\mid W]$, denote the corresponding densities by $H,H_-$. Its identity for $H-H_-$ has coefficients $E[g\chi_p\mid W]$ and squared error at most $C\rho^4\beta^{-20}v$, $v=E[|g|^2\mid W]$, by conditional Cauchy and the same density bound. The squared coefficients are at most $4v E[d_p^2\mid W]$ by centering. Furthermore
$$
 \int |H_-|^2 |b_p|^2 \le C\rho^4\beta^{-20}v .                       \tag{5}
$$
Indeed $|b_p|\le2\prod_{i\in p}\prod_{j=1}^q a_{ij}$. Extract $\rho^4$ from the squared lengths and apply §2's tilted bound to the averaged centered marginal, with squared input norm at most $K^{|L|}v$.

For the remainder, conditional Jensen and $R_-\le2$ on good $L$ give
$$
 \int_{\text{good }L}|H_-|^2 |J|^2
   \le 2v\,\sup_y E^*_y |J|^2
   \le C\rho^4\beta^{-20}v .
$$
Here $L$ is planted at any raw values $y$, while $e$ has reference law, a mixture of plantings. To see the last estimate, each omitted support term in $J$ is the average of a bounded function with prescribed representation types, fundamental or higher on active links. Its sup norm before averaging is bounded by a fixed polynomial in $\beta$ by the finite projection kernels and $p\le K^{|L|+1}$. The raw density is continuous as a mixture of local finite Wilson conditionals. BR298 §4 gives a factor $C\rho$ per active edge for the squared average under planting, improved to $C(5/9)^q$ if higher, by projecting the joint law of two alternatives against the same term on both coordinates. Sum over boundedly many terms by Cauchy. No pointwise bound on $H_-$ is used.

Thus the conditional squared martingale increment given $W$ restricted to good $L,e$ satisfies
$$
 \int_{\rm good}\frac{|H-H_--(H_-/R_-)(R-R_-)|^2}{R}
 \le C\rho^4 v\left(\sum_p E[d_p^2\mid W]+\beta^{-20}\right).          \tag{6}
$$
Both denominators exceed $1/2$ there by §2. Histories with any bad display up to and including this step cost $O(N^{1-A})E|h|^2$ unconditionally per step by Jensen on the predictions of $h$. Badness of the new edge uses fresh independent pairs. Badness of earlier edges is past-measurable and given the raw field has probability $O(N^{1-A})$.

## 5. Summing over directions

Take $E h=0$. For a good past, replacing $E[d_p^2\mid W]$ by $E[d_p^2\mid W,L]$ costs $O(\beta^{-15})$. In §2 multiply the normalized one-link density by $d_p^2$, a bounded polynomial of degree at most two in an incident link. The same Taylor and Fourier bounds hold with additive error. Integrate one replacement at a time over the bounded list, then divide by its density. Thus (6) averaged over good $W$ is bounded by
$$
 C\rho^4 E\left[1_{\rm good\ past} E[|h|^2\mid{\rm past}]
     \left(\sum_p E[d_p^2\mid{\rm past}]+\beta^{-15}\right)\right]
    +O(N^{1-A})E|h|^2.
$$
First bound $v$ by $E[|h|^2\mid W]$. Use the tower identity with the original $W$ coefficient, removing bad $L$ by the uniform planting bound and bounded coefficients, then replace the coefficients on good pasts. No comparison of $h$ under different tilts enters.

Choose an independent uniform disclosure order. Given the past with $j$ edges remaining, the next is uniform among them. The completed faces for distinct candidates are disjoint, at most six per edge. Apply (3) to their union at **that same history** to bound the average in parentheses by
$$
 C(\beta^{-2}+\min(1,N\beta^{-12}/j)).
$$
Summing over $1\le j\le4N$ costs $O(N\beta^{-2})$, since the clipped sum is $O(N\beta^{-12}(1+\log\beta))$ by integrating the decreasing function from zero. Orthogonality of the increments and $A$ sufficiently large give (1).

## 6. A common sequential comparison

For any common fixed order form the reference probability by successive conditional densities
$$
      C_e=1+2\sum_{p\ {\rm common,completed}} b_p ,
$$
setting it to one if any of the pairs of the candidate or of the contributing faces fails goodness. This test uses only pair variables. The independent Haar residue on $e$ centers every summand, so $C_e$ integrates to one and lies between $1/2$ and two by §2. Common faces use the identical oriented link expression. There are $O(s^3)$ omitted faces in either thermal geometry.

The relative entropy of the actual display against this probability is the sum of conditional relative entropies by the density product. Bound each by its chi-square cost. On good $L,e$ the integrand after including $R_-$ is at most $C|R-R_- C_e|^2$. By (4), $R_-=1+O(\beta^{-15})$, and $\int b_p^2=\rho^4$, the cost conditional on $W$ there is bounded by
$$
 C\rho^4\left(\beta^{-20}+\sum_{p\ {\rm completed}} E[d_p^2\mid W]
       + \#\{{\rm omitted\ completed\ faces}\}\right).
$$
On bad $L,e$ the conditional next-edge density $R/R_-$ is bounded by $K$ by the single-link bound even after all previous displays, so the exception costs $O(K^2 N^{-A})$ per step. Average over $W$ and sum, using (3) on all raw faces with empty history. This yields (2) by squared Hellinger bounded by relative entropy and the triangle inequality for square roots. For either planted law the squared distance is the expected squared deviation of the square root of the likelihood ratio from one.

At $s=2t$, even multiples of eight, $\beta\asymp\log t$, the range includes $B$ growing almost quadratically in $\beta$. This improves the comparison of planted displays. It gives no lower bound on $Q_{2t}/Q_t^2=Z_{2t}/Z_t^2$ for the actual integrated positive Wilson transfer with both half weights and its Perron normalization. Multiplying each unnormalized integrand by its own positive constant leaves the display law unchanged. The comparison alone would also permit a hidden two-level factor with gap $\epsilon$, multiplying the purity by $(1+e^{-2t\epsilon})/(1+e^{-t\epsilon})^2$, near one for large $t\epsilon$ and near half as $t\epsilon\to0$. This is an information control, not a change of the Wilson action. The massless Bose grid in CH298 §6 fails GA30.5 while finitely many fixed positive masses pass. No statement here proves a nontrivial total interacting construction, simple vacuum, physical lower or general group result.

## 7. Sources

Yuansi Chen and Ronen Eldan, [Localization schemes, arXiv:2203.04163v2](https://arxiv.org/pdf/2203.04163#page=21), §2.3 Doob disclosure, Definition 20, Proposition 21 and Claim 22, equations (12)–(13). Their linear-tilt variance computation subtracts the squared change of the conditional mean, using the martingale identity for the raw second moment. Their product lower requires conditional variance conservation at each step. We use the direct sum of squared increments and a conditional estimate only after deleting the local part of the past. Their hypercube entropy statement, Proposition 35, requires entropic stability and is not assumed here. Main and open PR searches for Wilson strong data processing masked observation, Wilson gauge stochastic localization maximal correlation and Wilson Hellinger plaquette tilt returned no hits. [Finite controls](disclose299.py). No independent check or formal replay.

## 8. The unweighted ratio beyond bounded second moments

Under the original independent reference arrays, still with ST227 periods,
$$
    B=o(\beta),\quad s^3\rho^4=o(1)
    \quad\Longrightarrow\quad \log(R_1/R_0)=o_P(1).                 \tag{7}
$$
Use the same random disclosure order for both graphs and $r_e^a=R/R_-$ from (4) in each geometry. These are next-display densities relative to fresh reference. Call an edge exceptional if it occurs in a noncommon face in either graph, at most $O(s^3)$ edges. In either geometry
$$
 \sum_e E_{\rm ref}|r_e^a-1|^2 \le C B+O(N^{-3}),
 \qquad \sum_{e\ {\rm exceptional}} E_{\rm ref}|r_e^a-1|^2
      \le C s^3\rho^4+O(N^{-3}).
$$
Indeed at fixed order and given $W$, integrate over independent reference $L,e$. On good $L$ use (4) and $R_-\ge1/2$. Otherwise $r_e^a\le K$ and the bad probability is $O(N^{-A})$. For ordinary edges one has the stronger estimate
$$
   \sum_{e\ {\rm ordinary}} E_{\rm ref}|r_e^a-C_e|^2
       \le C B/\beta^2+O(N^{-3}).
$$
On good $L,e$ the same local integration as §6 now uses reference throughout, paying $C\rho^4(\beta^{-20}+\sum_p E_a[d_p^2\mid W])$ by (4). The inner expectation is the **Wilson posterior**, even though the outer average is reference. Bad histories cost $O(K^2 N^{1-A})$ per edge. Insert good $L$ back into the outer average of the bounded coefficient, replace $W$ by the full past as in §5, and apply (3) at that history before averaging over the next edge. All estimates on good histories were deterministic.

The sum of $r_e^1-r_e^0$ is a martingale sum under reference since both conditional densities integrate to one. Its variance is $O(B/\beta^2+s^3\rho^4+N^{-3})$. With probability tending to one all edges are good and both next densities lie between $1/2$ and two by §2. On that event the difference between $\log(R_1/R_0)$ and the martingale sum is bounded by
$$
 C\sum_e |r_e^1-r_e^0|(|r_e^1-1|+|r_e^0-1|).
$$
Cauchy separately on ordinary and exceptional edges bounds its restricted expectation by $O(B/\beta+s^3\rho^4)+o(1)$. This proves (7) because the terminal ratio is order independent. It controls estimation error only. The absolute purity lower is still open.

## 9. Explicit draws without a planted configuration

The common comparison law of §6 is itself a sampling rule. For this paragraph replace its goodness test by the following cheaper one. Set $C_e=1$ if the product of the quaternion lengths $a$ on any edge used by a contributing face exceeds $1/4$. Otherwise
$|2\sum b_p|\le24(1/4)^4<1/2$. The cutoff still depends only on the pairs and does not change the formula on good $L,e$. Consequently §6's relative entropy bound applies unchanged. In a fixed order propose each next edge independently from reference until accepted with probability $C_e/2$. Given the past, each trial has acceptance probability $1/2$. The accepted array has known relative density $w=\prod C_e$ against reference. Its generation uses $O(Nq)$ expected fundamental matrix operations in exact arithmetic, before the exponential Boolean integration.

Let $C$ denote this sampling law. For either graph,
$$
 E_C\frac{\widehat Q^{(a)}}w=Q^{(a)},\qquad
 E_C\left|\frac{\widehat Q^{(a)}}{w Q^{(a)}}-1\right|
    \le 2\left(\int(\sqrt{R_a}-\sqrt w)^2\right)^{1/2}
    \le C'\sqrt{B/\beta^2+s^3\rho^4+N^{-3}} .                         \tag{8}
$$
Indeed integrate against $w$ and apply Cauchy to the two square-root factors, then §6. Thus for $B=o(\beta^2)$ and $s^3\rho^4=o(1)$ this gives relative convergence in first mean of **each** corrected partition estimate. The known weight cancels from the common quotient, giving convergence of the normalized quotient to one in probability. No inverse moment is inferred.

If the seam term is large, use separate proposals, each retaining **all** completed faces on its own geometry. There is then no omitted-face cost in the proof. The two estimates with their respective weights have the same first-mean control without $s^3\rho^4$ in (8). Their corrected quotient now uses both different weights. Distinguishability of the two planted laws is compatible with this change. Neither version bounds the value of the ordinary purity.
