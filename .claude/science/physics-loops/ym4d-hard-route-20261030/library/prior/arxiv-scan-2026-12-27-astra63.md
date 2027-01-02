# New mathematics for Yang–Mills · 27 December 2026

> **Expert prompt · David Brydges as the model for the reader, my wording**
>
> Build a dated census from primary sources, then test each promising theorem against the weakest estimate that would move the proof. Search rankings miss methods outside the field, keyword matches miss hypotheses, and a list of papers can hide a day with no releases. Teach the mechanism, track constants through one change of scale, and give the smallest counterexample or calculation that could rule out the transfer.

**ARGUED · Question to ask first.** Keep the Clay target. An upper bound on a lattice law needs an observable, normalization, volume limit and a way to detect the bottom of the *whole* physical spectrum. Ask which estimate on the actual measure survives all these operations, and what evidence would distinguish it from a bound compatible with a massless sector. I use SU(2) as a test case. Success there would still leave the other groups and the construction of the theory.

**ARGUED · Start with §14.** Draw two ordinary periodic configurations. On a half-cylinder evaluate the mean cost of one interior cut for the four ways to pair the sampled ends. Subtract in a rectangle, then integrate as the cut is restored. A bounded function of this signed difference gives the **exact** finite-box purity defect. Surface terms depending on just one end cancel. The hard part is to bound what depends on both ends, including the two new pairings. This is a reduction. I have no cutoff-uniform estimate for it.

**CHECKED · Calendar and access.** The [holiday notice](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/) defers the Thursday-afternoon through Monday-afternoon intake to **28 December at 20:00 Eastern**. At 18:34 Eastern on the 28th the [submission-date query](https://export.arxiv.org/api/query?search_query=submittedDate%3A%5B202612270000+TO+202612272359%5D&max_results=10) returned zero public matches. At **20:00:23 Eastern** I [queried again](https://export.arxiv.org/api/query?search_query=submittedDate%3A%5B202612270000+TO+202612272359%5D&start=0&max_results=1000&sortBy=submittedDate&sortOrder=descending). The [saved response](work/sources/ar-late-0.xml) still shows zero. At that check the [math list](work/sources/math-late.raw), [recent math page](work/sources/math-current.raw) and [lattice list](work/sources/hep-lat-late.raw) still showed Friday. Sunday's intake could become visible later in the Monday release. This is a Sunday scan of other public releases. There is no public Sunday arXiv batch to count. A submission can exist before it is announced. I found no paid or private prerequisite for this work. Missing disclosures and unindexed deposits limit completeness.

**Reading key.** PROVED means the source supplies an argument for the particular result described, with its stated inputs. CITED reports claims or dependencies. CHECKED marks source checks and hand derivations here. ARGUED marks proposals and judgments. No proof jobs or kernel replays were run. The calculations here offer tests for review, without new formal certificates.

## First sources

**CHECKED · A real change from Saturday.** On GitHub [commit 5fb5af0](https://github.com/openai/math/commit/5fb5af031f96140e0879663415a68e2969072960) at 06:53 UTC and [merge 0364b3e](https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15) at 07:10 UTC on Sunday publish the [December 25 family](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/history.md). I compared PDF paths in the complete maps at [25d68c0](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/CONTENTS.md) and [0364b3e](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/CONTENTS.md) after the file comparison stopped at 300. The map grew from 756 to 764, with eight additions and no deletions. These eight head the [reading queue](work/ai-papers.tsv). The date in a folder is a poor proxy for availability. A [correction](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/README.md) to an older paper at Prop. 18.3 budgets the logarithm of a generator count. I did not count it as a new paper.

**CITED · Read family 387 in this order.** The numbers refer to [the eight permanent links](work/openai.tsv). These are reports of the authors' claims.

| Queue | Mathematical role | What to inspect |
|---|---|---|
| 1 | Artin factors and interpolation | How a signed expression yields positive tests, and what freedom remains at zero frequency |
| 2 | Synthetic arithmetic cohomology I | A two-variable Euler characteristic with a quadratic cost for overlapping diagonals |
| 3 | Part II | Recovery of localization maps as a diagram, where separate isomorphisms at the objects would lose the maps |
| 4 | Part III | Relative determinants for the period and regulator factors |
| 5 | Strong formula over the rationals for elliptic curves | Rank-zero and rank-one comparison twists and exact samples |
| 6 | Part IV | The branch reaching the central point, its order and the absolute size of the first nonzero term |
| 7 | General formula over number fields | Where the passage from an absolute value to a signed coefficient enters |
| 8 | Equivariant extension | Multiplicities in the group representation, and the phase information still missing in general |

**CHECKED · What the verification concerns.** The [formalization catalogue](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/formalization.yaml) gained nine distinct source IDs, the eight plus an earlier elliptic-curve paper. The [scope file](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs/387.md) lists eleven challenge statements. In particular the Artin twist challenge asks for the order, a narrower result than a full leading coefficient. The cyclotomic comparison also leaves identification of classes to an external argument. [Sutherland's record](https://math.mit.edu/~drew/full-bsd/) as served here, stamped 17:27 UTC on the 27th, reports 11 exports and **70 of 88** checks passed so far. Equality to a checked Lean statement still leaves the interpretation of the definitions to inspect. I did not use the family’s global conjecture claims as established inputs.

**CHECKED · One additional research note.** [Sutherland’s conductor-count repository, initial note](https://github.com/AndrewVSutherland/ecq-conductor-count/blob/586ef9390a4645915ca6794c80fd1071c0ca0c30/README.md) credits Lor Mirendil, OpenAI and Claude. I put this note ninth. I could not identify a separate release of the promised paper on Hexagon. **CITED.** Its counting estimate has main term $cX^{5/6}$ with error at most $X^{37/48}$ above the stated enormous threshold. The exponent saving is $1/16$. The numerical approximation to $c$ is separate from the formal claim. **ARGUED.** A useful check for any quantitative result here is whether its threshold is uniform in the variable that subsequently tends to infinity. A power saving alone will not answer that question.

**CHECKED · Other lab and group checks.** The [revision ledger](work/heads.tsv) pins the default branches inspected. I found no 27th paper in the [OpenAI feed](https://openai.com/news/rss.xml), [research index](https://openai.com/research/index/), [Anthropic research](https://www.anthropic.com/research) or [science page](https://www.anthropic.com/research/team/science), or on [Alpöge's page](https://alpo.ge/). I checked [Sutherland's page](https://math.mit.edu/~drew/) and the verification work separately. Repository searches from the 22nd returned 42 OpenAI and 30 Anthropic repositories. [formal-math](https://github.com/anthropics/formal-math/commit/6bb031d7ecd6f25331359cd20e5d4333f389da9b) was still at 2 December. For crypto-notes I checked the public revision date only, 22 December. The platform's cryptanalysis restriction limits that part of the requested survey. I excluded work aimed at defeating cryptographic protections. I found no separate Sunday mathematics manuscript in the HOL, Schoenfeld or FLT proof maintenance. A [third-party edition of a technical guide](https://doi.org/10.5281/zenodo.25699004) also fell outside the paper list. A model credit in an independent author's paper does not establish a lab affiliation.

**CHECKED · Yang–Mills repositories.** All eleven [group repositories](https://github.com/yang-mills-group) examined predate Sunday. The latest YM head I saw was 25 November. After the specified 3932084a9b82 baseline, the [24 December experiment update](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/commit/0507d38d206d678d1fb02133271697bf437178c9) points to [QFT](https://github.com/ethanwsussman/QFT/commit/d4fb85792c77f6ee6948da85433e9ea25e289ece), whose last change I found was 25 December. The most transferable new gauge ideas below came from outside those repositories.

## What would count as a gain?

**CITED.** [Jaffe and Witten, §§3–4, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) require axiomatic existence and a positive **finite** lower edge of positive energy. Their discussion calls for local curvature observables and short-distance physics. Specify the field normalization, vacuum and scale when testing a proposed solution. **ARGUED.** Retain this formulation. There is room to make the short-distance matching more precise in any proposed construction. Dropping that obligation would admit unrelated gapped theories.

**CHECKED · A distinction that changes the search.** In a reconstructed theory take a total family in the orthogonal complement of the vacuum. If for each member $f$ and one common $m>0$ the correlations $\langle f,e^{-tH}f\rangle$ are bounded by $C_f e^{-mt}$ at unbounded times, positivity excludes spectral weight in $(0,s]$ for every $s<m$. Indeed that weight would contribute at least its mass times $e^{-st}$. Density then annihilates each spectral projection. A nonzero excited vector is still needed. This implication has no multiplicity price. By contrast, $N$ states at energy $m$ cost $N e^{-mt}$ in a trace. A box criterion is demanding but has the advantage of testing all states at once.

**CITED · The box used below.** In the periodic SU(2) Wilson law take Haar probability on each link and plaquette weight $\exp[-\beta(1-\operatorname{ReTr}U_p/2)]$. At fixed bare coupling let $T$ act on the physical slice of side $2D$. Set
$$
 h_D=2\log Z(D,(2D)^3)-\log Z((2D)^4)
     =-\log\operatorname{Tr}\rho_D^2,\qquad
 \rho_D=T^D/\operatorname{Tr}T^D .
$$
Keep the common Sussman–Alpöge data $L,M,\delta,0<g_0<\delta$ fixed. Seek **one** integer $r\ge1$ for which $D=rL^k$ at the prescribed $\beta_k=\mathrm{betaAt}(L,M,k,g_0)$ gives $h_D\le1/100$ for infinitely many $k$. This implies the $16\log Z(D^4)-\log Z((2D)^4)$ test with one doubling of $r$. A sufficient pair uses the neutral excited trace $\le1/2$ and average electric twist ratio $\ge3/4$ at the same $u\ge3$, $16u\le D$. The October one-phase and November covariance tests have their own hypotheses. See `committee-Y/BRIEF-2483.txt` lines 16–37 and `library/cmtey-crux-fable-check.md` §§8.2–8.3.

**CITED · Costs to keep visible.** `FINISH.md` lines 73–75 records rooted Kotecký–Preiss through $|\beta|=0.816009490$ on even rectangular tori of minimum side 26 with plaquette signs. The weak threshold $y_F>2^{2800}$ is existential. The effective-action neighborhood near the strong endpoint is extremely small. No seed between those regimes is recorded. Worst exterior configurations and pointwise curvature have already defeated several attempts. The following two errors are particularly relevant today.

* For the Fable calculation, constant translations pay transverse area. The exact identity $h_D'=96D^4(\bar u_{D,(2D)^3}-\bar u_{(2D)^4})$ needs the **difference** of mean normalized plaquette traces. Separate estimates for them lose the required cancellation. See `library/cmtey-crux-fable.md` §§3–4 and its check §§2, 8.
* In the Neon anisotropic corner the last conjugation integral gives $\chi_j(P_x)\chi_j(P_y)/\dim j$. Keeping a relative group element instead gives the wrong multiplicity around a square. Even the corrected expansion has $24D^3$ elementary squares, ruling out the proposed linear-in-$\beta$ side there. See `library/cmtey-crux-neon.md` §3 and `library/cmtey-crux-neon-check.md` §§2.7, 10. The lesson applies even before asking how to restore the missing plaquettes.


## 1 · Predict one trace while holding the other fixed

[Kévin Rémondière, 27 December, §§2–6](https://doi.org/10.5281/zenodo.25690991) · [rotation estimate](tools/rotation-predictor.md)

**PROVED · Scope of the paper.** On an even three-torus of periods at least four, choose two distinct plaquettes through a link and freeze the other links. For their two signed normalized traces let $\rho$ be the maximum correlation in the sense of a supremum over centered functions of conditional variance one. The functions can depend on the frozen environment. Under the periodic Wilson law or the partition-weighted mixture of all eight twists,
$$
 c u^{3/2}\le {\mathbb P}(1-\rho^2\le u)\le C u^{3/2},\qquad 0<u\le1 .
$$
The constants are uniform in volume and $\beta\ge0$. Thus $(1-\rho^2)^{-1}$ has a finite first moment but an infinite moment of order $3/2$. A specified nontrivial twist is outside this conclusion. The preprint reports model authorship and no human review.

**CHECKED · Why the supremum matters.** Identify the link with $U\in S^3$ and absorb the three remaining factors of each loop into unit vectors $a,b$. Then $X=a\cdot U$, $Y=b\cdot U$ and the conditional law is Haar tilted by $e^{h\cdot U}$. Write $c=a\cdot b$ and $s^2=1-c^2$. At zero tilt the correlation operator on the orthonormal Chebyshev basis of the second kind is diagonal with entries $U_j(c)/(j+1)$ by Schur orthogonality. Writing $j+1$ as a sum of twos and threes and using sine subadditivity gives
$$
 \rho=\max\{|c|,|4c^2-1|/3\}.
$$
So orthogonal axes give zero linear correlation and maximal correlation $1/3$. On the circle the entries are $\cos(j\theta)$ and approach one on a subsequence. A bounded, strictly positive tilt preserves the approximate agreement of those functions. This is a useful SU(2) versus U(1) test. It does not single out a massive theory.

**PROVED · How to get a bound at large tilt.** For a smooth compactly supported centered $f(X)$ of unit variance, seek a random variable $A_f$ with
$$
 E(A_f\mid X)=f(X),\qquad E(A_f\mid Y)=0.
$$
Then $1=E[A_f(f(X)-g(Y))]$ for every predictor $g$. An upper bound on the cost $E A_f^2$ is a **lower** bound on the best mean squared error after taking its reciprocal. This is the part to reuse.

Take $e=(a-cb)/s$ and a unit $z$ perpendicular to $a,b,h$. Let $\xi=e\cdot U,\ \zeta=z\cdot U$. The rotation derivative $\Theta$ in their plane has $\Theta X=s\zeta$ and $\Theta Y=0$. If $p=e^{-V}$ is the marginal density of $X$, solve $(p\phi)'=pf$ by integration from $-1$. With $m(x)=E(\zeta^2\mid X=x)$ take
$$
 A_f=e^{-h\cdot U}\Theta\!\left(e^{h\cdot U}\frac{\zeta\phi(X)}{s\,m(X)}\right).
$$
Integrate the derivative against tests of $Y$ to obtain zero. Against tests of $X$, the derivative of the test contributes $s\zeta$, the conditional second moment cancels $m$, and one more integration gives $f$. The smooth tests are dense after centering. The method loses control if the two axes coincide or the extra rotation direction is unavailable.

**CHECKED · What it costs.** Set $A=h\cdot a,\ H=|h-Aa|,\ r_x^2=1-x^2,\ t=Hr_x$. Conditional spherical integration and the one-dimensional identity give
$$
 m\ge r_x^2/(3+t),\quad E(\zeta^4\mid X)\le3m^2,\quad
 V''\ge\max(1,t)/r_x^4,\quad
 \int (\phi'^2+V''\phi^2)p=1,\quad \int (V')^2\phi^2p\le4 .
$$
For the last inequality use $V'\phi=\phi'-f$. Center $\zeta^2/m$ conditionally in $A_f$. In the notation of equation (4.5) this gives
$$
 (1-\rho^2)^{-1}\le 9+\frac4{s^2}\sup_f\int E(\xi^2\mid X=x)\frac{\phi^2}{m^2}p\,dx .
 \tag{1}
$$
The right side bounds the inverse loss uniformly when its supremum over $f$ is taken. A bound using $|\xi|\le1$ alone loses the large-field improvement. The crucial refinement is $|\xi|\le s+r_x$. The small angular factor in the Haar volume of a cap on $S^3$ can then pay the singular $s^{-2}$. This division of labor makes a four-dimensional calculation possible.

## 2 · A four-dimensional test on whole paths

[Derivation and hypotheses](tools/sparse-plaquette-paths.md) · [Rémondière, (4.5), §§5–6](https://doi.org/10.5281/zenodo.25690991) · existing math-tools library, `plaquette-moments.md`

**ARGUED · Local estimate for exceptional paths.** For the actual periodic isotropic four-dimensional SU(2) Wilson law with integer periods at least four, mark an oriented link and a pair of its incident faces. Call this a mark $i$. Let $\rho_i$ be the conditional trace correlation of §1. For any family of marks with disjoint neighborhoods as specified below I get the hand bound
$$
 {\mathbb P}\{\forall i:\ 1-\rho_i^2\le u_i\}\ \le\ \prod_i C u_i^{3/2},\qquad 0<u_i\le1 .
 \tag{2}
$$
In particular **even an adaptively selected self-avoiding path has an exponentially small product** in the precise sense of (5) below. I give details because the ambient dimension, the simultaneous conditioning and the number of possible paths all matter. This extension has no formal or independent review. The paper proves a one-mark theorem in dimension three.

### Six incident faces

**CHECKED · Hand reduction using (1).** In four dimensions $h=\beta\sum_{j=1}^6 a_j$, where $a_1=a,a_2=b$. Put $B=1+6\beta-A$. For $\beta\ge1$,
$$
 \beta s^2\le2B,\qquad H^2\le10\beta B,\qquad
 R=(1-\rho^2)^{-1}\ \lesssim\ \frac{B^3}{\beta s^2}.
 \tag{3}
$$
Indeed the first two inequalities use $1-c^2\le2(1-c)$ and Cauchy–Schwarz on the other five perpendicular components. For $A<3\beta$, the general bound $R\lesssim(1+H)/s^2$ from (1) suffices since $B>3\beta$. Otherwise write $\tau=\beta r_x^2$. The marginal density is proportional to $e^{Ax} r_x\sinh(t)/t$, with continuous interpretation at zero. Using its logarithmic derivative gives
$$
 \frac{s^2+r_x^2}{m^2(V''+(V')^2)}
 \le \frac{(2B+\tau)(3+\sqrt{10B\tau})^2}
 {\beta[1+(A r_x^2-x t\coth t)^2]}.
$$
For $\tau\le 16B$ the numerator is $O(B^3)$. For larger $\tau$, $t\coth t\le1+t\le\tau$, so the square in the denominator is at least $4\tau^2$ and the quotient is $O(B/\beta)$. Apply $|\xi|\le s+r_x$ in (1) and the two integral estimates. The additive constant is absorbed using $\beta s^2\le2B$. For $\beta\le1$ the arbitrary-field estimate gives $R\lesssim s^{-2}$ directly.

### Controlling all the local action costs at once

**CHECKED · Hand derivation of the input.** Let $d_p=1-\operatorname{ReTr}U_p/2$. The existing library entry gives a useful alternative to tracking the weak-coupling volume of four almost commuting holonomies. Here is the argument on rectangles. For a chosen time axis and a set $F$ of faces containing it,
$$
 E\exp\!\left(\theta\beta\sum_{p\in F}d_p\right)
 \le (1-\theta)^{-3|F|/2},\qquad 0\le\theta<1 .
$$
In temporal transfer, lowering a face coupling from $b$ to $c=(1-\theta)b$ replaces one central convolution. Its eigenvalue on dimension $j$ is $a(b) I_j(b)/I_1(b)$ with $a$ its Haar integral. The normalized ratio increases in $b$ since each successive Bessel quotient is the mean of $x$ for density proportional to $e^{bx}(1-x^2)^{j-1/2}$, with derivative a variance. Substitution of $u=b(1-x)$ in the semicircle integral shows $b^{3/2}a(b)$ increases. Thus the modified convolution is bounded in positive operator order by $(1-\theta)^{-3/2}$ times the original. Tensor on a slice, compress by the gauge projection and sandwich by the same spatial weight. This gives $0\le T_t\le A_t T$ at step $t$, with $A_t$ the product of prices on that step. For temporal period $L$, Schatten Hölder bounds the trace of the product by $\prod_t(\operatorname{Tr}T_t^L)^{1/L}$, then eigenvalue monotonicity bounds this by $(\prod_t A_t)\operatorname{Tr}T^L$. No commutation of successive $T_t$ is needed. All single-step kernels here are smooth on finite products of compact groups. The claim at zero coupling is immediate.

For arbitrary distinct faces apply scalar Hölder over the four choices of time, doubling the tilt on incident faces since each occurs twice. Hence
$$
 E\exp\!\left(\theta\beta\sum_{p\in F}d_p\right)
 \le(1-2\theta)^{-3|F|/4},\qquad 0\le\theta<1/2 .
 \tag{4}
$$
For mark $i$, $1-a\cdot a_j\le2(d_1+d_j)$ by inserting $U$. Thus $B_i\le1+C_0\beta\sum_{p\ni e_i}d_p$ with a fixed $C_0$. On disjoint face sets, $E\prod B_i^{9/2}\le C_1^{\#i}$ by absorbing the fixed power in the exponential of (4). This is **joint** control. Applying ordinary Hölder once per mark with moment order growing with their number would not suffice.

### Keeping the cap probabilities

**CHECKED · Hand calculation.** At each mark take the edge $v_i$ opposite $e_i$ in the second face. For separation require the union of links in all faces incident to $e_i$ or $v_i$ to be disjoint from every other such union. Condition on all links except the $v_i$, retaining all the $U_{e_i}$. The conditional laws of these auxiliaries factor because no plaquette contains two. Each $c_i$ is $u_0\cdot v_i$ for a fixed unit $u_0$ in its own calculation, and only the second staple varies. Although the environment used to *define* $\rho_i$ omits $e_i$, the event involving $\rho_i$ is a function of the staples, so this second conditioning is legitimate.

Write $w=\beta(1-c^2)$ and work at $\beta\ge1$. Where $w\ge1/4$, (3) bounds the bad-event indicator by $C u^{3/2}B^{9/2}$. Otherwise let $\sigma=\operatorname{sgn}c$. Then $v$ is within $1/\sqrt{2\beta}$ of $\sigma u_0$. In the larger cap $D_\sigma$ of radius $1/\sqrt\beta$, $B$ differs from its value $B_\sigma$ at the pole by at most $1/2$. On the bad event (3) requires $w\lesssim u B_\sigma^3$. The Haar volume there is at most $C(u B_\sigma^3/\beta)^{3/2}$.

The auxiliary density is proportional to $e^{k\cdot v}$ with $|k|\le6\beta$. At each point in the inner cap, a cap of radius $1/(4\sqrt\beta)$ centered there lies inside the larger cap. Its barycenter is parallel to the point and within $O(1/\beta)$ of it. Jensen bounds the density at the point by $C\beta^{3/2}\Pr(D_\sigma\mid\mathrm{rest})$. Multiplication by the small Haar volume, followed by $B_\sigma\le2B$ on the larger cap, bounds the conditional bad probability by $Cu^{3/2}E(B^{9/2}\mid\mathrm{rest})$. **Keeping the larger cap probability** permits this last step. For $\beta\le1$ bounded density and the unscaled cap estimate suffice. Multiply the conditional bounds, use factorization again on the moments, then average with (4). This yields (2).

### Path entropy and the missing inequality

**CHECKED · Consequence conditional on (2).** Fix a bounded-degree adjacency on marks of uniformly bounded spatial range. From a specified root consider all paths of $n$ marks without a repeated central link. There are at most $C_2^n$ such paths. A path with at least $n/2$ bad marks contains at least $n/(2K)$ disjoint bad neighborhoods by greedy packing, where $K$ bounds how many marks of the path one neighborhood can exclude. This is a geometric constant. Union over the possible subsets and paths gives the bound $(2C_2)^n(Cu^{3/2})^{n/(2K)}$ for $Cu^{3/2}<1$. Choose one sufficiently small positive $u$ to make this exponentially decaying. On the complementary event every path has product bounded by $(1-u)^{n/4}$. Consequently for some $c,C>0$ independent of volume and coupling,
$$
 E\left[\max_{\pi\ \mathrm{from\ root},\,|\pi|=n}\prod_{i\in\pi}\rho_i\right]\le C e^{-cn}.
 \tag{5}
$$
An empty maximum is zero. The same estimate up to a factor $A_n$ holds for a sum with random absolute path weights of total mass at most $A_n$ pointwise. The maximum permits selection using the entire field. Repeated visits to the same link are outside the argument.

**ARGUED · The first transfer test.** Determine whether a *single step of a proposed expansion*, after gauge projection, really sends a centered trace function to another centered trace function at fixed staples, with the discarded term orthogonal to every future test. Test on the two adjacent faces before summing over paths. Full holonomies fail immediately. Once the other links are fixed, either full plaquette matrix determines the shared link, so the full correlation norm is one. Even for traces the complementary term $\operatorname{Cov}(E[F\mid\mathcal F],E[G\mid\mathcal F])$ in total covariance has no $\rho$ factor. It carries information in the environment. A new argument must pay for it, for repeated links and for the absolute sum of path weights. The paper's three-component massless control is a further warning. Neither (4) nor the packing uses a mechanism unique to four dimensions.

**CHECKED · A useful impossibility test.** At $D=rL^k$, (5) could absorb polynomially many starting points and a subexponential weight on paths of length comparable with $D$. If a proposed argument with this gain applied to *all* bounded local physical correlations, uniformly in bare coupling with only polynomial prefactors in $D$ and the field normalizations, it would wipe out connected correlations at every fixed positive physical separation. That is incompatible with a nonzero target two-point function at such separations. Look for a cost that changes at the running scale, or use the gain only to remove an exceptional contribution. My recommendation is the latter.


## 3 · Read the box from the angle between two cuts

[Kévin Rémondière, §5.1, Lemma 5.1](https://doi.org/10.5281/zenodo.25687462) · [cut comparison](tools/diagonal-seam.md)

**PROVED · Paper's method.** With two diametrically opposite time steps assigned weights $k,k'\in[0,1]$ times the original electric coupling, let $Z(k,k')$ be the partition function on a fixed torus. At $k=0$ the transfer across the cut is rank one. The log cross ratio
$$
 I=\log\frac{Z(1,1)Z(0,0)}{Z(1,0)Z(0,1)}
   =\beta^2\int_0^1\int_0^1\operatorname{Cov}_{k,k'}(S_0,S_{D/2})\,dk\,dk'
$$
uses sums $S_j$ of the electric plaquette defects $d_p$ rooted at time $j$. Lemma 5.1 obtains $0\le h_D\le 2I$ on the paper's three-dimensional box. Both derivatives act on a *single* measure and the extensive first derivatives have already canceled.

**CHECKED · Four-dimensional diagonal version.** Here the sides are $D,2D,2D,2D$, $D$ even and at least four. Write $l=D/2$, $T_k$ for the step with altered electric weights and unchanged spatial half-weights on both sides, $T=T_1$. With Haar probability $T_0=|v\rangle\langle v|$ for the spatial half-weight $v$. Put
$$
 A_k=T^{(l-1)/2}T_kT^{(l-1)/2},\quad a_k=A_k/\|A_k\|_{\rm HS}.
$$
The Wilson step is positive by positive definiteness of each $e^{b\,x\cdot y}$ on unit quaternions, gauge projection commuting with the tensor convolution and sandwiching by the same spatial weight. Bounded smooth kernels on a finite box justify traces, Hilbert–Schmidt pairings and differentiation. Cyclicity gives $Z(k,k')=\langle A_k,A_{k'}\rangle_{\rm HS}$. Hence
$$
 I=-2\log\langle a_0,a_1\rangle,\qquad
 \|\partial_k a_k\|^2=\partial_k\partial_{k'}\log Z(k,k')\big|_{k'=k}
    =\beta^2\operatorname{Cov}_{k,k}(S_0,S_l)\ge0 .
$$
No correlation inequality on unequal cuts was used. For the last identity differentiate the Gram pairing, obtaining the squared norm of the derivative perpendicular to $A_k$, divided by $\|A_k\|^2$.

**CHECKED · Direct proof of the box price.** $a_0$ is a normalized rank-one projector, $a_1=T^l/\sqrt{\operatorname{Tr}T^{2l}}$. Thus $\langle a_0,a_1\rangle\le\|a_1\|_{\rm op}$ and $\operatorname{Tr}a_1^4=e^{-h_D}$. The angle between unit vectors is at most the length of their path. It follows that
$$
 \mathcal L_D=\beta\int_0^1\sqrt{\operatorname{Cov}_{k,k}(S_0,S_l)}\,dk,\qquad
 \mathcal L_D\le\arccos e^{-1/400}\quad\Longrightarrow\quad h_D\le1/100 .
 \tag{6}
$$
Indeed $\operatorname{Tr}a_1^4\ge\langle a_0,a_1\rangle^4\ge\cos^4\mathcal L_D$ while $\mathcal L_D<\pi/2$. For an odd family side, double the fixed integer $r$ before fixing the cutoff sequence.

**ARGUED · Why try this.** Bound the diagonal covariance at equal weakened cuts only. A narrow high peak enters through its square root. Center both terms before estimating. Existing rank-one Haar deletion and first-moment arguments in `library/gap-solve25-astra62.md` around line 155 also explain why direct reweighting in the undeleted ensemble is dangerous. The path here uses the law at each $k$. The endpoint angle may be much smaller than the path length. Even at a tiny box defect a poor boundary vector can cost a large angle. These facts preclude an equivalence claim.

**CHECKED · Cheapest negative test.** Take the abstract positive transfer $T=\mathrm{diag}(1,\epsilon)$ with $0<\epsilon<1$ and let $T_0$ project on the second coordinate, interpolating linearly to $T$. Then $h_D\to0$ as $\epsilon\to0$ while the endpoint overlap tends to zero. All Gram products are positive at fixed $\epsilon$. A small but positive first coordinate in the boundary vector, chosen much smaller than $\epsilon^{l/2}$, gives the same warning. This is a spectral example, without the Wilson boundary restriction. On Wilson data one lower bound on the length is the sum of the angles over any finite partition of $[0,1]$, obtainable from the three partition functions for each pair of neighboring weights. A sum over budget rules out (6) at that size even if the box itself is cold.

## 4 · Filter the dynamics seen by the two cuts

[Rémondière, Lemmas 5.2–5.4 and Theorem 5.5, crediting Yates](https://doi.org/10.5281/zenodo.25687462) · [local polynomial filter](tools/heat-cut-filter.md)

**PROVED · Source.** Let $E_e$ redraw one link from its conditional law, $Q_e=1-E_e$, and $H_b=\sum_e Q_e$. This is a positive resampling generator, distinct from the physical Hamiltonian. The paper proves a three-dimensional criterion at $\beta\ge1$, even $n\ge4$. For
$$
 \gamma_0=\left(\frac{5.5\log(2048\beta^2 n^4)}{n-2}\right)^2\le1 ,
$$
a gap at least $\gamma_0$ on centered gauge-invariant functions at all pairs of weakened steps of the $n,2n,2n$ system gives its one-fold defect $\le1/8$. The slow-mode flux argument elsewhere in this paper loses its gain in dimension four, as Remark 4.7 explains. The factor $\beta^2 r^{d-4}$ has stopped decreasing in the block side $r$.

**CHECKED · Four-dimensional price.** Color each positive link by its direction and the parity of the sum of its transverse base coordinates. On even tori this gives eight classes, no plaquette containing two of one color. Let $\Pi_j=\prod_{e\text{ in }j} E_e$, $P=\sum_j\Pi_j/8$. The projections within a color commute. Put $H_j=\sum_{e\text{ in }j}Q_e$. In $\sum_j\|H_j f\|^2-\|H_b f\|^2$, nonadjacent cross terms enter nonpositively since their projections commute. Adjacent pairs share exactly one plaquette. For each plaquette the negative of the ordered cross sum is $\sum_{e\in p}\|Q_e f\|^2-\|\sum_{e\in p}Q_e f\|^2$. Every link is in six plaquettes. Thus
$$
 \sum_j\|H_j f\|^2\le\langle f,H_b(H_b+6)f\rangle .
$$
Apply Cauchy–Schwarz to $\langle g,H_b f\rangle=\sum_j\langle(1-\Pi_j)g,H_jf\rangle$ and take $f=(H_b+6)^{-1}g$. This gives $8(1-P)\succeq H_b(H_b+6)^{-1}$. If $H_b\ge\gamma$ on the centered physical subspace, there $0\le P\le t_0=1-\gamma/[8(\gamma+6)]$.

**CHECKED · Why the square root appears.** Set $F=S_0-E S_0$, $G=S_l-E S_l$, $d=l-1$. Each parallel update reaches at most one plaquette farther. In a product of at most $d$ updates, omit the factors outside the support reached so far. The retained factors are disjoint from $G$ before the last expansion and fix $G$ when moved across the inner product. Therefore $\langle G,p(P)F\rangle=\langle G,F\rangle$ for every polynomial of degree $\le d$ with $p(1)=1$. The time locations of the two supports are $[0,1]$ and $[l,l+1]$ on the time circle, so the distance bound used here holds even across the wrap. Use
$$
 p(x)=\frac{T_d(2x/t_0-1)}{T_d(2/t_0-1)},\qquad
 \theta=2\operatorname{arsinh}\sqrt{\frac{\gamma}{48+7\gamma}} .
$$
Here $T_d$ is Chebyshev's polynomial. On $[0,t_0]$ the price is $\operatorname{sech}(d\theta)$ and on $[0,1]$ it is at most one. The decay exponent for small $\gamma$ is of order $d\sqrt\gamma$. Each seam has $3(2D)^3$ plaquettes with defects in $[0,2]$, giving a standard deviation at most $24D^3$. A uniform resampling gap on the **diagonal** family therefore suffices if
$$
 24\beta D^3\sqrt{\operatorname{sech}(d\theta)}\le\arccos e^{-1/400}.
$$

**ARGUED · Prefer a test of just one observable.** Without any assumed gap choose $0<t_0<1$ freely, set $\theta=\operatorname{arcosh}(2/t_0-1)$ and $P_>=\mathbf1_{(t_0,1]}(P)$ on centered functions. Splitting the polynomial at $t_0$ and using translation by $l$ at equal cuts gives the sufficient budget
$$
 \beta\int_0^1\left(\|P_>F\|_2+\sqrt{\operatorname{sech}(d\theta)}\,\|F\|_2\right)dk
 \ \le\ \arccos e^{-1/400}.
 \tag{7}
$$
Use that translation interchanges $F,G$ and permutes the eight classes, including when $l$ is odd. This permits arbitrarily slow dynamics invisible to the cut. It replaces the whole resampling gap by a spectral **weight**. The integral in (7) is unproved. In particular (5) is a statement about functions of a single link conditioned on its neighbors. It gives no estimate for the spectral weight of a seam sum after many successive changes of those neighbors.

**CHECKED · Cheap way to reject a proposed $t_0$.** For any centered unit trial $v$,
$$
 \|P_>F\|\ge\left[|\langle v,F\rangle|-\|F\|
 \sqrt{\langle v,(1-P)v\rangle/(1-t_0)}\right]_+ .
$$
Project $v$ onto the complementary interval to see this. A family of slow modes with enough integrated overlap exhausts (7). An isolated bad value of $k$ need not do so. The threshold for a blanket gap is of order $\log^2(\beta D^3)/D^2$ with a large constant. A diffusive mode of rate $D^{-2}$ already spoils that particular shortcut.



## 5 · When one two-point function sees the whole spectrum

[Dave Goel, Theorem 2.1 and §3](https://doi.org/10.5281/zenodo.25684615) · [sign averaging](tools/rayleigh-signs.md)

**PROVED · Source.** On any finite graph take independent uniform unit spins in $\mathbb R^N$, $N\ge2$, tilted by $\exp\sum b_{xy}s_x\cdot s_y$, all couplings finite and nonnegative, zero external field. Let $U_I,U_J$ be two products of coordinates with disjoint nonempty sets of *labels*. Sites and coordinates can repeat. With total degree $n$,
$$
 |\operatorname{Cov}(U_I,U_J)|\le 64^n n!\,t,\qquad
 t=\max_{i\in I,j\in J}|E(s_{x_i,1}s_{x_j,1})|.
$$
This is the kind of estimate needed in the total-family argument above. With fixed degrees the constant does not change the exponential rate. In §3 the author uses separate inputs on the state and spin decay for the square lattice with $N\ge3$. **CITED.** These inputs and the Lee–Yang theorem used below have not been checked here.

**PROVED · The trick that preserves the sign.** Introduce $C_i=v_i\cdot s_{x_i}-\mathrm i s_{x_i,1}$ for real $v_i\perp e_1$, $|v_i|\le1$. Real coordinates have linear expansions in these letters of absolute coefficient sum one. The multiaffine $F=E\prod(1+z_i C_i)$ has real coefficients of size at most one. Polynomial Lee–Yang followed by a limit gives stability in the product of upper half-planes. Keep one label $a,b$ on each side and write $F=P+z_a A+z_b B+z_a z_b H$. At real values of the remaining variables this gives $AB-PH\ge0$ by the location of the root in $z_b$ as $z_a$ varies.

Use superscript $0$ for the product of the two marginal polynomials. Its Rayleigh difference is zero. Write $H-H^0=H'+d z_K$, $K$ the remaining $k=n-2$ labels, $z_K=\prod_K z_i$. The missing covariance is $d$. Rearrange to get
$$
 P d z_K\le (A-A^0)B+A^0(B-B^0)-(P-P^0)H^0-PH'.
$$
Set $z_i=\epsilon_i/2$ with independent fair signs. Average with the **nonnegative** weight $1+\operatorname{sgn}(d)\prod_K\epsilon_i$. After division by $2^{-k}$ the left side is at least $|d|/2$ for $k>0$. In each product on the right only equal or complementary subsets survive. With $c_j=64^j j!$, induction bounds each product after averaging in absolute value by
$$
 t\left[\sum_{s<k}\binom ks(1+2^{k-2s})c_{s+2}+(1+2^{-k})c_{n-1}\right] <t c_n/8
$$
for $t>0$. Indeed divide the bracket by $c_n$ and bound by $\sum_{j\ge1}(1+2^j)/(64^j j!)+2/(64n)$. The same non-strict bound applies at zero. Orthogonal invariance starts the induction at $n=2$. A raw absolute sum would count every pair of subsets.

**CHECKED · A six-face obstruction in the actual Wilson measure.** Take one elementary cube at $\beta=0$ on the four-torus with periods at least four. Orient its six faces outward and put $X_p=\operatorname{Tr}(U_p)/2$. Every nonempty proper subset has a boundary edge used once, so its product has mean zero. On the full surface each edge occurs in opposite orientations. Haar integration pairs indices at its two ends, giving $1/2$ per edge, leaving one free index per vertex. Hence
$$
 E\prod_{\partial\Box}X_p=2^{8-12-6}=2^{-10}.
$$
Every bipartition of the six faces has this nonzero covariance of products while **every cross pair has covariance zero**. The putative diagonal stable polynomial $E\prod_p(1-\mathrm i z X_p)=1-2^{-10}z^6$ has a simple root in the open upper half-plane. By continuity the root persists at sufficiently small positive coupling, even upon centering the $X_p$. The covariance comparison with a bounded prefactor fails uniformly down to zero as well. This is an obstruction to the bare plaquette version. **ARGUED.** Any repair needs a larger generating family or a geometry restriction, for example separated slabs with a boundary algebra. First demand that it accounts for the closed cube. A finite-degree covariance estimate alone still gives no spin decay input.


## 6 · How much rectangular information buys a cold cube?

[Jehu Lara project, Example 1.1, Theorem 3 and §4.2](https://github.com/Jehu-Lara/yang-mills/blob/bc369e13dcd7b5aea698e1e9a864f3cc8e2bb0cb/YP23/paper/cube-gap-long-slices.pdf) · [finite-window comparison](tools/rectangular-margin.md)

**PROVED · Why check the excess free energy separately.** Assume positive semidefinite transfer in every direction and permutation-invariant periodic partition functions. Let $f=\inf \log Z/V$, $\psi=\log Z-fV$, and $E(A)=\log\lambda_0(T_A)-f|A|$ for the three-dimensional slice $A$. Then
$$
 \psi(t,A)=tE(A)+\log(1+\epsilon(t;A)),\qquad
 \epsilon(t;A)=\sum_{j>0}(\lambda_j/\lambda_0)^t .
$$
Here $E(A)\ge0$ by sending $t$ to infinity. With $Z(n)=\sum_{j=1}^4 k^{n_j}$, integer $k\ge2$, the leading eigenvalue is $k$, and $1$ has multiplicity $\sum_{j\ne\mathrm{time}}k^{n_j}$. The gap and $E$ both equal $\log k$. The box defect $h_{N/2}\ge\log(9 k^N/4)$ grows. Some local weights in this example vanish. **CITED.** Theorems 1 and 4 give a more involved strictly positive model with a gap on cubes, failure of the cold test and no common gap on elongated slices. I have not checked its contour argument or replayed the reported formalization.

**CHECKED · A change to the proof of Theorem 3.** Suppose all slice triples with integer sides in $[s,X]$ have gap at least $m>0$ and $E(A)\le S=(1-\delta)m$, $0<\delta\le1$. Assume finite positive partition functions, positive leading eigenvalue, finite $f$, and let $N$ be even, $2s\le N\le X$. Set
$$
 B=\psi(s,s,s,s),\quad C_*=B+4(\log2+ms),\quad
 C'=C_*+m(s+1),\quad x=1-\delta/2 .
$$
This gives a variant with bounded error at fixed $mN$ as $m\downarrow0$, provided $B$ stays bounded and $\delta$ stays fixed.
$$
 h_{N/2}\ \le\ 2\left[\frac{2N^2S}{X-1}
       +\frac{x}{1-x^2}e^{C'-\delta m N/2}+e^{C'-\delta mN}\right].
 \tag{8}
$$

1. Replace the paper's bulk price $C_1s^4$ by the actual $B$. Peel a largest side $y$ down to $s$. Since $\epsilon(y;A)\le\exp[-m(y-s)+\psi(s,A)]$, induction on the number of nonminimal sides gives $\psi(n)\le S\max n+C_*$. Each peel costs at most $\log2+ms$, using $S\le m$.
2. Write $E(t)=E(N/2,N,t)$ and take $t_0=N$, $t_{j+1}=\lceil t_j/x\rceil$ up to the last $t_J\le X$. Read the same four-torus with either $t_j$ or $t_{j+1}$ as time. Dropping one nonnegative remainder and using step 1 on the other gives
$$
 t_{j+1}E(t_j)\le t_j E(t_{j+1})+\exp(C'-\delta m t_j/2).
$$
Here $S/x\le xm$ and the ceiling loses at most $m$ in the exponent.
3. Divide by $t_j t_{j+1}$, sum and multiply by $N^2$. The last term is bounded by $2N^2 S/(X-1)$ because $t_J\ge x(X-1)$. **Keep the coefficient** $N^2/(t_j t_{j+1})\le x^{2j+1}$. Summing this geometric series replaces the paper's $1/(1-e^{-\delta m/2})$. This controls $N E(N)$. The remaining $\log(1+\epsilon)$ when reading $(N/2,N,N,N)$ along a long side costs at most $e^{C'-\delta mN}$. Drop $\psi(N,N,N,N)\ge0$ to obtain (8).

**ARGUED · Scaling decision.** With spacing $a=L^{-k}$, suppose $m=c a$, $s=\lceil c_0/a\rceil$, fixed positive $c,c_0,\delta$, and $B$ bounded independently of cutoff. Take $N=2r/a$. First fix $r$ large to pay the two exponentials, then take $X=K N$ with fixed integer $K$ large to pay the first term. This implication only needs a **fixed physical window**, potentially enormous. The hypotheses include an actual rectangular gap on that window and control relative to the infinite-volume pressure. They are strong. Try this as a diagnostic if a proposed slice analysis already gives energy levels. A single slice with $E(A)\ge m$ kills its margin. A surface-order bound for $B$ by itself gives no useful conclusion. This is one way to tell whether an estimate of energy levels could ever feed the trace test.


## 7 · What positive frequency filters must cost

[OpenAI, family 387, paper 1, Lemma 6.7, p. 24](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/paper.pdf#page=24) · [sharp price for one frequency](tools/frequency-cost.md)

**PROVED · Source mechanism.** Suppose positive nodes $\gamma$ have prescribed positive integral multiplicities $m_\gamma$ and $\sum m_\gamma/\gamma^2<\infty$. Add an independent random displacement $\pm\pi/(2\gamma)$ with equal probability for each copy. The sum $X$ converges in mean square. Its bilateral Laplace transform has the factors $\cosh(\pi z/(2\gamma))^{m_\gamma}$. Thus convolving with its law preserves positivity and kills the requested derivatives at $\pm\mathrm i\gamma$. For exponential moments, bound $\log\cosh u$ by the smaller of $|u|,u^2/2$. Use the linear estimate near zero frequency and the quadratic estimate at high frequency. The paper applies this to a smooth majorant and scales it up to preserve a pointwise lower bound. The tool library already has the broader interpolation construction. The following lower bound tests the cost itself.

**CHECKED · Sharp one-frequency obstruction.** For any probability law $\mu$ with $\int e^{\mathrm i\gamma t}\,d\mu=0$, $\gamma>0$, and any $b\ge\gamma$,
$$
 \int e^{b|t|}\,d\mu(t)\ \ge\ \exp\!\left(\frac{\pi b}{2\gamma}\right).
 \tag{9}
$$
The two shifts above attain equality. Put $u=b/\gamma$, $y=\gamma|t|$. The supporting inequality is
$$
 e^{u(y-\pi/2)}\ge1-u\cos y .
$$
For $y\ge\pi/2$ use $-\cos y\le y-\pi/2$ and the exponential tangent. Otherwise write $v=\cos y$. Integration of $1/\sqrt{1-v^2}\le1/(1-v)$ gives $\arcsin v\le-\log(1-v)$. Thus the left side is at least $(1-v)^u\ge1-uv$, with the endpoint by continuity. Average. If the residual Fourier coefficient has modulus at most $\epsilon$, the same proof gives the right side of (9) times $1-u\epsilon$.

**ARGUED · Reject a proposed shortcut.** For a real-time projection with a fixed exponential localization price in lattice units, a frequency $\gamma\asymp D^{-1}$ already forces exponential expense in $D$. Near-zeros require a stated tolerance. A filter on positive Euclidean times with nonnegative weights cannot even cancel a single real mode $e^{-Et}$ at finite $E$. The Chebyshev filter in §4 uses signed coefficients with a locality identity. It evades this obstruction. Check the sign restriction and the units of $b$ before trying to import the arithmetic construction.

## 8 · Turn repeated approximate inequalities into exact positivity

[Same paper, Proposition 5.2, pp. 19–20](https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/paper.pdf#page=19) · [updated recurrence entry](tools/recurrence-positivity.md)

**PROVED · Source.** Take finitely many Hilbert-space curves $Z_g(t)$ uniformly approximable by vector trigonometric polynomials and a continuous real quadratic form $q$. Fix $W\ge1$ nondecreasing with divergent $\int_1^\infty dt/W(t)$ and $1/W\le b\le2/W$. Suppose every finite list of sufficiently late times with mutual separations at least $\Delta>0$ and arbitrary labels admits $\|e_i\|\le\epsilon(t_i)\to0$ such that
$$
 q\!\left(X_*+\sum_i b_i(Z_{g_i}(t_i)+e_i)\right)
       \ge-C\left(1+\sum_i W_i b_i^2\right)
$$
with the same $X_*,C,\Delta,\epsilon$ across lists. Then $q\ge0$ on the closed convex cone of the values of all curves. A trigonometric approximation lives on a compact phase torus, so returns within each fixed tolerance have bounded gaps. Choose separated returns. Their amplitudes have infinite total by monotonicity and the integral test. In successive stretches accumulate any prescribed finite proportions of amplitudes, up to bounded overshoots. The right side costs at most $C(1+2\sum b_i)$. Normalize by the square of the total amplitude, take large totals, then shrink the tolerance. Homogeneity finishes.

**CHECKED · Sharpness for the abstract implication.** When the integral converges, $Z(t)=1,\ q(x)=-x^2,\ X_*=e_i=0$ is a counterexample. Every separated list has total amplitude $\le2(1+\Delta^{-1}\int_1^\infty dt/W)$ so one fixed $C$ works, yet $q(1)<0$. A bounded observation window has the same defect.

**ARGUED · Concrete test missing in the existing entry.** At finite volume with pure point energy $H$ above the vacuum, take $Z_f(t)=e^{\mathrm i tH}f$ for centered $f$, and
$$
 q(f)=\langle f,(1-e^{sm}e^{-sH})f\rangle,\qquad s>0 .
$$
On an eigenvector of $H$ of positive energy $E$, the form is negative exactly when $E<m$. Truncating the spectral series proves uniform almost periodicity. It suffices to prove the list bound separately for each $f$ in a dense set of vectors, including their needed linear combinations. For the implication at that volume $C$ can grow arbitrarily with volume. **The threshold $m$ in physical units must survive.** Try the list bound on one light eigenvector first. On its phase returns the left side is negative quadratic in total amplitude. Pairwise or short-time estimates cannot pay this. There is no such list estimate here, and recurrence need not survive infinite volume. This example and the summable counterexample are the changes to the library entry.


## 9 · Test a proposed mass with signed observations at two distances

[Rivero repository, Codex note, §2](https://github.com/arivero/ym-gap/blob/8d7b39b38c9d981b76285a374a518e44193fc438/notes/wilson-profile.md) · [matrix test](tools/probe-edge.md)

**PROVED · Source for one probe.** Let the measured columns after common Euclidean evolution and centering be $V$, $X=e^{-sH}$ with $s>0$, and $B=V^*V$, $A=V^*XV$. A signed mixed reading can rise through cancellation. Keep the two autocorrelations as well. For a probe $Vo$ with $u=o^*Ao>0$ and proposed spectral support in $E\ge M$, put $q=e^{-sM}$, $\lambda=q^{-1}-1$. Besides $0\preceq A\preceq B$ one must have
$$
 B-A\succeq\lambda P,\qquad P=Aoo^*A/u .
 \tag{10}
$$
A common threshold for **all** columns would require $P=A$ in this test, meaning the stronger inequality with $A$ in place of $P$. These readings can reject an edge. Passing the test provides no positive lower bound on the spectrum beyond them.

**CHECKED · Several chosen probes at once.** Take a matrix $C$ selecting the probes, and set
$$
 P=AC(C^*AC)^+C^*A ,
$$
where $+$ is the Moore–Penrose inverse, including for dependent choices. This is $A^{1/2}$ times the projection onto the range of $A^{1/2}C$ times $A^{1/2}$. In particular $0\preceq P\preceq A$ and $PC=AC$. For any realization, $Y=V^*X\mathbf1_{[0,q]}(X)V$ satisfies $YC=AC$ and $Y\succeq YC(C^*YC)^+C^*Y=P$. Hence (10) follows. Conversely the positive matrix masses
$$
 \begin{array}{c|ccc}
 x&0&q&1\\ \hline
 \text{mass}&B-A-\lambda P & P/q & A-P
 \end{array}
$$
give exactly $B,A$ as zeroth and first moments. The last mass annihilates $C$. Taking square roots of the masses gives a realization on a direct sum. This proves sharpness in the closed interval model. Endpoints allow infinite energy or an extra zero mode as limits of readings. No claim of a Wilson realization follows.

**CHECKED · A small diagnostic.** Take $B=I$ and $A$ with diagonals $1/2$, off-diagonals $-1/4$. For $o=e_1$ the scalar reading allows $M\le\log 2/s$. The rank-one test gives $\lambda\le (1/2)/(o^*A(B-A)^{-1}Ao)=3/7$, so $M\le\log(10/7)/s$. A common threshold has $M\le\log(4/3)/s$. The three different answers distinguish one reading, a specified probe with supporting measurements, and all measured directions. **ARGUED.** Apply (10) to proposed Wilson-word detectors with the same reflection plane, bare parameters and evolution. A negative quadratic form is a rejection certificate. A hidden low state orthogonal to the columns changes neither matrix.

## 10 · Approximate the transfer kernel with a *relative* error

[Wilson Gram note, §§1–3 and Trace bounds](https://github.com/adambetka2/solved-conjectures/blob/2b9874b515ca8f6fd8381b28f19ff91f212fc128/yang-mills/proofs/wilson-gram/PROOF.md) · [trace certificate](tools/relative-wilson-gram.md)

**PROVED · Source.** On a spatial torus of side $2D$ there are $n=3(2D)^3$ spatial links. For each temporal comparison of unit quaternions $u,v$ replace $e^{\beta u\cdot v}$ by
$$
 k_d=e^{-\beta}\sum_{j=0}^d \frac{\beta^j(1+u\cdot v)^j}{j!},\qquad
 \rho=\frac{(2\beta)^{d+1}}{(d+1)!},\quad q=(1-\rho)^n.
$$
For integer $d\ge0$, $d+1\ge4e\beta$, the relative remainder is at most $\rho\le2^{-d-1}$. This uses a nonnegative Taylor argument at every pair, including antipodes. The shifted inner product is a Gram kernel on $(1,u)$. Tensor, include both spatial half-weights, average over gauge transformations and keep the Wilson normalization consistent. The resulting finite feature kernel $A$ satisfies $qK\le A\le K$ pointwise. The same relative bracket on a chain of length $j$ becomes $q^j Z(j)\le\operatorname{tr}G^j\le Z(j)$ for its feature Gram matrix $G$. This multiplication uses pointwise positivity. An operator norm error alone has no trace guarantee in large dimension.

**CHECKED · Price for the lane's geometry.** For $U=2\log\operatorname{tr}G^D-\log\operatorname{tr}G^{2D}-2D\log q$,
$$
 0\le U-h_D\le-4D\log q\le192D^4\,2^{-d-1}.
 \tag{11}
$$
Thus $d+1\ge\max(4e\beta,\log_2(192D^4/\epsilon))$ buys error $\epsilon$. A strict inequality has a finite certificate at fixed box size. The note's other numerical test uses different proportions and a different threshold. I do not import them.

**CHECKED · Exact reduction of the feature list.** Instead of enumerating ordered tensor words, collect monomials in four coordinates. On $S^3$ replace $u_4^2$ by $1-u_1^2-u_2^2-u_3^2$. The list per link has at most
$$
 \binom{d+3}{3}+\binom{d+2}{3}
$$
entries, according as $u_4$ is absent or occurs once. If the old feature vector equals $L$ times this monomial vector, use $(L^*L)^{1/2}$ on the latter. This preserves the entire kernel before tensoring and gauge averaging. The matrix $L^*L$ can be accumulated from multinomial weights and reduced polynomials without forming all words.

**ARGUED · Stop test.** The new count is still exponential in $n$. A rank truncation that discards small singular values has to control their total thermal contribution or restore a relative kernel bound. Test two proposed local contractions on antipodal link values and at the lowest assigned cut coupling. Any negative approximant or lower ratio falling short of the promised factor invalidates the chain multiplication. Even an exact compression at fixed $D$ leaves the sign of the physical-scale inequality open.


## 11 · Match detours by their visits, then average the rotations

[Rémondière, Theorem 1.1, §§3, 6](https://doi.org/10.5281/zenodo.25694870) · [detour averaging](tools/equal-visits.md)

**CITED · Result and qualification.** For periodic spatial limits of isotropic SU(2) with spatial dimension $d\ge2$, one periodic time step and $\beta\ge1$, the paper gives a spatial covariance bound $e^{-c_d t/\beta}\|F\|_2\|G\|_2$ for local observables at separation $t$ across a coordinate plane, at least one odd under time reflection. This includes a spatial transfer bound in the odd sector. The constant printed for $d=3$ is about $7.39\cdot10^{-26}$. The time period is essential.

**PROVED · Reusable step.** In this geometry the time link has a scalar component and a three-vector transported by conjugation $R(g)$. An open path in a positive expansion can have large weight even when it wanders. At the first entry into a small rectangle on that path, use adjacent squares, with holonomies $g,h$ based at the entry. Pad the two boundary loops and their concatenation with backtracks. The three eight-step words in (3.2) have the **same site visits**, with multiplicities $1,2,2,1,1,1$. Their insertions therefore have the same weight in the source expansion. Pair even initial runs of these words with the three odd runs obtained by prepending one. Removing the first word in the odd case recovers the unique representative. This is what permits averaging in a fixed class even on a path with returns.

The average is $M=(1-3p)I+p[R(g)+R(h)+R(hg)]$. Suppose $0<p\le1/3$ and each imaginary quaternion vector has distance at least $\eta$ from the other's line. The smaller nonzero eigenvalue of their sum of outer products is at least $\eta^2/2$ by determinant divided by trace on their plane. Since $|(I-R(g))v|^2=4|\operatorname{Im}g\times v|^2$, the two losses for a unit $v$ sum to at least $2\eta^2$. Apply the variance identity for a convex combination of unit vectors. Pair the identity with both middle terms and the last term with both middle terms. In the second pair conjugating $h$ by $g^{-1}$ preserves the separation. Thus
$$
 1-\|Mv\|^2\ge2p(1-2p)\eta^2,\qquad
 \|M\|\le e^{-p\eta^2/3}.
$$
The paper pays separately for large occupation numbers, which suppress $p$, and alignment, which suppresses $\eta$. Its scalar mass bound after summing loops is essential to both payments.

**PROVED · A sign that survives integration.** For time period at least three, use two loops with holonomies $X,Y$ and put $A=\chi(XY), B=\chi(XY^{-1}), C=\chi(X)\chi(Y)$ in the fundamental representation. A specific sequence of pairings gives a positive factor times
$$
 E(AB)E(BC)E(CA)\,E(C^2)^{N_t-3}.
$$
For independent Haar holonomies $A+B=C$ and all three second moments equal one. The first three factors are $-1/2,1/2,1/2$. At fixed finite coupling, choose long loops meeting only at their base. On each retain many pairwise plaquette-separated links. Given the rest each admits a fixed positive Haar fraction and one such draw on each loop makes the holonomies independent Haar. The exceptional probability goes to zero with length, preserving strict negativity on sufficiently large finite tori. Taking absolute values diagram by diagram loses the source's normalization. This is the first test of a proposed regrouping.

## 12 · Different time slices can contract a single detour

[Hand calculation motivated by §6 of the same paper](https://doi.org/10.5281/zenodo.25694870) · [two-slice estimate](tools/two-slice-angles.md)

**CHECKED · A different four-dimensional local estimate.** On the actual four-dimensional periodic Wilson torus, periods at least four, fix congruent spatial plaquettes on two distinct time slices with holonomies $g,h$. Use the transport $D(g,h)v=g v h^{-1}$ on real quaternions. For any $0\le p\le1$ let $M_p=(1-p)I+pD(g,h)$. Write $\alpha,\alpha'\in[0,\pi]$ for their class angles, so $\cos\alpha=\operatorname{Re}g$. Conjugating each factor to its own complex circle splits the real four-space into two planes with angles $\alpha\pm\alpha'$. Thus
$$
 \|M_p\|^2=1-4p(1-p)\sin^2((\alpha-\alpha')/2).
 \tag{12}
$$
The difference gives the larger cosine because $\sin\alpha\sin\alpha'\ge0$. For identical time slices this loses all contraction. For distinct slices bad alignment is rare even conditional on all links but one.

**CHECKED · A uniform density bound.** Keep one edge of the first face free, all else fixed. Multiplication on the two sides and possible inversion are Haar isometries, so $g$ has spherical density proportional to $e^{k\cdot g}$, $|k|\le6\beta$. Write $g=(\cos t,\sin t\,\omega)$ with $\omega\in S^2$. After pairing opposite directions, its angle density is a mixture of normalized densities proportional to
$$
 w(t)=\sin^2 t\, e^{a\cos t}\cosh(b\sin t),\qquad |a|,|b|\le6\beta .
$$
Let $t_*$ be a maximum. Reflect about $\pi/2$ if necessary, so $t_*\le\pi/2$. The logarithmic derivative gives $2\cos t_*\le6\beta\sin^2 t_*$, since $b\tanh(b\sin t_*)\ge0$. In particular $\sin t_*\ge c/\sqrt{1+\beta}$, also when $\cos t_*\le1/2$. On an interval of radius $c/(4\sqrt{1+\beta})$ around the maximum, $\sin t$ stays comparable from below. On this interval
$$
 (\log w)''\ge -2/\sin^2 t-|a|-|b|\ge-C(1+\beta).
$$
The term from differentiating the hyperbolic tangent is nonnegative. Integrating across the interval bounds the normalized maximum by $C\sqrt{1+\beta}$. This works for every component and hence their mixture. Consequently
$$
 \Pr\{|\alpha-\alpha'|\le u/\sqrt{1+\beta}\mid\text{other links}\}\le C u .
 \tag{13}
$$
No conditional independence of the full time slices is used.

**CHECKED · Adaptive version.** Fix a translation to the next time slice, a bounded-degree adjacency of bounded range on the first faces, and one root. Over paths of $n$ distinct first faces take the supremum of the norm of products of $M_{p_i}$ interleaved with arbitrary norm-one transports. The $p_i$ may be chosen using the field within $[p_0,1-p_0]$, $0<p_0\le1/2$. Its expectation is at most
$$
 C_0\exp[-c_0 n/(1+\beta)] .
 \tag{14}
$$
Indeed any half-bad path has a fixed positive fraction of mutually link-disjoint pairs of faces by finite packing. For a fixed subfamily condition out one link at a time in (13). Other events are measurable without it. Union over the path and the subsets as in §2, choosing $u$ small enough, costs $O(e^{-c n})$. Otherwise at least half the factors contract by (12) and $\sin(v/2)\ge v/\pi$ for $0\le v\le\pi$. The constants depend on $p_0$ and the geometry. Packing can be restricted to a positive fraction of distinct sites on paths with returns, provided the choices are indexed by a connected set of bounded entropy.

**ARGUED · Decision.** This isolates a useful geometric input even at long time period. It controls products of **averages**. It does not say that the signed physical expansion equals such a product with affordable remainder. For two congruent sheets with equal spatial holonomies $M_p$ has norm one. For distinct sheets the sign in §11 still defeats the direct expansion. Demand a positive or absolutely controlled grouping of the three-loop example *before* investing in a path enumeration. The same physical-scale warning as for (5) applies. A uniform gain of order $1/\beta$ per lattice step across the entire theory would be much too strong.


## 13 · Compare two opposite slices with their own product law

[Sharp comparison](tools/slice-product.md) · [motivation from the two cuts in §3](https://doi.org/10.5281/zenodo.25687462) · earlier library entries on slice affinity and stopped pairing

**CHECKED · Hand derivation.** There is a way to dispense with the artificial boundary vectors of §3. Let $K(x,y)$ be the nonnegative kernel of $T^{D/2}$ for even $D$, $a=K/\|K\|_{\rm HS}$ and $J(x,y)=a(x,y)^2$ the **joint law of two opposite spatial slices of the actual periodic field**. Here and below densities are relative to the two product Haar references. Write $\mu$ for either marginal, $R=\mu\otimes\mu$ and $A=\int\sqrt{JR}$. Then
$$
 A^4\le e^{-h_D}\le A^{4/3},\qquad
 \frac43(-\log A)\le h_D\le4(-\log A).
 \tag{15}
$$
This holds for any nonzero nonnegative symmetric Hilbert–Schmidt kernel, with $e^{-h_D}$ replaced by its normalized fourth trace. The exponents are sharp. The density is the pointwise square, while the trace uses operator powers.

Here is the short proof. Put $b=\sqrt\mu$, $\sigma=\|a\|_{\rm op}$ and $B=\operatorname{Tr}a^4$. The trial $b$ is a unit vector, so $A=\langle b,a b\rangle\le\sigma\le B^{1/4}$. On the other hand, the kernel of $a^3$ is the pairing of two rows with the middle operator $a$. Thus $a^3(x,y)\le\sigma b(x)b(y)$. Pair with $a\ge0$ to get $B\le\sigma A\le B^{1/4}A$. No uniform estimate on the smallest value of $K$ was used.

**CHECKED · Two tests of sharpness.** In two-state counting measure let $a$ have orthonormal eigenvectors $(1,\pm1)/\sqrt2$ with eigenvalues $\sqrt{1-\epsilon},\sqrt\epsilon$ for $0<\epsilon<1/2$. Then $A=\sqrt{1-\epsilon}$ and $B=(1-\epsilon)^2+\epsilon^2$. The ratio $(-\log B)/(-\log A)$ tends to $4$. With the same eigenvalues in the coordinate basis, $A=(1-\epsilon)^{3/2}+\epsilon^{3/2}$ and the ratio tends to $4/3$. Tiny positive off-diagonal perturbations followed by normalization approximate the latter example. This also distinguishes weak correlations across a bulk of states from a rare persistent label.

**ARGUED · Concrete implication.** $A\ge e^{-1/400}$ suffices. $A<e^{-3/400}$ rejects the box. A projection of the slices onto gauge-invariant records can **reject** by the latter test, since marginalization only increases affinity by Cauchy–Schwarz. For a binary record with joint table $p_{ij}$ and common probabilities $p_i$, just sum $\sqrt{p_{ij}p_i p_j}$ over the four entries. Passing this test on finitely many records does not certify the full affinity. A rare shared Bernoulli label has finite small cost even at perfect agreement. The corresponding logarithmic likelihood under the product law can be infinite. This is why the bounded variant in §14 matters.

## 14 · Pay only for a change that sees both boundaries

[Bridge estimate](tools/bridge-rectangle.md) · [Rémondière, Lemma 5.1](https://doi.org/10.5281/zenodo.25687462) · library entries on stopped pairing and swap affinity

**CHECKED · Precise new target.** Take two independent draws $(x,y),(x',y')$ from $J$ in §13. Inside a single **half** of the time circle pin its two end slices to $x,y$. Choose *any* step of this bridge. Set $l=D/2$, choose integers $a,b\ge0$ with $a+b=l-1$ and let
$$
 K_k(x,y)=(T^a T_k T^b)(x,y),\qquad
 S_k(x,y)=E_k\left[\sum_{p\ \mathrm{on\ the\ chosen\ step}}d_p\,\middle|\,x,y\right].
$$
Here the conditional expectation is in the bridge and the altered step is the one used in §3. With $[\![F]\!]=F(x,y)+F(x',y')-F(x,y')-F(x',y)$ define
$$
 W=-\beta\int_0^1[\![S_k]\!]\,dk .
$$
The outside law is always $J\otimes J$, including for small $k$. The two crossed evaluations use independent ends with marginal law $\mu$. A bounded expectation now measures the entire defect.
$$
 \boxed{\quad 1-e^{-h_D}= E_{J\otimes J}[1-\operatorname{sech}W],\qquad
 \tfrac13 E\min(1,W^2)\le1-e^{-h_D}\le E\min(1,W^2/2).\quad}
 \tag{16}
$$

1. $\partial_k\log K_k=-\beta S_k$ by finite-volume differentiation. The deleted step has rank one. Hence $[\![\log K_0]\!]=0$, giving $W=[\![\log K]\!]$ exactly. Moving the step changes the integrand and leaves the signed integral fixed. No inverse of a sampling density appears.
2. Write $P=J\otimes J$ and let $Q$ swap the two final slices. Then $W=\tfrac12\log(P/Q)$, so $\sqrt{PQ}=\tfrac12(P+Q)\operatorname{sech}W$. The swap changes the sign of $W$ and preserves its absolute value. The integral of $\sqrt{PQ}$ is the four-cycle $\operatorname{Tr}K^4/\|K\|_{\rm HS}^4$. This recovers the earlier swap formula with a bounded charge **on the original samples**. The new ingredient is its expression through the conditional cut means in step 1.
3. For $z\ge0$ the derivative of $1-\operatorname{sech}z$ is at most $z$. Also $\cosh z\ge1+z^2/2$ gives $1-\operatorname{sech}z\ge z^2/(2+z^2)$. These imply the displayed bounds.

**CHECKED · A sufficient bound using one pair at a time.** Use $M=(J+R)/2$, now on **one** pair of boundary fields. For each $k$ choose any square-integrable sum $f_k(x)+g_k(y)$, measurable in $k$. With finite integral set
$$
 d=\beta\int_0^1\|S_k-f_k-g_k\|_{L^2(M)}\,dk .
$$
Then
$$
 d\le \sqrt{1-e^{-1/400}}\quad\Longrightarrow\quad h_D\le1/100 .
 \tag{17}
$$
Indeed $z=(J-R)/(J+R)$ is orthogonal in $M$ to every one-end function, since both laws have the same marginals. Moreover $\operatorname{arctanh}z=\log K$ up to one-end terms. Therefore
$$
 \|z\|_2^2\le E_M[z\operatorname{arctanh}z]
 =-\beta\int_0^1 E_M[z(S_k-f_k-g_k)]\,dk\le\|z\|_2 d .
$$
Finally $A=E_M\sqrt{1-z^2}\ge1-\|z\|_2^2$, and (15) finishes. One can subtract one-end terms **after** integrating in $k$ as well, retaining cancellations in $k$. The finite Wilson kernels are smooth and strictly positive on compact spaces, so these logarithms and conditional versions exist. No lower bound uniform in volume enters.

**ARGUED · First calculation to commission.** Try (16) first. Call $b_*=1-e^{-1/100}$. It suffices to find an event $G$ on two ordinary periodic samples with
$$
 \Pr(G^c)+\tfrac12 E[\mathbf1_G W^2]\le b_*.
$$
For example, $\Pr(G^c)\le1/250$ and $E[\mathbf1_G W^2]\le1/100$ suffice, with room to spare. Seek local expansions of the **four-term difference** of the pinned expectations. Terms reaching only one boundary cancel identically, including arbitrarily large surface terms. On the remaining terms, test whether exceptional branches can be restricted to a sparse set controlled by (2). The crossed bridge is a different conditional measure. Transferring (2) to its interior without a comparison is an error. If absolute-value expansions inflate with boundary area, retain the signed integral or stop. A lower bound $\Pr(|W|\ge w)(1-\operatorname{sech}w)> b_*$ already rules out the target at that size. The same test on any fixed fraction of starting points is valid only if the sampling weights are retained.

**CHECKED · Why both versions are here.** Take the positive perturbation of the rare-label example in §13. For fixed small label probability the box defect can stay small while the off-diagonal kernel tends to zero. The product law still draws mismatched labels with positive probability. A squared log-ratio estimate can then diverge even after one-end subtraction, because the rectangular difference diverges on a set of fixed positive measure and removes any such subtraction. The bounded cost in (16) stays finite. Thus a bad value of (17) need not be bad physics.


**CHECKED · A bounded test on just one pair, with a converse.** In fact there is a way to keep the robustness of (16) when fitting one-end terms as in (17). Put $\ell(t)=1-\operatorname{sech} t$, $U=-\beta\int_0^1 S_k\,dk$ and
$$
 \mathcal E=\inf_{f,g} E_M\ell\big(U(x,y)-f(x)-g(y)\big).
$$
The infimum is over measurable real functions on one slice each. Neither the partition function nor the marginal density is needed to evaluate the loss for a trial fit. Then
$$
 \boxed{\quad \mathcal E\le 1-A\le 1-e^{-h_D}\le 16\mathcal E .\quad}
 \tag{17a}
$$
For the first inequality use $\frac12\log(J/R)$ as the residual. This is allowed since $U=\log K-\log K_0$ and the discarded terms separate. The identity $M\operatorname{sech}(\frac12\log(J/R))=\sqrt{JR}$ now suffices. The middle inequality follows from (15). For the last, $\sqrt{\ell(t)}$ is increasing and concave on $t\ge0$. Its right derivative is $\cosh(t/2)/(\sqrt2\cosh^{3/2} t)$, which is decreasing. Thus this even function is subadditive. The four fitted terms cancel in the rectangle. Apply subadditivity and square using Cauchy–Schwarz. Each of two uncrossed terms has law $J$, each of two crossed terms law $R$, giving the factor 16. Take the infimum. In particular a trial loss $\le (1-e^{-1/100})/16$ suffices. This gives a bounded scalar fitting problem with a fixed numerical tolerance at every cutoff.

**CHECKED · Why both types of pairs matter.** Take $N$ equally likely labels and $J=(1-\epsilon)\operatorname{diag}(1/N)+\epsilon R$ with $R_{ij}=1/N^2$. Choose $K=\sqrt J$ entrywise and take $\epsilon\downarrow0$ at fixed $N$. Then $B\to1/N$. A constant fit on the diagonal costs at most $\epsilon$ under $J$. A different constant fit off the diagonal costs at most $1/N$ under $R$. Each one-law test can therefore miss almost the full defect. Use the *same* functions in the two halves of $M$. **ARGUED.** A useful first ansatz is the sum of the two one-sided free energies obtained by leaving the other end free. Large one-sided surface terms may then cancel before any estimates. Even perfect fit quality on typical unshuffled data alone would carry little weight.

**CHECKED · Avoid a vacuous empirical fit.** The infimum in (17a) is for the population law. In continuous data a finite list of unrelated pairs almost surely has distinct first coordinates. An arbitrary $f$ can memorize all the values with $g=0$. For a finite diagnostic, keep the whole rectangle together. Around it every additive fit sums to zero with alternating signs, so at least one residual has magnitude at least $|W|/4$. Alternatively fix the functions before drawing the test pairs. Neither diagnostic by itself is a uniform theorem.

## 15 · Compare every Gibbs update with one joint transport

[Rémondière, Theorem 2, Corollary 3, Remarks 4 and 7, Example 16](https://doi.org/10.5281/zenodo.25683381) · [entropy comparison](tools/gibbs-movement.md)

**PROVED · Source, compact case.** On a finite product of connected compact Riemannian manifolds without boundary take $\mu\propto e^{-V}dx$, $V\in C^2$. Write $x^{i\to y}$ for replacing just coordinate $i$ of $x$ by $y_i$. Assume
$$
 V(y)-V(x)-\sum_i[V(x^{i\to y})-V(x)]\ge-\kappa\,d(x,y)^2/2,\quad \kappa\ge0.
$$
This ignores every one-coordinate potential, even a large nonconvex one. Let $F$ denote relative entropy to $\mu$, and $D_i(\nu)$ its decrease on redrawing coordinate $i$ from its conditional law. For two laws of finite relative entropy,
$$
 \sum_i D_i(\nu)\ge F(\nu)-F(\nu')-\tfrac\kappa2 W_2^2(\nu,\nu').
$$
The updates on the left are all applied to the same initial law. If $F\le I/(2\rho)$ for Fisher information $I$ and $\rho>0$, then $\sum D_i\ge\rho F/(\rho+\kappa)$.

**PROVED · Mechanism.** Take the optimal transport to $\nu'$ and apply just its $i$-th coordinate. The complement is unchanged. The true conditional redraw minimizes entropy among laws with this complement, so the partial transport gives a lower bound on its gain. The joint Jacobian in flat space is a positive Hessian. The partial maps have its diagonal block determinants. Their product dominates the joint determinant by Fischer's inequality. One proof compares elimination pivots. Restricting an earlier minimizing vector to lie within one block can only raise the pivot. On a product manifold the extra exponential-map factors are block diagonal and cancel in this comparison. **CITED.** Change of variables, optimal-map regularity and almost-everywhere invertibility enter here. The source justifies partial invertibility using conditional optimal plans in the reverse direction.

**CHECKED · How the constant emerges.** Minimize $F(\nu')+W_2^2(\nu,\nu')/(2s)$ and call the minimum $e_s$. The paper's Euler equation at a minimizer gives $I=W_2^2/s^2=-2e'_s$ a.e. Then $e_s\le-(1/\rho+s)e'_s$, so $(1+\rho s)e_s$ is nonincreasing from $F(\nu)$. At $s=1/\kappa$ one obtains the stated fraction. Take the limit for $\kappa=0$.

**CHECKED · The precise four-dimensional cost.** Along two distinct unit link variations the mixed derivative of one normalized plaquette trace has modulus at most one, by quaternion norm multiplicativity. Each link touches six plaquettes of three other links each. Telescoping the coordinate changes along geodesics and using $2ab\le a^2+b^2$ gives $\kappa=18\beta$, also for weakened cuts. Use the eight classes of §4 as coordinates. The uniform random class update contracts entropy by a factor at most $1-\rho/[8(\rho+18\beta)]$. More directly, expand the entropy sum at density $1+\epsilon f$ for bounded centered $f$. The quadratic term in $D_i$ is $\|(1-\Pi_i)f\|^2/2$. Thus $P$ in §4 has upper edge $t_0\le1-\rho/[8(\rho+18\beta)]$ off constants. This does not require an additional factor from comparing individual and parallel redraws.

**ARGUED · Fast rejection.** The logarithmic Sobolev constant must apply to the full law used in the theorem. A one-link estimate leaves the collective modes unchecked. Test the ratio of the global Dirichlet form to variance on long-wavelength gauge-invariant functions. An upper bound too small for the cost in §4 defeats this sufficient route. For a variance-only argument the paper points to [Yates's stronger comparison](https://doi.org/10.5281/zenodo.25552566). The entropy transfer earns its place if entropy is independently controlled, for instance on bridge interiors with specified ends. No estimate uniform in those ends is supplied.

## 16 · An exact all-or-none rule for one gauge integral

[Viet Dang, Lemma 7, §3.1](https://doi.org/10.5281/zenodo.25685075) · [exterior powers](tools/haar-exterior.md)

**PROVED · Source.** Let $\xi_1,\ldots,\xi_k,\eta_1,\ldots,\eta_k$ be Grassmann generators. For normalized Haar on $\mathrm{SO}(k)$,
$$
 \int\exp\!\left(\sum_{i,j}\xi_i O_{ij}\eta_j\right)dO=1+\prod_{i=1}^k\xi_i\eta_i .
$$
Set $\eta'=O\eta$. The commuting square-zero pairs $\xi_i\eta'_i$ turn the exponential into a product. For a nonempty proper choice of rows, flip the sign of one chosen and one unchosen row. Haar is unchanged and the term changes sign. On all rows the exterior action gives determinant one with the same Grassmann reordering sign on both sides. **CITED.** The paper uses this to encode finite Ising networks by a ring construction with a Majorana field at infinite gauge coupling for even $k$. It reports formal checks. I have not replayed them.

**CHECKED · Transfer and its failure.** The same rule holds for a compact group acting with determinant one and no invariant vectors in any intermediate exterior power. Haar averaging projects onto invariants, and the minors in the expansion are precisely those exterior matrix coefficients. This works for a single SU(2) fundamental doublet. It can fail as soon as a link carries two copies. In $\mathbb C^2\oplus\mathbb C^2$ the wedge of the two basis vectors in the first summand is an invariant of intermediate degree two. In the Wilson expansion the very first mixed matrix integral $\int U_{ij}\overline{U_{kl}}\,dU=\delta_{ik}\delta_{jl}/2$ survives. A plaquette weight also changes the one-bond law. **ARGUED.** Use the rule to check proposed representations before estimating a polymer expansion. It cannot erase repeated link occupations in the physical Wilson system.


## 17 · From separated patches to a trace bound without worst-case pins

[K. Hübner, Lemmas 3 and 6, pp. 3–5](https://hexagonmath.org/2612.09449v1) · [local information test](tools/patch-information.md)

**PROVED · Source reduction.** For the critical nearest-neighbor three-dimensional Ising ferromagnet on a long cylinder of transverse width $W$ with free or periodic sides, let $P$ be the stationary layer chain obtained by conjugating the transfer by its Perron vector and dividing by the leading eigenvalue. Write $\pi$ for its stationary law. **CITED.** The source uses a ratio estimate for separated assignments that remains valid with earlier sites fixed. **PROVED.** Partition a layer into a bounded number of patches small relative to $W$. Reveal each patch in order conditional on the other layer at distance $W$, retaining all earlier assignments. A bound above and below for each conditional ratio multiplies to
$$
 0<c\le P^W(u,v)/\pi(v)\le C .
$$
The upper bound on the diagonal summed with weights $\pi(u)$ gives $\operatorname{Tr}P^W\le C$. Subtract the rank-one kernel $c\pi$ and divide by $1-c$ to get a stochastic matrix. Off constants the norm is at most $1-c$ for $P^W$ by reversibility. Thus trace and gap come from different halves of the same estimate. The paper's critical model has a gap of order $1/W$. An order-one comparison at fixed aspect ratio alone cannot imply a positive infinite-volume mass.

**CHECKED · Use average conditional information for the periodic Wilson problem.** Let $X,Y$ be the two complete spatial slices of §13. Partition the spatial links of $Y$ by their base points into $4^3=64$ cubes of side $D/2$. Call the blocks $Y_i$, the previously revealed ones $H_i$. In the graph of all links with common-plaquette adjacency, take $S_i$ to be all links at graph distance $\lfloor D/4\rfloor$ from block $i$. For even $D\ge4$ this separates the block from $X$. Each Wilson factor lives on a clique. After conditioning on the shell the inside and outside variables are independent, and fixing individual earlier links on either side preserves the factorization. Consequently, in natural units of information,
$$
 h_D\le2I(X;Y)
      =2\sum_i I(X;Y_i\mid H_i)
      \le2\sum_i I(S_i;Y_i\mid H_i).
 \tag{18}
$$
The first inequality follows from (15) and $\log A=\log E_J\sqrt{R/J}\ge-\mathrm{KL}(J\|R)/2$. The equality is the entropy chain rule. The last inequality is conditional data processing, valid even if some shell links were revealed earlier. All costs are averaged with the **actual periodic law**. There is no extra cost for each of the $O(D^3)$ links of the slice. The interiors and the shells are still very large.

**ARGUED · Test first at fixed shape.** A mean conditional information of at most $1/12800$ per block would suffice, in nats. Seek a bound in terms of the physical distance to the shell, with the block diameter a fixed multiple of this distance. Compare the first block with the last, where nearby pins abound. A provable lower bound $>1/200$ for even one shell cost rejects this sufficient criterion at that size. This need not reject the box, since observing a whole surrounding shell is stronger than observing the far slice.

**CHECKED · Why earlier pins cannot be dropped.** Let two independent fair signs be the two blocks of $Y$ and take $X$ to be their product. Each separate mutual information is zero, but the second conditional one is $\log2$. In a gauge system, global information could likewise be stored jointly across a cut. Statements about a fixed finite list of unconditioned plaquettes cannot replace (18).


## What I would try, in order

**ARGUED.** The first three tests use the original periodic law as their sampling law. In all six tests the physical integer $r$ has to be fixed before taking the cutoff subsequence. A failure on one finite box concerns that box. Excluding the lane's goal would require failure eventually at every fixed $r$.

| Order | Start here | First calculation | Where to stop |
|---|---|---|---|
| 1 | [§14](tools/bridge-rectangle.md) | Center one cut halfway along the half-cylinder. Subtract the two free-end costs. Bound the **same** residual on intact and shuffled pairs by (17a), or use (16) directly. | The bounded tail test after (17) rejects the size. A large untruncated second moment alone does not. |
| 2 | [§13](tools/slice-product.md) | First compute the population two-by-two table of a binary slice observable. For instance split at the median of a fixed smeared magnetic energy. | An affinity below $e^{-3/400}$ rules out the box. A table above it leaves the unobserved modes open. |
| 3 | [§17](tools/patch-information.md) | Compare conditional shell information for the first and last of 64 patches of spatial links. | One cost above $1/200$ nats consumes the whole shell allowance. |
| 4 | [§2](tools/sparse-plaquette-paths.md) | Test a single local expansion for the part of the contrast reaching both ends. Identify exactly what is conditioned on. | An uncontrolled environment covariance or a need for full holonomies ends this use of (5). |
| 5 | [§3](tools/diagonal-seam.md) | Estimate the integrated square root of the covariance with the two altered strengths equal. | If the surface vector is nearly orthogonal to the long transfer kernel, the comparison pays too much. |
| 6 | [§4](tools/heat-cut-filter.md) | Project one slow trial onto the centered cut action in the equal-strength law. | Integrated overlap alone can disqualify a proposed cutoff in (7). |

**ARGUED · How to interpret success.** Even a uniform positive answer to one of the sufficient tests would supply the specified box input only under the stated hypotheses. It would leave the construction, matching of local observables, nontriviality, spectrum and other groups to be accounted for in the full argument. The negative tests are often cheaper. Compare *joint laws* before spending effort on a correlation inequality for the wrong pair of observables.

## Nearby results that change the diagnosis

**CITED · Different physical parameters.** The following are source claims, without a check of the complete proofs. In each case the last column is my reason for keeping the estimate out of the six.

| Source | Claim or setting | Missing transfer |
|---|---|---|
| [Rémondière, frozen doublet](https://doi.org/10.5281/zenodo.25688860) | In dimensions three and four at large $\beta$, a rate at least $c\sqrt{K/\beta}$ for $C\log(\beta+K)\le K\le\beta$ on sufficiently large periodic sections | Pure gauge theory would require removing $K$ all the way to zero. Both the range and rate fail that test. |
| [Frozen adjoint field](https://doi.org/10.5281/zenodo.25694944) | Three dimensions, Villain weight, $K\ge C\beta^5$ | The dimension, plaquette law and added field all matter. |
| [Slab stiffness](https://doi.org/10.5281/zenodo.25694703) | Two pinned faces at separation $s$, stiffness bounded by $\beta/s+Cs\log^6(2+\beta)$ on the stated bases. Reinforced spatial planes enter the area law. | The periodic law has neither the pinned faces nor the reinforcement. |
| [One time step](https://doi.org/10.5281/zenodo.25699497) | Decay within either ordered state in two infinite spatial directions at temporal period one | A statement within a phase misses transitions between phases and the needed growing time extent. |
| [Amit Chai, ladder](https://doi.org/10.5281/zenodo.25682793) | A gap at least $c\sqrt t$ for a Hamiltonian $-\Delta+t\sum_p d_p$ at large $t$, uniform in the length of a one-plaquette-wide ladder with free ends | Nothing uniform in widening the ladder or closing it periodically is supplied. |

**CITED · Where small boxes are already excluded.** In [Ursachi, growing four-tori, §11, (39)–(40)](https://zenodo.org/records/25678277/files/35_The_Wilson_Score_on_Growing_Tori.pdf) the thermal probabilities are $p_j$ at time $s$ on the spatial side $2s$. Put $X=-\log p_j$ with $j$ drawn from this law. The exclusion of $G\le0.067$ for $512\le s\le c\sqrt\beta$ at large $\beta$ concerns
$$
 G=E[X-6(1-\cos(\pi X/(20\log2)))] .
$$
**CHECKED.** Here $h_s=-\log E e^{-X}$. Jensen gives $G\ge h_s-12$, so a lower bound on $G$ by itself cannot be read backwards as a lower bound on $h_s$. There is, however, a direct test for §14.

**CHECKED · A negative prediction conditional on the paper's comparison.** In the defining representation of SU(2) one half of the squared normalized matrix distance from the identity is $d_p$. Thus the action in the paper has our normalization. **CITED.** Its (1) and (40) give, when $s\to\infty$ and $2s\le\gamma\sqrt\beta$,
$$
 h_s=\tfrac32\log\beta+\log\log\beta+O(1)
           +O\big((s^2/\beta)\log(2s)\big).
$$
**CHECKED.** For even $s$ and $s^2\log(2s)=o(\beta)$, let $W$ be the genuine contrast in (16) at $D=s$. Since $E_P e^{-W}=\int\sqrt{PQ}=e^{-h_s}$,
$$
 \Pr_P\{ W\le(3/2-\epsilon)\log\beta\}
 \le O\left(\frac{\beta^{-\epsilon}}{\log\beta}\right)
 \quad(\epsilon>0).
$$
The same divergence in probability, with a smaller coefficient, holds on growing boxes up to $c\sqrt\beta$ for sufficiently small fixed $c$ by absorbing the last error. This gives an explicit stress test. Any proposed small-contrast argument also valid in that range must contain a mistake if the paper's comparison holds. Equation (17a) even forces $\liminf\mathcal E\ge1/16$ there. The physical sequence grows beyond this range when $\beta_k$ grows linearly in $k$. No extrapolation to it is justified.

**CITED.** The [cyclic-row companion](https://zenodo.org/records/25678277/files/37_A_Cyclic_Wilson_Row.pdf) uses a local rotation current to connect one cyclic integral to the supported vacuum phases. It explicitly leaves its upper estimate at larger physical spacing open.

**CITED · A useful comparison for the question itself.** [Goel's ordered 3D Ising preprint, version 4](https://doi.org/10.5281/zenodo.25700544) claims a scaling limit in a selected pure phase, exponential estimates in units set by the energy response, control of the correlation length in those units and a positive finite reconstructed mass. I have not audited those claims. **ARGUED.** The combination of an independently specified scale with upper **and** lower control of a correlation length is a useful standard for a proposed Yang–Mills limit. Pure-phase selection and the spin inequalities behind §5 would each need a genuine gauge-theory substitute.

**CHECKED · Test the definitions before the certificate.** [Eaden Xu, definitions and formal listing](https://doi.org/10.5281/zenodo.25690496) uses positivity of two finite partition functions at each length for existence. Its nontriviality test uses a twist configuration and a numerical comparison with a U(1) floor. The mass expression is
$$
 -\log\tanh\left(\frac12\left|\log(Z_{\rm tw}/Z_{\rm per})\right|\right).
$$
A positive number for every length need not be bounded below by any common positive constant. For example a log-ratio of magnitude $L$ gives a number tending to zero as $L\to\infty$. The definitions also supply no identification with the positive spectral edge of a reconstructed Hamiltonian. Even a kernel check of that proposition would leave these differences. [Sean Brogna's packet, p. 1](https://doi.org/10.5281/zenodo.25687746) identifies its proof body as a placeholder. I excluded it. Neither item changes the target.


## What the count covers

**CHECKED · Unit and day.** I used the day of **public availability or visible revision**, in UTC for repositories and registrations and the site's day for dated listings. These identify different events. A new DOI can be an old manuscript, and a changed path can be an editorial change. The unit in [screened.tsv](work/screened.tsv) is a distinct candidate paper, preprint, proof note or substantive research draft after filtering and merging. Screening used titles, abstracts or opening text, disclosure searches and subject flags. I read selected arguments closely for the sections above. The count does not mean every proof was read. The [shortlist](work/shortlist.tsv) records the gauge-oriented subset. The judgments and mathematics above are the selection for study.

**CHECKED · Where I looked.**

* I checked the [arXiv mathematics list](https://arxiv.org/list/math/new), [mathematical physics](https://arxiv.org/list/math-ph/new), [lattice](https://arxiv.org/list/hep-lat/new) and [theory](https://arxiv.org/list/hep-th/new), the other two high-energy archives, both nuclear archives, quantum physics, condensed matter, relativity, nonlinear sciences, physics, astrophysics, statistics, computing, quantitative biology, quantitative finance, economics and electrical engineering. The [20-list audit](work/lists.json) gave 1,771 new-section appearances, 419 cross-list appearances and 1,309 replacements. The new sections gave [1,688 distinct Friday IDs](work/friday.tsv), 2612.39770 through 2612.41457. **Zero** of those are Sunday papers. The Friday records are excluded from the result.
* In [Hexagon](https://hexagonmath.org/search) I followed 37 pages through the date boundary. The 923 distinct Sunday records included 830 v1s and 93 revisions. The site labeled 610 primarily machine-written, 304 mixed and nine primarily human-written. Three of the last nine had positive assistance evidence in the paper. I omitted two language reissues, two AI-only items and five outside scope. The [MathPreprints author feed](https://mathpreprints.org/u/davegoel/) added 38 appearances, one already matched. I used version, DOI and title matches, including the titles behind shared collection links.
* I checked [WRS](https://worldresearchstate.com/research/browse/2026-12/) separately. All 965 Sunday records in this pass had text available. The 23 keyword hits included mathematical indices and references. I could not positively attribute assistance from them. Publication volume by itself is insufficient. These papers remain outside the AI queue.
* I queried [DataCite](https://api.datacite.org/dois) by registration time and document type, also searching disclosure terms. A two-hour query returned HTTP 500. Splitting it by hour recovered that interval. I obtained 18,417 distinct registrations in those queries, then 10,736 candidate text records before selecting versions, subjects and document types. [Zenodo](https://zenodo.org/) supplies most of the usable metadata. I checked selected multi-paper deposits at file level. The three deposits [25678277](https://doi.org/10.5281/zenodo.25678277), [25699713](https://doi.org/10.5281/zenodo.25699713) and [25678716](https://doi.org/10.5281/zenodo.25678716) account for 15, four and two papers. The two guides in the first deposit are omitted.
* I searched [GitHub](https://github.com/search?type=repositories) with 61 repository queries, of which 22 returned 100 hits apiece. There were 2,459 distinct names before filtering and adding repositories from the earlier queue. I examined activity for [2,570 repositories](work/repos.txt) in that broader pass. After the first 31, an HTTP 403 interrupted direct history retrieval. I continued via the GitHub connector. Among the next 2,539 histories, 1,420 had Sunday activity. The first comparisons included 91 at the 300-file boundary. For 28 selected repositories I also compared directory trees, which added 2,262 candidate document paths for inspection. This recovered a missing listing. It did not remove all truncation. The [tree log](work/trees.log) records the scope. I checked optional short titles in TeX separately so that a first section heading would not replace a paper title.

**CHECKED · Reading the evidence.** [ai-papers.tsv](work/ai-papers.tsv) is the requested three-field queue. [ai-evidence.tsv](work/ai-evidence.tsv) has the ID, retained source, basis of attribution and evidence link in the same order. In particular, “project” marks inherited credit. An explicit credit may cover writing, editing, computation, checking or formalization. It need not concern the main idea. I kept mathematical results with independent content in areas such as complexity and optimization, even when motivated by learning systems. I screened out material concerned solely with AI systems, usage, prompts and evaluation. Some titles are normalized from TeX, headings or PDF lines.

**CHECKED · Prior appearances.** I compared against the 25 and 26 December queues. For 303 same-title GitHub pairs I compared the multisets of consecutive four-word groups in the two versions. One initial timeout was recovered. PDFs in this comparison were read through at most 250 pages. I set aside assisted candidates with fewer than 20 groups gained **and** fewer than 20 lost where comparable, retaining [the two links and counts](work/prior-only.tsv). A short edit can change a theorem. The threshold is a reading priority, with all the set-aside records still in the screen. [Prior title matches](work/prior-matches.tsv) also include reappearances across hosts where text equality has not been established. [Aliases](work/aliases.tsv) link alternate records to the retained ID, and [unconfirmed](work/unconfirmed.tsv) keeps the candidates for which assistance was not sufficiently indicated.

**CHECKED · Reconciliation.** The screen merged 753 alias records. Each remaining item is in exactly one of the three right-hand columns. Source here is the retained record, which can have a separate disclosure from its mirror. The queue includes 1,759 project-level attributions. Those merit individual checking in the follow-up reads.

| Retained source | Screened | In AI queue | Prior near-copy | Assistance unconfirmed |
|---|---:|---:|---:|---:|
| OpenAI | 8 | 8 | 0 | 0 |
| Sutherland | 1 | 1 | 0 | 0 |
| Hexagon | 914 | 908 | 0 | 6 |
| MathPreprints | 37 | 37 | 0 | 0 |
| Multi-paper deposit | 21 | 21 | 0 | 0 |
| DataCite | 3,172 | 1,894 | 0 | 1,278 |
| GitHub | 3,805 | 3,000 | 252 | 553 |
| WRS | 963 | 0 | 0 | 963 |
| **Total** | **8,921** | **5,869** | **252** | **2,800** |

**CHECKED · Limits and failures.** The repository pass produced 9,124 readable files including supporting documents. It set aside 1,704 TeX fragments. Of 32 failed transfers tried again, 31 still failed, including 22 ancillary readmes. Some comparisons cover only part of a day's history or files. On the 2,538 targeted Zenodo records I recovered text on 47 retries and obtained 2,287 nonempty extractions in total. The remaining 251 break down into 186 without a detected PDF link, 25 without a suitable file, six failed landings, six empty texts, 23 over the 8 MB retrieval cap, three timeouts and two HTTP errors. The disclosure pass inspected at most 180 pages per PDF and kept limited matching contexts. In particular late acknowledgments, images, bundled papers, self-hosted releases and non-English wording can escape it. Normalized titles can merge different works or split versions. A citation can look like a credit. Private, unannounced and undisclosed work cannot be counted. The queue is a reproducible selection from the captured records. **I cannot certify completeness or individual authorship of all rows.**

**CHECKED · Record and audit trail.** I used the supplied read-only lane identified as 324e78dd8, including the 25 and 26 December scans. The copy had no commit history with which to verify its identifier independently. See the [source ledger](work/heads.tsv), [counts](work/census-stats.json), [retrieval log](work/retrieval.log), [registration recovery](work/backfill.log), [secondary reads](work/recovery.log), [later retries](work/recovery-late.log), [queue reconciliation](work/queue-final.log) and [consistency checks](work/validation.log). The logs include failed attempts. The first file check found a lost blackboard-bold symbol in a title. I [restored source typography](work/spelling.log) for 93 titles before the final check. This was a document and mathematics scan. No proof runs, expenditure, account creation, publication or edits to the shared record were made. The runtime did not give me a way to verify the requested model variant or effort setting.

RESULT: 8921 papers screened, 17 tools taught, 6 I would try on the Yang–Mills problem.
