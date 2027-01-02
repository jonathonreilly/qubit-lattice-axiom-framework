# New mathematics for Yang–Mills · 2 January 2027

**Expert prompt · David C. Brydges, imagined by the scanner.** Build a dated source ledger and work backwards from the first inequality a proof must supply on a Wilson block. Subject alerts miss transferable arguments, AI keyword searches miss undisclosed help, and interpolation between two regimes gives no control of the intervening measure.
Extract the conditioning, scale losses and constants. Try to break the proposed transfer on a boundary condition or a slow mode before recommending it. Track construction and spectral separation separately. Count an empty release honestly.

**ARGUED · Question check.** Keep the Jaffe–Witten target. Ask which estimate survives both the removal of the cutoff and passage to a nontrivial continuum theory. An upper bound on one lattice measure earns priority through the particular implication it unlocks. Even perfect clustering can hold for a limit with no fluctuating observables. I will test the proposed bottleneck against that distinction and look for alternative sufficient estimates.

**CHECKED · Access and clock.** Public sources sufficed for this pass. This is a Saturday morning snapshot, with a later check of moving sources. There is no scheduled Saturday arXiv batch. The [holiday notice](https://blog.arxiv.org/2026/11/25/holiday-announcement-schedule/) puts accepted intake from 14:00 Eastern on 31 December up to 14:00 on 4 January in the **4 January, 20:00 Eastern** announcement. A purchase or account would not make undisclosed model use or the day's unreleased submissions observable. The platform's cryptanalysis rule limits that part of the brief to checking public revision metadata and excludes work aimed at defeating cryptographic protections.

**ARGUED · Read first.** Yan Ru Pei's [small periodic box](https://hexagonmath.org/2701.01119v1) distinguishes two questions very sharply. A positive gap at one fixed spatial size can coexist with a gap so small in units of inverse side length that the proposed one-fold test must fail there. The useful part of the paper is a way to keep track of all the states when the length of the time circle varies. A second lead, [Takada's SU(3) comparison](https://doi.org/10.5281/zenodo.25889183), puts yesterday's proposed mutual information bound through a quantitative test in a different scale range.

**Reading key.** PROVED means the cited source gives a written argument for the stated result, including any hypotheses shown. CITED records a claim, input or definition. CHECKED marks my source checks or derivations on paper. ARGUED marks proposals and judgments. No proof jobs, finite certificates or Lean replays were part of this scan.

## First sources and calendar

**CHECKED.** I compared the [commit ledger](work/heads.tsv) with the 1 January scan. The [OpenAI mathematics head](https://github.com/openai/math/commit/a2bbc6fd79ca59f967fa6599169d1e688ca75185) remains the 31 December merge. It already appears in yesterday's list. [Anthropic formal mathematics](https://github.com/anthropics/formal-math/commit/6bb031d7ecd6f25331359cd20e5d4333f389da9b) still shows 2 December and the crypto-notes revision date is 22 December. Initial push searches returned five OpenAI repositories and one Anthropic repository. The recent messages concerned software. I found no additional Saturday mathematics publication in the [OpenAI feed](https://openai.com/news/rss.xml), [research index](https://openai.com/research/index/), [Anthropic research](https://www.anthropic.com/research) or [science team listings](https://www.anthropic.com/research/team/science).

**CHECKED.** The eleven [Yang–Mills group](https://github.com/yang-mills-group) heads match the previous records. The only [experiment change after 3932084a9b82](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/commit/0507d38d206d678d1fb02133271697bf437178c9) is the 24 December README. [QFT](https://github.com/ethanwsussman/QFT/commit/d4fb85792c77f6ee6948da85433e9ea25e289ece) shows 25 December. I also checked [Alpöge](https://alpo.ge/), [Sutherland](https://math.mit.edu/~drew/), his [arithmetic](https://math.mit.edu/~drew/arithmetic-tensor-curve/) and [GLₙ](https://math.mit.edu/~drew/gln/) checks, the Glazer projects and the Buckmaster manuscript and audit repositories. The [FLT project](https://github.com/AndrewVSutherland2/FLTspeedrun/commit/3d1abda68f547a62c90344cb4f263623f711d76c) changed on Saturday. I treated reduction of the existing proof size as maintenance. I did not find a new research manuscript there.

**CHECKED.** All [20 arXiv listings](work/ar-lists.tsv) showed **Friday, 1 January**. The new sections had 2,166 appearances of 2,040 distinct Friday IDs, 2612.49161–2612.51200. None counts toward today's total. An [independent date query](https://export.arxiv.org/api/query?search_query=submittedDate%3A%5B202701020000+TO+202701022359%5D&max_results=100) gave zero public results at 10:44 UTC. This says nothing about the number actually submitted. Hexagon's 2701 numbers below are its own identifiers.

## What the bound has to do

**CITED.** [Jaffe and Witten, §4, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) ask for local fields corresponding to invariant curvature polynomials and their derivatives, with short-distance physics consistent with asymptotic freedom. The lower edge of the positive spectrum has to be positive and finite. **ARGUED.** State which renormalized observables set the units, how their short-distance normalizations are fixed and which ones span the physical space after reconstruction. These are useful specifications of existence. I see no reason to change the all-groups goal. SU(2) is the best first test here because we have a precise finite-volume implication and a new paper using the physical transfer operator.

**CITED · Exact comparison.** On the Sussman–Alpöge family fix the common data $L,M,\delta$ and $0<g_0<\delta$. We need one integer $r\ge1$ for which infinitely many $k$ work with $\beta_k=\mathrm{betaAt}(L,M,k,g_0)$ and $D=rL^k$. Write $Z(t,B)$ for the untwisted Wilson partition function on a time circle of length $t$ and spatial cube of side $B$, with probability Haar per link and weight $\exp[-\beta_k\sum_p(1-\frac12\operatorname{ReTr}U_p)]$. On the whole gauge-invariant Hilbert space at $B=2D$ put $\rho=T^D/\operatorname{Tr}T^D$. The one-fold target is
$$
h=2\log Z(D,2D)-\log Z(2D,2D)=-\log\operatorname{Tr}\rho^2\le 1/100 .
$$
It supplies $16\log Z(2D,2D)-\log Z(4D,4D)\le1/100$ after the allowed doubling. The reverse implication from the cubic test uses the same side. A separate sufficient pair uses one common $u\ge3$, $16u\le D$, neutral excited trace at most $1/2$ and average twist ratio at least $3/4$. The October single-phase test and November covariance test use distinct hypotheses. See `committee-Y/BRIEF-2483.txt` lines 16–37 and `library/cmtey-crux-fable-check.md` §§8.2–8.3.

**CITED · Cost checks.** The lane's `FINISH.md` lines 73–75 records rooted Kotecký–Preiss for signed plaquettes, even periods at least 26 and $|\beta|\le0.816009490$. The weak threshold $y_F>2^{2800}$ is existential. No intervening seed is recorded. Pointwise update estimates, curvature and estimates at a specially fixed exterior leave the ordinary measure uncontrolled. Fable §4 and its check §8 retain $96D^4$ multiplying the integrated difference of mean plaquettes. In Neon §3.1–3.3 and its check §2.7 the last conjugation average changes the bond character to a product of endpoint characters. Even the elementary squares contribute a multiplicity proportional to $D^3$. The control at time proportional to $\beta$ proposed there fails. The calculations below keep both the measure and the state count visible.

## 1 · Count the light charged states before trying to suppress the trace

[Winding-loop test](tools/charged-orbit.md) · [Pei, Theorem 1.1, Hypothesis 2.2, Lemmas 6.3 and 7.1–7.3, Proposition 7.4](https://hexagonmath.org/pdf/2701.01119v1#page=44)

**CITED · The family matters.** In Pei's units let $b$ be the terminal inverse coupling, $\ell=\log b$, $M_b=\exp((\log\ell)^2)$ and $D_N$ the product of a chosen sequence of odd blocking factors. For large fixed $b$, the spatial side $n$ is a multiple of four with
$$
 C_{\rm box}\ell^2\le n,\qquad n^7\ell^2\le c M_b^2.
$$
There are $nD_N$ links per direction. The paper chooses a common bare coupling for all time periods at cutoff $N$, between $b+\tfrac12 b_0\log D_N$ and $b+2b_0\log D_N$, $b_0=11/(3\pi^2)$. It claims for the full physical spectrum, in coarse time units,
$$
 e^{-C n^3 M_b\sqrt b}\ \le g_N=E_1-E_0\le\frac{M_b}{5n\sqrt b}.
$$
The left inequality survives increasing $N$ at fixed $b,n$. Neither the range of $n$ nor that lower bound is uniform as spatial volume diverges.

**CITED · Which part is conditional.** Hypothesis 2.2 invokes corrected cube estimates from the November OpenAI construction. It includes the frame choices and their covariance, the incoming arrays, absolute bounds through the first step out of the coupling band, local estimates on covering cubes, continuity, full signed permutations and uniformity over the preceding history. The selected small factor in the expansion is $e^S-1$. The paper supplies an argument for changing period geometry given those inputs. I did not validate that chain. The following test needs only the stated winding estimate, the symmetries and the slab representation.

**PROVED · Why three loops.** For $A,B\in SU(2)$ let $x,y,z$ be the half traces of $A,B,AB$, and let $d$ be the quaternion chord of their commutator from the identity. Multiplication of unit quaternions gives
$$
 x^2+y^2+z^2=1+2xyz-d^2/4\ge3/4-d^2/4 .
$$
If the sum is below $3/4$, the arithmetic-geometric mean inequality gives $|xyz|<1/8$. A single winding trace can vanish on a perfectly flat field. These three cannot all do so. For spatial windings in two directions the commutator tiles an $n$ by $n$ square on the cover. With all relevant coarse plaquette chords at most $\epsilon$, the commutator costs $n^2\epsilon$ and the change of any of the three traces over time $s$ costs at most $2ns\epsilon$. The temporal links at their common base point act by the same conjugation. Stationarity turns the squared change into twice the loss of correlation.

**CITED.** With $\epsilon=M_b/(200n^2\sqrt b)$, the exceptional probability in Lemma 7.1 is at most $b^{-3}$ on the specified intervals. The three correlations then sum to at least $7/10$ up to $s=10n\sqrt b/M_b$. Each individual mean vanishes by a spatial centre symmetry.

**CHECKED · A stronger use of the estimate.** Use the finite-cutoff slab vectors $v_a$ at positive collar $q$ in §7.4 and $k=\lfloor 10n\sqrt b/M_b\rfloor-2q$. They have norms at most one. At least one has matrix element at least $7/30$ against the $k$th power of the normalized coarse-time transfer. It transforms under a nontrivial sign character, single-axis or two-axis. Indeed the seam transformation on both ends of the insertion leaves the Wilson kernel and the vacuum fixed and multiplies the inserted observable by that sign, by the lifted-path calculation of Lemma 7.2. Spatial permutations give an orbit of **three different characters** with the same bound. The positive spectral theorem gives one state in each with energy at most
$$
 g_*=\frac{\log(30/7)}{k}\le\frac{M_b}{5n\sqrt b}
$$
for sufficiently large $b$. This promotes the correlation sum to a multiplicity statement. It does not assume all three original correlations are large.

**CHECKED · Consequence for both tests.** Take $D=nD_N/2$, so $t=D/D_N=n/2$. The largest thermal probability is $p_0=1/(1+\theta(t))$ and $\sum p_i^2\le p_0$. Thus, on these boxes,
$$
 \boxed{h(D;\beta_N)\ge\log(1+3e^{-M_b/(10\sqrt b)}) .}
$$
The right side approaches $\log4$. At $u\le D/16$ the charged trace is at least $3e^{-M_b/(160\sqrt b)}$ in vacuum units. If the neutral excited trace is at most $1/2$, the average twist ratio is at most
$$
 \frac{3/2}{3/2+3e^{-M_b/(160\sqrt b)}} ,
$$
which tends to $1/3$. The ratio is the neutral fraction by the centre projection, as in `library/cmtew-crux-fable-5-2.md` §4. Both sufficient tests therefore fail here, conditional on the inputs. Using even one light state already rules out the small value of $h$.

**ARGUED · Decision.** Test the **neutral** return kernel first. The three states give no lower bound on the neutral excited trace. The first way to kill this switch is to find a comparable persistent, centered, neutral observable with a nonvanishing reflected norm and sufficiently slow decay. Squaring a charged loop without centering it would count the vacuum. There is no identification of Pei's couplings with the fixed SA trajectory, and no exclusion of larger physical sides. A circuit winding around a fixed torus is also a poor witness for survival of a local field on $\mathbb R^4$.

## 2 · Recover the spectrum from returns to regular blocks

[Signed return kernels](tools/signed-return-pole.md) · [Pei §§5.1–5.7](https://hexagonmath.org/pdf/2701.01119v1#page=26) and [Appendix A](https://hexagonmath.org/pdf/2701.01119v1#page=46)

**PROVED · Abstract mechanism.** Suppose a time circle of $m$ blocks admits marked returns. In the paper a block eligible for a mark must be regular and missed by every selected long interaction. Short pieces entering from opposite edges of such a block have disjoint supports. With the two endpoint fields given, the intervening choices separate. A segment of length $j$ with no intermediate mark has kernel $G_j$. With at least one mark the partition sum is
$$
 \sum_{k=1}^m\frac m k
 \sum_{\substack{j_1+\cdots+j_k=m\\ j_i\ge1}}
 \operatorname{tr}_{\rm cyc}(G_{j_1},\ldots,G_{j_k}).
$$
There are $m$ places for the distinguished mark, and each actual configuration with $k$ marks has been counted $k$ times. The formula also holds when the gaps repeat periodically. For a single return use the specified diagonal values of the kernel. Almost-everywhere equality on the product need not preserve that integral.

**CHECKED · Where multiplicities enter.** Put $G(z)=\sum z^jG_j$ and $\mathcal D(z)=\det(I-G(z))$, with the pointwise Fredholm series under Appendix A's bounded-kernel hypotheses. Each cycle of length $k$ contributes $1/k$ to $-\log\mathcal D$. Applying $z\,d/dz$ supplies the missing $m$. If the no-return sum and the discrepancy from the normalized physical trace have generating functions analytic past the first pole, then
$$
 \sum_i\frac{(z\lambda_i)^{m_0}}{1-z\lambda_i}
       +z\mathcal D'(z)/\mathcal D(z)
$$
extends analytically there. The $\lambda_i$ here are eigenvalues per **whole block** after the same scalar normalization for every period. At $z=1/\lambda_i$, the residues cancel precisely when the determinant zero has the physical multiplicity. A finite number of exceptional periods only changes a polynomial. The common coupling and scalar comparison cannot be dropped.

**PROVED · How to allow negative terms.** Split $G_j=P_j+E_j$ with $P_j\ge0$ and a small exponentially weighted sum of the row variations of $E_j$. After rescaling the variable, $H=\sum P_j$ fixes $h$ with $0\le h\le1$, $\sup h=1$. The estimates $H(x,\cdot)\le C\nu$ and $H^2(x,\cdot)\ge\Gamma^{-1}\nu$ must use the same probability measure. Remove $u\otimes\nu$ from $H^2$, with $u=\Gamma^{-1}\mathbf1$. The remainder contracts in the norm weighted by $h$, since $\nu(h)\ge1/C$. Write
$$
 K(z)=[I-(H^2-u\otimes\nu)-(G(z)^2-H^2)]^{-1}.
$$
The remaining scalar equation is $\nu K(z)u=1$. In logarithmic coordinates its unperturbed derivative is bounded below because the square contains at least two time steps. A small-circle comparison counts a single simple zero. Turning on the signed error continuously fixes the **positive** sign of the eigenvalue at that zero. Without this check, squaring the operator could detect $-1$. The [tool file](tools/signed-return-pole.md) gives the exact tolerance.

**ARGUED · First use.** On a strip, project the physical transfer onto neutral states by averaging full-period twists. Try to factor the **projected cyclic traces** at regular blocks. Check two adjacent windows first. If the projection requires knowing the total twist around the circle, retain that finite label explicitly and recheck the common minorization. An average of signed products cannot generally be replaced by a product of averages. The relevant price in Pei's Proposition 5.3 is $\Gamma_1=\exp(C_5 n^3M_b\sqrt b)$. The pole separation scales as a negative power of this price. Applying it indiscriminately at large $n$ loses the physical scale.

**CHECKED · What success would buy.** At fixed $b,n$ Pei also gives a conditional uniform bound $S_1$ on the normalized trace at $T_1\ge n$ (Lemma 6.4). If the lower gap bound is $\Delta$, then at $t\ge T_1$,
$$
 h(t)\le2\log\big[1+(S_1-1)e^{-\Delta(t-T_1)}\big].
$$
This follows by factoring out the decay of every excited eigenvalue. It does give a sufficiently cold **long cylinder** at each fixed size. The desired time is $n/2<T_1$. The two signs of the result in §§1–2 are consistent.

## 3 · Remove short returns exactly before estimating a determinant

[Roots of minus one](tools/thermal-determinant-filter.md) · [Motivation in Pei, (5.14)–(5.15)](https://hexagonmath.org/pdf/2701.01119v1#page=31)

**CHECKED · Derivation here.** Let $P$ be positive trace class, normalized to largest eigenvalue one with a simple vacuum, and set $D_0(z)=\det(I-zP)$. For a function $D$ define
$$
 A_m(D)=\sum_{\omega^m=-1}\log|D(\omega)|,\qquad
 B_m(D)=2A_m(D)-A_{2m}(D)-\log 2 .
$$
No sample is at the vacuum zero. Factoring $1+x^m$ gives
$$
 B_m(D_0)=\sum_{i>0}\log\frac{(1+q_i^m)^2}{1+q_i^{2m}},
$$
with $q_i$ the nonvacuum eigenvalues. This is the purity loss for independent binary occupations of the levels. It is also an **upper bound** on the actual one-particle thermal loss
$$
 h_m=2\log(1+\textstyle\sum q_i^m)-\log(1+\textstyle\sum q_i^{2m})
$$
if one can compare the two collision probabilities. Here is the comparison. Write $x_i=q_i^m$ and $F(x)=(1+\sum x_i)^2/(1+\sum x_i^2)$. Adding a coordinate $y\in[0,1]$ multiplies $F$ by
$$
 \frac{(1+y/a)^2}{1+y^2/b},\qquad a=1+\sum x_i,\quad b=1+\sum x_i^2\le a .
$$
This is at most $(1+y/a)^2/(1+y^2/a)$, which increases in $1/a$ because $2y\ge y^2$. It is at most $(1+y)^2/(1+y^2)$. Multiply and pass to the trace-class limit. Equality holds for a single excitation. This supplies a sufficient small-box test with no fitted state count.

**CHECKED · Apply the filter to a surrogate.** Suppose on a neighborhood of the closed unit disc the physical determinant has the form $D_0=\mathcal D\,e^F$ with $F=\sum f_j z^j$ analytic there. This requires matching zero orders and a common vacuum normalization. Constants cancel from $B_m$, and all powers $1,\ldots,m-1$ cancel on the root grids. Consequently
$$
 h_m\le B_m(\mathcal D)+2m\sum_{j\ge1}|f_{jm}|+
                  2m\sum_{j\ge1}|f_{2jm}|.
$$
For $\sup_{|z|=R}|F(z)|\le K$ with $F$ analytic through $R>1$, the two error terms together are at most $2mK[(R^m-1)^{-1}+(R^{2m}-1)^{-1}]$. A polynomial of degree below $m$ can be discarded before taking $K$. In particular, if two return conventions differ by local cycle terms strictly shorter than $m$, those terms cost zero.

**ARGUED · First test.** Compute the contribution of the first omitted winding coefficient, $f_m$, on a **fixed physical** neutral block. A contact term of size proportional to volume is harmless if its degree is too small. A period-dependent scalar contributing at degree $m$ is not. The formula only helps if the multiples can be bounded from local return estimates. Computing the exact determinant of the fine transfer at the sample points would itself be a hard problem. Pei supplies neither this bound at the desired aspect ratio nor a neutral determinant comparison.

**CHECKED · A narrow rejection interval.** The product of $1+x_i^2$ dominates $1+\sum x_i^2$. Writing $\theta=\sum x_i$ gives
$$
 0\le B_m(D_0)-h_m\le2(\theta-\log(1+\theta))\le\theta^2\le(e^{h_m}-1)^2 .
$$
Thus if the computed lower bound on $B_m(D_0)$ exceeds $b+(e^b-1)^2$, the target $h_m\le b$ fails on this box. An upper bound below $b$ certifies it. This also shows exactly how little is gained in logical strength near zero. The possible gain is in computing the filtered determinant.

## 4 · Compare two cuts with a Gaussian pair in the forward direction

[Gaussian information](tools/gaussian-cut-information.md) · [Takada, Theorem 2.1 and Lemma 6.1](https://zenodo.org/records/25889183/files/YMRG_Mutual_Information_V1.0.0.pdf#page=8)

**CITED · Sharp control in the wrong scale range for the seed.** For pure periodic SU(3) in four dimensions use $\exp[-\beta\sum_p(3-\operatorname{ReTr}U_p)]$, so $\beta$ is one third of the conventional Wilson coupling. Take even period $m$, spatial volume $V$ and each spatial period at least $R=\lfloor\beta^{1/4}\rfloor$. For the complete spatial links $X,Y$ at $0,m/2$, Takada reports
$$
 I(X;Y)\sim\frac{\pi^2}3\frac{V}{m^3}
 \quad(\beta,m\to\infty,\ m^4\log\beta/R\to0).
$$
The paper imports exponential plaquette moments, rectangle moments and a lower partition estimate from [the earlier thermal paper](https://doi.org/10.5281/zenodo.25822155). I have not checked those inputs. **CHECKED.** The error scale $E=mV\log\beta/R$ is small compared with $V/m^3$ precisely in this window. In the same window $V/m^3\ge(R/m)^3\to\infty$. The information is large. At aspect ratio $m:2m$ in the lane, the spatial-size hypothesis and that window are incompatible even before changing group.

**PROVED · The portable comparison.** For any nondegenerate joint Gaussian $Q$, possibly with extra independent coordinates on either side, and any $P$ with $d=D(P\Vert Q)<\infty$,
$$
 |I_P-I_Q|\le3\sqrt{d I_Q}+5d .
$$
Separate whitening and singular value decomposition produce standard pairs with correlations $\rho_i$. The centered log likelihood against the product of the two **reference** marginals has distribution $\frac12\sum_i\rho_i(U_i^2-V_i^2)$ under $Q$ with independent standard normals. Its log moment generating function at $|t|\le1/2$ is at most $\frac23t^2\sum_i\rho_i^2$. The entropy variational inequality bounds the change of its mean in either direction by $d/t+\frac23t\sum\rho_i^2$ for positive $t$. Truncate first if needed. The correction for the actual marginals is $d-D(P_X\Vert Q_X)-D(P_Y\Vert Q_Y)$, of absolute value at most $d$. Use $\sum\rho_i^2\le2I_Q$. No ambient dimension appears separately.

**CHECKED · How the holonomy enters.** A spatial tree is fixed separately on each slice. In the linearized comparison, write each tree-fixed spatial field as a transverse field plus a gradient. The determinant for this change of variables cancels the Gaussian integral over the root-zero time variables. Moving the time rotations to the final seam leaves the adjoint root holonomy there. For a transverse frequency $\omega>0$ and seam eigenangle $\alpha$, sum the images of the line covariance at lags $0,m/2$. With $q=e^{-m\omega/2}$ the ratio of the absolute cross covariance to the variance is $q|1+e^{i\alpha}|/(1+q^2)$. Each real mode therefore contributes
$$
 -\tfrac12\log\!\left(1-\cos^2(\alpha/2)\operatorname{sech}^2(m\omega/2)\right)
$$
nats. The twist can completely erase a mode at $\alpha=\pi$. The paper pays for replacing it by zero twist through the same relative entropy estimate that controls the change of law. No individual field is declared untwisted.

**ARGUED · First test.** On a small SU(2) cylinder, measure the *pair-law* error needed by this comparison, after removing the two large marginal costs. If the only bound still comes from $mV\log\beta/R$, it cannot certify the physical result. A second check is to insert a single slow transverse frequency. Its contribution grows without bound as $m\omega\to0$ at zero twist. Gaussian behavior in a short-time chart cannot supply the proposed large-distance suppression on its own.

## 5 · Pay only for the shared record seen from the cheaper side

[Conditional information accounting](tools/cut-record-cost.md) · [Takada §§7.1–7.3](https://zenodo.org/records/25889183/files/YMRG_Mutual_Information_V1.0.0.pdf#page=9)

**PROVED · Why conditioning needs a price.** A root time history $Z$ and indicators of the boxes where a group logarithm is usable are shared information. Even if $X$ and $Y$ become independent given $Z$, they may determine the same bit. Takada bounds information in the root profiles **before** conditioning on the flags. At fixed other variables, one root time link has log-density Lipschitz constant $M\lesssim\beta N_C$ for a box of $N_C$ vertices. A ball of radius proportional to $(1+M)^{-1}$ about its maximizer has Haar volume at least a constant times $(1+M)^{-8}$ in SU(3). Integrating there bounds the density by $C(1+M)^8$. The bound survives averaging over unrevealed roots. Chain rule costs $O(mV\log\beta/R^3)$ in total, plus at most $\log2$ per binary flag. A continuous history copied verbatim into both observations could instead create infinite mutual information.

**CHECKED · One-sided refinement for an upper bound.** Write $X,Y$ for retained cut coordinates, $A,B$ for omitted links. Then
$$
 I(XA;YB)\le I(X;Y\mid Z)+\min\{I(X;Z),I(Y;Z)\}
 +E_{XY} D(P_{AB|XY}\Vert Q_{A|X}Q_{B|Y}).
$$
The record term follows by adding $Z$ to one side and using the chain rule. The last divergence is **exactly** the information increase on restoring the omitted links plus the two mean marginal decoder errors $D(P_{A|X}\Vert Q_{A|X})$ and $D(P_{B|Y}\Vert Q_{B|Y})$. Expand the log densities to see the cancellation. In particular a reference product $Q_{XY}Q_AQ_B$ with total forward divergence $d$ costs at most $d-D(P_{XY}\Vert Q_{XY})$ for restoration. This sharpens the $2d$ estimate in the application and permits correlated links within each side.

**ARGUED · First use.** Keep the gauge-invariant records at the two cuts, and try conditional decoders that reproduce the ordinary one-side laws. The problem becomes the extra sensory information about the *opposite* side in the omitted links. Take $Z$ to be the root profile only where it is needed. A root bit already predictable from both sides can exhaust the entire allowance. Set $X=Y=Z$ equal to a fair bit to test any claimed free removal. In the opposite direction take $Z=X$ independent of $Y$. Then the advertised cheaper-side cost vanishes although the record itself may be enormous.

## 6 · Compare purity directly when the reference is nearly Gaussian

[Projection onto one marginal](tools/gaussian-swap-projection.md) · [Takada §6](https://doi.org/10.5281/zenodo.25889183) and the 1 January scan §§8, 17

**CHECKED · Setup.** For opposite cuts of the ordinary rectangular Wilson law with even $D$, let $J$ be the joint density and $U=\sqrt J$ the integral kernel with entrywise square root. The transfer kernel is pointwise nonnegative. Gluing gives $U=T^{D/2}/\sqrt{\operatorname{Tr}T^D}$, hence $S(J)=\|U^*U\|_{\rm HS}^2=e^{-h}$. This formula also defines $S$ for an arbitrary pair density. Yesterday's scan bounds $h\le2I$ in general. For a Gaussian reference $Q$, a two-copy Gaussian integral gives $S(Q)=\prod_i\sqrt{1-\rho_i^2}=e^{-I_Q}$. One way to see it is to condition on two independent first coordinates. The squared affinity of the two second-coordinate conditionals is $\exp[-\rho^2(x-x')^2/(4(1-\rho^2))]$. Integrate the difference of two standard normals.

**CHECKED · A comparison that permits a hidden record.** Let $Z$ be an auxiliary record. Given $z$, take any reference pair $Q_z$ which is Gaussian after separate invertible recodings, possibly times independent noise. Recodings may depend on $z$. They must cover the actual conditional support. Put
$$
 d=E_z D(P_{XY|z}\Vert Q_z),\qquad
 w=E_z\left[1-\prod_i\sqrt{\frac{1-\rho_{iz}^2}{1-\rho_{iz}^2/2}}\right].
$$
Choose **one** probability law $\mu$ for the raw $Y$ side and let $a=E_z\|\sqrt{Q_{Y,z}}-\sqrt\mu\|_2^2$ in common dominating measures. Then
$$
 \boxed{\sqrt{1-\sqrt{S(J)}}\le\sqrt w+\sqrt a+\sqrt d .}
$$
If $Q_{Y,z}=P_{Y|z}$, $\mu=P_Y$ gives $a\le I(Y;Z)$. If every reference uses the same raw $Y$ marginal, $a=0$. The full marginal mismatch on $X$ can also be avoided by building the reference with the actual $X$ distribution.

**CHECKED · Proof.** Lifting $X$ to $(X,Z)$ can only decrease $S$, since forgetting $Z$ is a separate channel and affinity increases under it. Equivalently apply Cauchy–Schwarz to the mixture for each pair $y,y'$. For the lifted amplitude $U$, the positive operator $U^*U$ has trace one. Its expectation at the unit vector $\sqrt\mu$ is at most its Hilbert–Schmidt norm. The deficit of that expectation is the squared Hilbert–Schmidt norm of the amplitude after projecting off $\sqrt\mu$ on the right. Replacing the conditional amplitude by $\sqrt{Q_z}$ costs at most $\sqrt d$ in norm since squared root distance is bounded by forward divergence. Replacing the rank-one projection by the one onto $\sqrt{Q_{Y,z}}$ costs at most $\sqrt a$, by the sine of the angle. For a standard Gaussian pair the remaining squared projection length **onto** the reference marginal is
$$
 E_{x\sim N(0,1)}\operatorname{Aff}\big(N(\rho x,1-\rho^2),N(0,1)\big)^2
 =\sqrt{\frac{1-\rho^2}{1-\rho^2/2}} .
$$
Complete the square and use $E e^{-c x^2}=(1+2c)^{-1/2}$. Products multiply and the triangle inequality in the direct integral proves the display.

**ARGUED · Why try it.** With small correlations, $w$ starts at $\tfrac14 E\sum\rho^2$, so the leading Gaussian price in $h$ is $I_Q$ when $a,d$ are negligible. There is no need to compare Shannon information first. The target is $\sqrt w+\sqrt a+\sqrt d\le\sqrt{1-e^{-1/200}}$. Calculate the spread of the reference **marginals** before estimating the joint error. Two disjoint, equiprobable marginal supports force $a\ge2-\sqrt2$ for any common $\mu$. They immediately defeat this test, even when all conditional correlations are zero. A possible rescue is to keep the offending discrete character in the record table and apply the comparison within sectors, with a separate budget for mixing sectors.

**CHECKED · Exact first calculation.** The optimal $\sqrt\mu$ is proportional to $E_z\sqrt{Q_{Y,z}}$. Consequently $a_{\min}=2-2\sqrt{E_{z,z'}\operatorname{Aff}(Q_{Y,z},Q_{Y,z'})}$ for independent records. In the disjoint-support example the average affinity is $1/2$. The formula requires a common dominating measure. It uses a single marginal in the original coordinates, so independent whitening chosen separately for each hidden record cannot make this cost disappear.

## 7 · A cost for discarding representation labels, valid at variable coupling

[Link-parity compression](tools/wilson-parity-cost.md) · [Kuang, YM-R11 §§1–4](https://github.com/fykuang02/open-problem/blob/b885f4b4e6964f7372af5fbd194873a9e240926d/problems/PC-141/YM-R11/gaussian.md) · [He, Gaussian construction §3](https://github.com/Greyyy-HJC/physics-commons/blob/fc245af977ec00f3e57d6bb939800927e6f4fb9f/solutions/Greyyy-HJC/PC-141/R11/flux/current.md)

**CITED.** The note claims exponent $0.0804$ at raw trace coupling 10, which is $\beta=20$ here. I did not run its rational certificate. **CHECKED · A version with no table.** Let every period be at least four. On a periodic three-dimensional slice with $E$ positive links take the physical Gram operator $B=K^{1/2}WK^{1/2}$, product convolution $K$ with one-link kernel $e^{\beta v\cdot v'}$ on unit quaternions and spatial Wilson multiplier $W$. Drop constant factors throughout. At every $\beta>0$ write
$$
 u=\frac{I_2(\beta)}{I_1(\beta)},\qquad
 a=\frac{(1+4/\beta)^4+3}{4},\qquad
 c(\beta)=\frac{3\log 2}{16}\frac{u^2}{a+1}.
$$
If the range of an orthogonal projection $P$ uses at most $m$ distinct vectors of parities of twice the link spins, then for the unit Gram vacuum $\Omega$,
$$
 \boxed{\|P\Omega\|^2\le\frac{\|PBP\|}{\|B\|}\le m e^{-Ec(\beta)} .}
$$
In particular $c(\beta)\to3\log2/32$ at weak coupling. The Bessel ratio is the mean of the first coordinate of the tilted Haar sphere and tends to one by concentration. No rate for $\beta$ relative to the side is required. Here is the derivation, with a different estimate of the last sum.

**PROVED · Tilt the odd links.** For each pattern $\pi$, $KP_\pi$ has one-link factors equal to the half sum or half difference at opposite signs. Its absolute kernel is dominated by the all-even choice. Transfer $P_\pi BP_\pi$ to $W^{1/2} K P_\pi W^{1/2}$ by exchanging the two Gram factors. Taking absolute values preserves gauge invariance. This proves domination in norm. Add patterns in $B^{1/2}P B^{1/2}$ and use $B\ge\|B\|\,|\Omega\rangle\langle\Omega|$ for the vacuum bound.

**CHECKED.** Multiply each multi-label by $s^{\#\mathrm{odd}}$ using $D_s$, $0\le s\le1$. Set $K_s=KD_s$, $C=K_s^{1/2}$, $B_s=CWC$, $Z_s=\operatorname{Tr}B_s^M$ and $\rho_s=B_s^M/Z_s$ for time period $M\ge4$. Each $D_s$ averages link sign changes with positive weights. Cyclic differentiation gives
$$
 \partial_s\log Z_s=ME\bar p/s,
$$
where $\bar p$ is the mean odd-link probability in $\rho_s$. For a spatial face $f=\operatorname{Tr}U_p$ one has $E_s f\ge2u$. Indeed use an axis of this face as time and vary the marked kinetic factor, divided by its scalar integral. Its eigenvalue ratios $I_{j+1}(\beta)/I_1(\beta)$ increase. They are products of consecutive ratios, each a mean under $e^{\beta t}(1-t^2)^{\nu-1/2}dt$ on $[-1,1]$ with derivative a variance. The other kinetic factors still have nonnegative spectrum, including those tilted by $s$. Gauge compression, sandwiching and tracing against the positive unchanged power preserve the order. Differentiating at the original coupling yields the claim.

**PROVED · Move a face through a square root.** Write
$$
 A=W^{1/2}(W^{1/2}K_sW^{1/2})^{M-1}W^{1/2}/Z_s,\quad
 \rho_s=CAC,\quad E_s f=\operatorname{Tr}(A M_f K_s).
$$
Insert the commuting gauge average into $A$ on the full space. It is positive as an operator and has nonnegative kernel. The following construction avoids applying an unbounded inverse to an arbitrary function. Factor $K=GG^*$ with $G(v,w)$ proportional to $\prod_e e^{-\beta|v_e-w_e|^2}$, $w_e\in\mathbb R^4$. Conditional on $v,v'$ in the product of two kernels, $2w-v=v'+\zeta$ with independent Gaussian noises of covariance $I_4/\beta$. Extend $f$ multilinearly, using quaternion conjugation on reversed edges. Define $H=G(v,w) f(2w-v)$. Then $GH^*=M_fK$. In $G=K^{1/2}J$ the polar factor is contractive, so $U=JH^*$ satisfies $K^{1/2}U=M_fK$ and $U^*U\le HH^*$.

**CHECKED · Constant.** The identity $4(\operatorname{Re}q)^2=|q|^2+\operatorname{tr}(x\mapsto qx\bar q)|_{\mathrm{Im}\,\mathbb H}$ splits the noise moment. The norm-square term averages to $(1+4/\beta)^4$. For the other term $E[\zeta x\bar\zeta]=0$ for imaginary $x$ by isotropy. Independence leaves the noiseless rotation with trace at most three. Cauchy–Schwarz under the bridge gives $|HH^*|\le4aK$ pointwise. Also $V=K^{1/2}M_f$ satisfies $|V^*V|\le4K$ pointwise. Put $X=UD_{\sqrt s}$ and $Y=VD_{\sqrt s}$. First use operator order for $J$, then kernel domination against the nonnegative kernels. This gives $\operatorname{Tr}AX^*X\le4a$, $\operatorname{Tr}AY^*Y\le4$ since $\operatorname{Tr}AK_s=1$.

**CHECKED · Count with one Cauchy–Schwarz inequality.** Let $F_j$ select $j$ odd labels among the four, $p_j=\operatorname{Tr}\rho_s F_j$, $a_j=\operatorname{Tr}(AF_j X^*X F_j)/4$ and define $b_j$ with $Y$. Both maps flip the four parities, by injectivity of $K^{1/2}$ for $U$. Thus the images at different $j$ are orthogonal and $\sum a_j\le a$, $\sum b_j\le1$. Use $CX=(CY)^*$ and $M_fK_sF_j=s^{j-2}CXF_j$. Apply trace Cauchy–Schwarz to $C F_{4-j} X F_j$ for $j=0,1$ and its adjoint $C F_j Y F_{4-j}$ for $j=2,3,4$. With $t=s^2>0$,
$$
\begin{aligned}
 u&\le s^{-2}\sqrt{p_4a_0}+s^{-1}\sqrt{p_3a_1}
       +\sqrt{p_2 b_2}+s\sqrt{p_3 b_1}+s^2\sqrt{p_4 b_0},\\
 u^2&\le(a+1)[p_2+(t^{-1}+t)p_3+(t^{-2}+t^2)p_4]\\
 &\le (a+1)\frac{1+t^2}{3t^2}\sum_j j p_j .
\end{aligned}
$$
There are $E$ spatial faces and four incidences per link. Hence $\bar p\ge3u^2s^4/[4(a+1)(1+s^4)]$. Integration against $ds/s$ gives $c(\beta)$, since $\int_0^1s^3/(1+s^4)\,ds=(\log2)/4$. Take $M$th roots and then $M\to\infty$ at fixed slice. The $s=0$ operator is precisely the all-even compression.

**ARGUED · Kill test.** Count joint parities represented by the proposed truncation before estimating any eigenvalue. Subexponentially many fail at once for retention of a fixed fraction of the leading eigenvalue as $\beta\to\infty$. This remains true with unlimited intertwiner multiplicities. It leaves open a coherent tensor with exponentially many patterns, a computation of a ratio with cancelling errors, and the vacuum of the other Gram convention $W^{1/2}KW^{1/2}$. The operators share nonzero eigenvalues. Their eigenvectors need separate treatment.

## 8 · Average the order of exposure after separating two walks

[Range of a walk](tools/exposure-walk-range.md) · [Kuang, YM-C1 §2](https://github.com/fykuang02/open-problem/blob/7bac6c25c74bf7a240a219d240d16d01c784ebeb/problems/PC-141/YM-C1/entropy-lift.md) · [Shen's geometry](https://github.com/Brandon3555-ops/pc141-ym-c1/blob/94bf321d3dd0b0d0fab01d7a8373ddd51778ff37/setup.md)

**CITED.** The submission proposes a full-link logarithmic Sobolev constant $4\cdot10^{10}$ in the Hilbert–Schmidt metric for even periods at least four, with signed half-trace couplings at most $0.7264$ in magnitude. It relies on estimates for conditional spins with arbitrary pins and a cluster estimate for the base variables. The endpoint in FINISH.md concerns a different property. The new number does not extend that endpoint.

**PROVED · Separate before summing.** Expose the fiber sites in a uniformly random order. At $i$, let $\lambda$ average the later sites and $F_i=\sqrt{\lambda f^2}$. Differentiation gives the direct gradient plus a covariance with the derivative of the action. Alternating two color averages telescopes that covariance. There are two path factors in each term. The first is a reverse path probability depending on all the pins. Apply Cauchy–Schwarz and sum it from its own starting point, using its **row** sum. The other factor uses the ordinary walk on the six-regular graph before pinning. Appending the last edge into $i$ gives the bound
$$
 |\nabla_i F_i|\le \sqrt{e_i}+A\sum_{n\ge0} y^n
 \sqrt{\sum_j e_j\,\Pr_j(X_0,\ldots,X_n\text{ later than }i,\ X_{n+1}=i)} ,
$$
where $e_j=\lambda|\nabla_j f|^2$. Here the input is $A=6(0.7264)(1.57)/\sqrt3$ and $y=0.99965$ in round units. The probability in this display is independent of the spin values. That allows conditional expectations of the energies to be removed.

**PROVED.** On summing squares of the inner roots over $i$ and averaging orders, the endpoint must be new and must come first among all distinct visited vertices. For a path of $N=n+2$ positions let $R_N$ count distinct vertices. The price at $j$ is
$$
 z_{n,j}=E_j[\mathbf1_{\mathrm{last\ is\ new}}/R_N].
$$
The $k$th discovery needs at least $k$ positions. Hence $\sum y^nz_{n,j}\le[-\log(1-y)-y]/y^2$. Triangle inequality followed by weighted Cauchy–Schwarz replaces the geometric price $1/(1-y)$ in the gradient norm by the square root of this last bound divided by $\sqrt{1-y}$. Averaging the pin-dependent walk in the same fashion would be unjustified.

**CHECKED · Removing the logarithm for a transitive component.** For a finite connected vertex-transitive graph with simple random walk,
$$
 z_{n,j}\le\frac{2}{\lfloor(n+2)/3\rfloor}\quad(n\ge1).
$$
Start uniformly by symmetry. Reverse the path by stationarity and reversibility. Break the first $3k$ positions into three blocks of $k=\lfloor N/3\rfloor$ positions. The reversed event implies no return to the first site in block one. Its probability is at most $r/k$, $r=E R_k$. Indeed summing the decreasing no-return probabilities up to length $k$ gives $r$ by reversal. The denominator dominates the maximum of the ranges in the other two blocks.

**CHECKED · Short proof of the inverse range estimate.** Stop a $k$-position block at the discovery of site number $\lfloor x\rfloor+1$. The conditional mean range including and following that stopping position is at most $r$ by transitivity and the strong Markov property. Hence $r\le x+r\Pr(R_k>x)$. Each subsequent block has conditional probability at most $x/r$ of range at most $x$. Integrate $\min(1,(tr)^{-2})$ for $t>0$ to obtain
$$
 E[1/\max(R_k^{(2)},R_k^{(3)})\mid\text{first block}]\le 2/r .
$$
This proves the bound. In particular $\sum y^n\sqrt{\sup_j z_{n,j}}=O((1-y)^{-1/2})$ as $y\uparrow1$ by comparison with the gamma integral.

**CHECKED · Rectangles.** This order of growth survives a bounded number $q$ of equal-sized vertex orbits under a group of graph automorphisms on each connected regular component. Use $r=\max_j E_jR_k$ and let $H$ bound the mean time to reach any other orbit. Each mean range is at least $r-H$ by waiting for a maximizing orbit and losing at most one site per delayed step. The stopped-block bound becomes $(x+H)/r\le (1+H)x/r$ for $x\ge1$ and the probability is zero for $x<1$. Reverse from stationarity and multiply the resulting **average** by at most $q$ for the worst initial vertex. The bound becomes $2q(1+H)/k$. In Shen's graph, translation preserving the two pair parities acts transitively on links of any one of the eight types (two bits and a group choice). Within a component the translating subgroup acts freely and preserves the component. The quotient has at most eight vertices and every allowed transition costs at least $1/6$ in probability. Thus $H$ is uniformly finite by trying paths of at most seven steps in successive windows.

**ARGUED · Decision.** Keep the paper's explicit bound at its stated $y$. The extra argument is useful if the contraction approaches one. Test the pinned derivative estimate at a single fully aligned high-field neighborhood before any chain-rule work. If there is no $y<1$ uniformly, or the second path law changes with the pins, the saving cannot repair it.

## 9 · Transport the angular part of an actual four-dimensional link conditional

[Damped SU(2) rotation](tools/staple-rotation.md) · [A. R. Cohen, Lemmas 8.2–8.3, pp. 15–16](https://hexagonmath.org/pdf/2701.01244v1#page=15)

**CITED · Dating and scope.** Today's [Hexagon release](https://hexagonmath.org/2701.01244v1) carries [version 2 dated 24 December](https://doi.org/10.5281/zenodo.25603198). Its claimed uniform lower bound $1.9\cdot10^{-4}$ is for the **Langevin** gap on gauge-invariant functions of a two-dimensional free rectangle. Theorem A uses two routes around a rectangle with a mean-square factor $(1+(I_3(4b)/I_1(4b))^{r(r-1)})/2$. It uses independent face variables. Theorem H instead gives a torus upper bound $2.4\max(l/L,l^2/b)$ at side lengths $l,L$ in the paper's units. The author reports no human verification. The following local identity can be isolated from those claims.

**PROVED · A motion preserving the tilted law.** For $X=x+i u\cdot\sigma$ and density proportional to $e^{\kappa x}$ relative to Haar, put $y=1+x$, $s=\kappa y$ and
$$
 \varepsilon=2\int_0^1 t\,e^{-s(1-t)}\,dt,\qquad
 A(X)=(1-\varepsilon)\operatorname{Ad}(X^{-1/2}).
$$
Use the short square root away from $-1$. In the adjoint formula the only denominator is $y$ in $u(u\cdot\eta)/y$. Since $1-\varepsilon=s/3+O(s^2)$, the product extends smoothly by zero. The vector field with velocity at time zero of $e^{t\eta}Xe^{-tA(X)\eta}$ preserves the law. In polar coordinates $u=\sqrt{1-x^2}\,n$, Haar is proportional to $\sqrt{1-x^2}\,dx\,dn$. The angular gradient of $n\cdot\eta$ has divergence $-2n\cdot\eta$. Substitution reduces zero weighted divergence to
$$
 y\partial_y\varepsilon+(2+\kappa y)\varepsilon=2 .
$$
The bounded solution is the integral above. Also $\varepsilon\ge(1+s/2)^{-1}$, by differentiating $s-2+(2+s)e^{-s}$, which starts at zero with nonnegative derivative. The preservation statement is infinitesimal. A finite step would have to integrate the field.

**CHECKED · A use that survives other faces.** Orient the six staples of a four-dimensional Wilson link $U$ so its conditional exponent is $\beta\operatorname{Re}(UH)$ with quaternion sum $H=r h$, $|h|=1$. Here $\operatorname{Re}$ is scalar part. With $r>0$, $X=Uh$ has exactly the above tilt $\kappa=\beta r$. Write $P_H g=E[g(U)\mid H]$ for this one-link integral, with fixed smooth $g$. For $\delta H\perp H$, use the unit round metric. Then
$$
 \boxed{|D_{\delta H}P_Hg|\le
 \frac{1-\varepsilon(2\beta r)}{r}|\delta H|\,P_H|\nabla g|
 \le\min\{1/r,\,2\beta/3\}|\delta H|\,P_H|\nabla g| .}
$$
Indeed vary $h$ to $h e^{t\eta}$ so $|\eta|=|\delta H|/r$. The derivative of $X e^{-t\eta}h^{-1}$ at fixed $X$ is an incoming right rotation. Apply the identity to $X^{-1}$, which has the same law. Its expectation can be replaced by that of a left rotation of magnitude $(1-\varepsilon)|\eta|$. Right translation by $h^{-1}$ preserves the metric. The last inequality follows from $1-e^{-v}\le v$ inside the integral. Thus cancellation of the staples introduces no $1/r$ blowup at fixed $\beta$. At $H=0$ differentiation of the original density is regular. For a radial derivative one still owes $\beta\operatorname{Cov}(g,\operatorname{Re}(Uh))$ per unit change of $r$.

**CHECKED · Cheap obstruction.** At an aligned environment $r=6$, a unit tangent variation of any one of the 18 distinct neighboring links (periods at least four) produces a unit angular variation of $H$. Since $P_H U=(I_2(\beta r)/I_1(\beta r))h^{-1}$, even the appropriate scalar coordinate of $U$ with Lipschitz norm one gives cost at least $I_2(6\beta)/(6I_1(6\beta))$ per neighbor. All 18 directions can target the same coordinate. Their sum tends to **three**. This kills the naive worst-case sum for unrestricted Lipschitz observables. A gauge-invariant test or a signed sum could be different. The calculation has no time-transfer interpretation by itself.

## 10 · Charge a sweep to one thermal ensemble

[Projection sweeps](tools/thermal-sweep.md) · [TheCosmicPattern, first theorem, TeX lines 36–58](https://github.com/TheCosmicPattern/yang-mills/blob/22eb508b158b826c8cea75f3ec0182027fb61cdc/arxiv_submission/YangMills_Residual.tex#L36-L58)

**CITED · Date.** This is a changed file with a 14 December manuscript date. I found no positive model credit in the text. **PROVED.** Let $P_1,\ldots,P_r$ be orthogonal projections, $S=P_r\cdots P_1$, $f_i=P_i f_{i-1}$, $f_0=f$. The losses $d_i=f_{i-1}-f_i$ have squared norms summing to $\|f\|^2-\|Sf\|^2$. They need not be mutually orthogonal. Each $d_i$ is orthogonal to $P_i f$. Thus
$$
 \|f\|^2-\operatorname{Re}\langle f,Sf\rangle=
 \sum_i\operatorname{Re}\langle (I-P_i)f,d_i\rangle
 \le\Big(\sum_i\|(I-P_i)f\|^2\Big)^{1/2}
    (\|f\|^2-\|Sf\|^2)^{1/2}.
$$
If the sweep norm off the common vacuum is $q<1$, the simultaneous defect there is at least $(1-q)/(1+q)$ times the norm squared. The argument never bounds a sum of $r$ arbitrary vectors by $r$ times a sum of squares.

**CHECKED · How much slack.** For $r$ successive projections onto lines with angles alternating between $\alpha$ and $-\alpha$, $q=\cos(2\alpha)^{r-1}$ at small $\alpha$. The horizontal unit vector has total defect $r\sin^2\alpha$. Its ratio to the guaranteed minimum tends to $r/(r-1)$ as $\alpha\to0$. Letting $r$ increase shows that a constant-factor improvement valid near one for all sweep lengths is impossible.

**CHECKED · A weaker input sufficient for this problem.** Suppose the projections act on the physical space and fix its vacuum. In the trace-class state $\rho=T^D/\operatorname{Tr}T^D$, write $\Pi$ for the vacuum projection and set
$$
 x=1-\operatorname{Tr}(\rho\Pi),\qquad
 d=\sum_i\operatorname{Tr}\rho(I-P_i),\qquad
 R=\operatorname{Re}\operatorname{Tr}\rho S-\operatorname{Tr}\rho\Pi .
$$
Use the preceding proof on the Hilbert–Schmidt vector $(I-\Pi)\sqrt\rho$, with the projections acting on the left. Its squared norm is $x$. For $x>0$ the squared final norm is at least $R^2/x$. Therefore $d\ge x(x-R)/(x+R)$ when $R<x$, by cancelling the common factor. The endpoint $R=-x<0$ is impossible by the first inequality. Including $R=x$ by inspection gives
$$
 x\le d+2\max(R,0).
$$
A bound $R\le qx$ for this **one** ensemble, with $0\le q<1$, gives $x\le d(1+q)/(1-q)$. Either upper bound at most $1-e^{-1/200}$ suffices, since $\operatorname{Tr}\rho^2\ge(1-x)^2$.

**ARGUED · Kill test.** A refresh built for a slice law fixes the square root of that law after conjugation into physical coordinates. Check that it fixes the actual vacuum. Otherwise the subtraction fails. Even if it does, an undisturbed topological label can make $R=x$ on the excited sector. Include the charged orbit of §1 as a test. Establishing $d$ and the subtracted return at physical time remains open. This is an alternative set of trace observables for a proposed block calculation.

## 11 · Which phase is being tested by a positive spectral difference?

[Compact phase test](tools/phase-return-edge.md) · [Ursachi, Theorems 1 and 4, pp. 2 and 5](https://zenodo.org/records/25891816/files/Yang_Mills_Three_Periods.pdf#page=2) · [Gonzalez, lines 117–153 and 216–250](https://github.com/vince-gonzalez/yang-mills-energy-decay/blob/1ea4b5904fa0c20a1f1ca9b475adc832c6d62aac/paper/paper.tex#L216-L250)

**ARGUED · Why it changes the question.** A pure phase suffices if it carries all the required local physics. Demanding uniform decay of an unselected mixture can demand a gap in every phase, including ones we would be entitled to discard. Conversely, choosing a different favorable phase for every observable need not give any gapped phase. Do the minimization only after combining observables.

**PROVED · Use positive weights and two times.** Suppose the eligible phases form a nonempty compact metric space $X$. Each $H_\chi\ge0$ has a one-dimensional vacuum and a nonzero excited space. Let $m_\chi$ be its lower excited edge. Take vectors $v_{\chi,i}$ with total span in every phase and continuous returns $R_{\chi,i}(s)=\langle v_{\chi,i},e^{-sH_\chi}v_{\chi,i}\rangle$ in $\chi$ at positive integer times. Put
$$
 Y_k(\chi)=\sum_{i=1}^k 2^{-i}
 \frac{R_{\chi,i}(k+1)-R_{\chi,i}(k+2)}{1+R_{\chi,i}(1)} .
$$
Then $(\min_\chi Y_k)^{1/k}\to e^{-\max_\chi m_\chi}$. The vacuum disappears under multiplication of each spectral measure by $z(1-z)$, $z=e^{-E}$. Normalizing as in the sum gives positive measures of mass at most one, weakly continuous by polynomial approximation. Totality detects every open interval with nonzero spectral projection. Therefore $\{m_\chi<r\}$ is open and the maximum is attained. In a maximizing phase $Y_k\le(1-2^{-k})e^{-k\max m_\chi}$. For $r>\max m_\chi$, use a bump in $(e^{-r},1)$ in one measure at each phase. Compactness gives finitely many indices with a uniform positive lower bound on at least one weighted bump everywhere. Eventually $Y_k\ge C_r e^{-kr}$ uniformly. This proves the formula including equality at a proposed threshold.

**CHECKED · The quantifier reverses under averaging.** For any full-support probability $\pi$ on the same space,
$$
 \left(\int_X Y_k\,d\pi\right)^{1/k}\longrightarrow e^{-\inf_\chi m_\chi}.
$$
For the lower bound just one bump on one open set of positive mass suffices for each $r>\inf m_\chi$. For the upper bound all spectra obey that common lower edge. Example with two phases of gap one and zero, the latter with excited levels $1/j$, and a total enumeration in each phase, gives limits $e^{-1}$ and one respectively. Full support and continuity matter even for an exceptional phase of measure zero.

**CHECKED · A direct finite obstruction.** For $0<c<1$ use the three fixed-time difference $(1+c)R(t+h)-cR(t)-R(t+2h)$. Its multiplier is $e^{-tE}(1-e^{-hE})(e^{-hE}-c)$. At each phase take the matrix of this form on the first $J$ words including their off-diagonal pairings. A phase with $m_\chi\ge-\log(c)/h$ exists exactly when for **every** $J$ the minimum over $\chi$ of its largest eigenvalue is nonpositive. This is the nested closed-set argument of Theorem 4, using continuity of mixed returns. With entrywise errors bounded by $\epsilon_J$, an observed minimum above $J\epsilon_J$ rules out that threshold. A single finite success proves no gap. Already two words can give a matrix with diagonals zero and positive off-diagonal element by mixing one level below threshold and one above in opposite combinations.

**CITED · One observable costs extra structure.** Gonzalez proposes instead the energy density and the positive difference of two analytically continued two-point functions. Positivity bounds this kernel by its diagonal, which removes low energies for the smeared field. Transport to the whole theory invokes Lorentz covariance, the stress tensor and translation Ward identities in a reconstructed pure phase. The crucial whole-space step is an outline in this text. I have not certified it. General spectral theory alone would miss a slow orthogonal summand.

**ARGUED · First use.** Try a short list of actual, renormalized, gauge-invariant words with a common phase selector. Test the mixed matrix before estimating its diagonal. A positive eigenvalue bounded away from the certified errors in every eligible phase kills that gap target. If the available lattice moments determine only the unselected mean, prove that the permitted selectors can localize a phase or explicitly accept the stronger all-phase obligation. If the good phases fail to form a closed subset because nontriviality is lost, the compactness argument needs a uniform lower normalization for some local two-point function.

## 12 · Shorten the circle while keeping its holonomy

[Pressure from a short circle](tools/short-circle-pressure.md) · [Ursachi, C1–C2 and C7–C9](https://zenodo.org/records/25891816/files/Pressure.pdf) · [Gonzalez, half-time estimate](https://github.com/vince-gonzalez/yang-mills-energy-decay/blob/1ea4b5904fa0c20a1f1ca9b475adc832c6d62aac/paper/paper.tex#L339-L359)

**CITED · Closest match to the Fable integral.** For a fixed compact matrix Lie group of positive dimension $d_G$, use the trace divided by representation dimension as in the lane, $L=\lceil\beta^{1/4}\rceil$, $\epsilon=\log\beta/L$. With three spatial sides at least $2L$ and product $V$, set $S_k=2\log Z_k-\log Z_{2k}$. Ursachi reports, uniformly for $3\le k\le\epsilon^{-1/4}$ at large $\beta$,
$$
 S_k/V\le C(k^{-3}+k\epsilon),\qquad
 k^3S_k/V\longrightarrow d_G\pi^2/24
 \quad\text{if }k\to\infty,\ k^4\epsilon\to0 .
$$
The paper cuts spatial boxes only. It retains the time holonomy in each box, compares the gauge-fixed pressure with a Gaussian determinant, and pays a boundary and approximation cost linear in the short period. The thermal part of the determinant contributes the inverse cube. Removing the seam in time would place a boundary precisely across the comparison. I did not verify the pressure comparison in full.

**CHECKED · From that input.** For even $N=2n\ge4L$ double the four sides one by one. Each defect at step $i$ has time $n$, transverse volume $V_i=2^{i-1}n^3$ and coefficient $2^{4-i}$. Convexity of $\log\sum\lambda_j^t$ makes $S_t$ nonincreasing. All four defects can therefore be bounded by their values at $k=\lfloor\epsilon^{-1/4}\rfloor$. As $\sum_i 2^{4-i}V_i=32n^3=4N^3$,
$$
 0\le A_N=16\log Z(n^4)-\log Z(N^4)
 =6N^4\int_0^\beta (P_n-P_N)(t)\,dt
 \le C' N^3(\log\beta)^{3/4}\beta^{-3/16}.
$$
Here $Z(n^4)$ denotes a four-cube and $P_n$ the mean normalized plaquette trace. Differentiation counts $6n^4$ faces and the constants cancel. The estimate is for the signed integral. At $N=2D$ the multiplier is exactly the lane's $96D^4$. Even an improvement to little-oh of surface order leaves a diverging allowance under logarithmic running. No small value for $A_N$ follows.

**CHECKED · Independent compatibility test.** Change to SU(3) and replace this $\beta$ by three times Takada's coupling. On their common window $k=m\to\infty$ with $m^4\log\beta/\beta^{1/4}\to0$ and spatial sides at least $2L$, the two claimed leading constants agree since $8\pi^2/24=\pi^2/3$. Together they predict $h/I\to1$. This is a check on normalizations. It supplies no absolute control of $h-I$ and no independent proof of either pressure estimate.

**CHECKED · Why a separate gap is still insufficient at this price.** Normalize the transfer by its simple top eigenvalue. If the logarithmic gap is $g$, then $S_n\le2e^{-(n-k)g}(e^{S_k}-1)$ for $n\ge k$, by the excited-trace argument of §2. Thus $(n-k)g\ge S_k+\log200$ would suffice for $S_n\le1/100$. On physical boxes with $g$ of order $1/n$, even $S_k$ itself diverges throughout the stated asymptotic window at $V\asymp n^3$. The time available cannot pay this hot entropy. A useful comparison has to reach periods proportional to $n$ or incorporate growth of the energies with level number.

**ARGUED · First test.** In one spatial gluing step, keep the difference of the two seam free energies at $k,2k$ intact before using any upper bound. Reject the approach if it still charges a positive error per boundary site independent of time winding. A pressure approximation accurate per unit volume cannot see the required absolute difference of partition logarithms.

## 13 · Force a rare boundary and measure a four-entry ratio

[Rare boundary test](tools/rare-boundary-ratio.md) · [Peng and Wu, Theorem 1, §§1–3, 9 and Appendix A](https://hexagonmath.org/pdf/2701.01144v1#page=17)

**CITED · Why look outside gauge theory.** The authors construct injective projected entangled pair states on the square lattice with exponential clustering in the trace-normalized open boundary law and a closing gap for the canonical sum of local parent projectors. The two-color example also has a uniform ratio gap for row transfer with both ends traced. Their three-color example gives different results for straight even and odd circumferences. They leave an all-straight-periods implication open. Their formalization section reports external kernel checks with scope qualifications on pp. 28–29. I did not replay them.

**PROVED · Construct the bad conditioning.** For two colors and bond dimension $D\ge3$, take $t=2^{-20}$, $f=t/4$, $d=\sqrt{1-f^2}$, $b=(t-f^2)/d$, $a=\sqrt{d^2-b^2}$. The two rows of $B$ are $(a,b,F)$ and $(0,d,F)$ with each entry of $F$ equal to $f/\sqrt{D-2}$. Their Gram matrix has diagonal one and off-diagonal $t$. A site keeps both its four labels and the color as physical registers, with amplitude the square root of the product of four row entries. Different label columns are orthogonal and have nonzero norm. Summing a matched interior leg gives a two-spin bond with weight one at agreement and $t$ otherwise. Tracing an exterior leg favors color zero by its larger row sum.

**PROVED · Read the hidden interaction.** Fix a common tail label $j$ on all but two opposite boundary legs at sites $v,w$. These labels produce no preference. Label zero pins to color zero. Let $G_{ab}$ be the four remaining diagonal Gram entries with $a,b\in\{0,j\}$. Expanding a bond as $t+(1-t)\mathbf1_{\rm equal}$ leaves independent fair colors on the connected components of the selected edges. Scalar factors cancel, giving
$$
 \frac{G_{00}G_{jj}}{G_{0j}G_{j0}}
 =\frac{\Pr(s_v=s_w=0)}{\Pr(s_v=0)\Pr(s_w=0)}
 =1+\Pr_{\rm free}(v\leftrightarrow w).
$$
A prescribed dual separating path of length $m$ costs at most $(2t)^m$ by sequential conditioning. Short paths must start near one of the ports or surround it. Their number is at most $64m4^m$ in the paper's count. Lengths at least $L/4$ can absorb the extra area factor on an $L$-square. Thus the connection probability stays positive uniformly at large size. The conditioning itself costs exponentially in $4L-2$ since, given the colors, each fixed neutral leg has independent probability $B(0,j)/r_s<1$, with $r_s$ the corresponding row sum.

**CHECKED · What the ratio certifies.** In an interaction decomposition of the negative logarithm of the normalized diagonal law, the mixed difference kills every term missing either port. The rest cost at most four times the sum of their sup norms. Thus ordinary covariance can decay exponentially while uniform locality of the logarithm fails. Orthogonal projection onto the range of an injective map $\Gamma$ contains $(\Gamma^*\Gamma)^{-1}$, so exponentially small weights in the normalized Gram law do not automatically suppress the relevant angles.

**ARGUED · First test.** Keep four positive Wilson boundary densities with a common exterior and two separated, gauge-invariant port choices. Use small port neighborhoods of positive measure or a specified continuous density. A persistent cross ratio away from one kills a proposed **uniform relative** factorization or summably local boundary logarithm. It need not obstruct the averaged purity in §6. For a nondiagonal operator, the logarithm of its diagonal need not be the diagonal of its logarithm. Apply this test only to a claimed classical law or an actual diagonalization. No implication from a parent Hamiltonian gap to the physical Wilson spectrum is used.

## 14 · Compare a Wilson bridge to a massive Gaussian bridge, layer by layer

[Two boundary predictors](tools/bridge-increments.md) · [Nick Oak, second notebook snapshot, §§1–2](https://github.com/btw-research/yang-mills/blob/532f9c25e26da4d22725d6e958fe7d93b9ba9a41/notes/bridge-renewal.md) · [credit and limitations](https://github.com/btw-research/yang-mills/blob/532f9c25e26da4d22725d6e958fe7d93b9ba9a41/NOTICE.md)

**PROVED · What to measure.** On a periodic lattice of time length $W$, let $P_{i,n}$ condition on everything outside a bridge of $n$ temporal layers starting at $i$. Release the temporal bonds and interior spatial links, retaining the two end slices. For an $L^2$ reading $F$ set $D_n=\sum_i\|(I-P_{i,n})F\|^2$, $d_n=D_n-D_{n-1}$. Sum over all origins in each of the following vectors,
$$
 a_i=(P_{i+1,n-1}-P_{i,n})F,\quad
 b_i=(P_{i,n-1}-P_{i,n})F,\quad
 w_i=(P_{i+1,n-2}-P_{i,n})F .
$$
They predict with one wing revealed, the other wing revealed or both revealed. By nested projection and reindexing, $\|a\|^2=\|b\|^2=d_n$, $\|w\|^2=d_n+d_{n-1}$, and $\langle a,w\rangle=\langle b,w\rangle=d_n$. The vectors live in a direct sum, so none of this assumes independence across origins.

**CHECKED · Choose a comparison mass before taking inequalities.** For arbitrary $0\le r_n<1$, $3\le n<W$, put
$$
 J_n=2\operatorname{Re}\langle a,b\rangle-2r_n d_n
           -\|a+b-(1+r_n)w\|^2,\qquad
 L_2=1,\quad L_n/L_{n-1}=\frac{1+r_n}{1-r_n}.
$$
Expansion gives $J_n=(1-r_n^2)d_n-(1+r_n)^2d_{n-1}$. Hence
$$
 D_N=D_1+d_2\sum_{j=2}^N L_j+
 \sum_{n=3}^N\frac{\sum_{j=n}^N L_j}{(1-r_n^2)L_n}J_n .
$$
The notebook uses $r_n=1/(n-1)$, giving $L_n=n(n-1)/2$. Dropping the negative square can lose an entire cancellation. Only the correlation of two specific predictors enters the signed test.

**CHECKED · A different reference.** For $\omega>0$ consider a scalar periodic Gaussian field with precision $2\cosh\omega$ on the diagonal and $-1$ on nearest neighbors. Given the bridge ends, the covariance of positions $1\le i\le j<n$ is
$$
 \frac{\sinh(i\omega)\sinh((n-j)\omega)}{\sinh\omega\,\sinh(n\omega)} .
$$
Indeed it vanishes at the ends and its second-order recurrence has a unit source at $j$. The correlation between positions $1,n-1$ is $r_n=\sinh\omega/\sinh((n-1)\omega)$. For the sum of all field values, symmetry makes the two one-wing regressions equal multiples of the two centered positions, and the two-wing regression divides their sum by $1+r_n$. Hence $J_n=0$ exactly at every size. Factoring the sums and differences of hyperbolic sines gives
$$
 \boxed{L_n=\frac{\tanh((n-1)\omega/2)\tanh(n\omega/2)}
 {\tanh(\omega/2)\tanh\omega}} .
$$
This recovers the notebook's polynomial as $\omega\downarrow0$ at fixed $n$. At fixed $\omega$ it saturates, changing the growth of $D_N$ from cubic to linear.

**ARGUED · The test I would run first on a neutral reading.** Set $\omega=a_{\rm mesh}\mu$ in fixed physical units for a candidate inverse length $\mu$. Use a translated sum of centered, renormalized local energy readings, keeping all gauge variables in the conditional average. The first quantity to bound is the **weighted sum** of $J_n$ for $n\omega$ between one and two, together with the initial $d_n$ at the start of that interval. A termwise bound on angular correlation is stronger than necessary. If the increments keep growing like $n^2$ well past this interval, the massive comparison has failed for that reading. A pass gives a bound on a family of conditional variances. Deriving a physical transfer estimate still requires a comparison of that family with low-energy vectors. The notebook's flux obstruction in §§3–6 assumes a nontrivial fundamental group and other matched estimates. It does not by itself settle the simply connected SU(2) case.

## What I would try, in order

**ARGUED · Verdict.** Six of the fourteen tools earn a trial. The first can rule out spending effort on a particular size. The next two ask for upper bounds on ordinary Wilson averages. The fourth and fifth form one possible way of keeping cancellations. The last checks whether the route through all thermal states asks for too much. The other eight are useful comparisons, warnings or ingredients. I found no proof of the missing uniform estimate.

### 1. Start with two small matrices from §1

**CHECKED.** On the intended trajectory normalize the positive physical transfer $P$ to a simple vacuum eigenvalue one. In one sector take actual vectors $v_j$ orthogonal to the vacuum, with Gram matrix $C$ and time matrix $K_{ij}(s)=\langle v_i,P^sv_j\rangle$. In the neutral sector this requires subtracting **vacuum** expectations. For $0<t\le s$,
$$
 \operatorname{tr}(C^+K(s))\ \le\ \theta_{\rm sector}(t).
$$
Here $C^+$ is the Moore–Penrose inverse and $\theta$ counts only excited weights. Indeed, writing $V$ for the column map, $VC^+V^*$ projects onto their span. Trace the compression and use $P^s\le P^t$. This is valid even with dependent vectors. A rigorous lower estimate needs a certified independent subspace or a one-sided bound that avoids inversion. For example $C\le A I$ with $A>0$ gives $\operatorname{tr}K(s)/A$ as a lower bound.

**CHECKED.** Use one matrix for neutral readings and another, block diagonal in the characters, for charged ones. At $s=\lfloor D/16\rfloor$ a lower bound **above $1/2$ on either side** kills the two-number test for every allowed $u$ on that box. Indeed the twist ratio constraint requires $\theta_{\rm ch}(u)\le(1+\theta_0(u))/3$, and $\theta_0(u)\le1/2$. Neither inequality follows from smallness of the other trace.

**CHECKED.** For the one-fold test put $b_*=1/100$, $c=e^{b_*}-1$. At $s=D$ the **sum** of the two compressed traces must be at most
$$
 T_*=\frac{c}{1+\sqrt{1-c^2}} .
$$
To see this, $h\le b_*$ implies $\theta\le c<1$ by the largest probability bound. Since $\sum_{i>0}q_i^{2D}\le\theta^2$, it also implies $(1+\theta)^2/(1+\theta^2)\le1+c$. Take the smaller root. In the other direction, a full upper bound $\theta\le e^{b_*/2}-1$ suffices. The interval between these thresholds is the entire uncertainty from ignoring the distribution of excited weights. A small **compression** alone never supplies that upper bound.

**ARGUED.** Start with a centered local energy and a centered squared winding loop in the neutral matrix and the three rotated probes of §1 on the charged side. Use the actual reflection collars in the time argument. Rejection at one size does not refute the existential quantifiers over $r,k$. The estimate in Pei's family says why this check is worth doing before an expensive uniform comparison.

### 2. Test the raw marginal in §6

**CHECKED.** With the notation there, a necessary condition for that sufficient comparison to succeed, even allowing $w=d=0$, is
$$
 E_{z,z'}\operatorname{Aff}(Q_{Y,z},Q_{Y,z'})
 \ \ge\ \left(\frac{1+e^{-1/200}}{2}\right)^2.
$$
This follows by substituting $a_{\min}$ into the budget. **ARGUED.** Try both cuts as the common marginal. Failure on both sides kills this choice of reference. Agreement after record-dependent reparametrization does not answer the question.

### 3. Test the signed increments in §14

**ARGUED.** On the same neutral energy readings, compare $d_n/L_n$ at the two ends of a physical octave. Its change is exactly the sum of $J_n/[(1-r_n^2)L_n]$ between them. Include the regression residual. Growth persisting through successive octaves where $L_n$ has saturated rejects a bounded comparison. The independent task after a pass is to control the states the readings missed.

### 4. Check two consecutive neutral returns in §2

**ARGUED.** Compare a single group projection on the entire cycle with the proposed cutting rule at two marks. Preserve the seam label until this equality has been checked. Reject any rule that creates a second vacuum, or gives a lower minorization whose inverse grows too fast to resolve time $D$.

### 5. Keep only the surviving coefficients in §3

**CHECKED.** The exact analytic error is
$$
 B_m(D_0)-B_m(\mathcal D)=
 2m\,\operatorname{Re}\!\left[-\sum_{\substack{j\ge1\\ j\ {\rm odd}}} f_{jm}
            +2\sum_{\substack{j\ge1\\ j\equiv2\pmod4}} f_{jm}\right].
$$
Indeed an averaged monomial on the first grid is zero unless its degree is $jm$, when it is $(-1)^j$. On the second, only even $j$ survive with sign $(-1)^{j/2}$. Every multiple of $4m$ cancels as well. **ARGUED.** Identify the normalization and the coefficient at one winding before seeking a uniform analytic disc. If there is no common period normalization, this calculation cannot compare the physical traces. Even a successful neutral comparison leaves a separate charge budget.

### 6. Ask the phase question in §11 in parallel with the lattice question

**ARGUED.** Keep a nonzero normalization for a local field and a common candidate phase for all the matrix entries. The first mixed two-word obstruction is inexpensive to state. If only averaged entries can be controlled, the difference between the maximum and infimum in §11 is a genuine extra requirement. Passing all finite tests would still require construction, compactness with nontriviality, identification of the physical observables and the short-distance conditions.

## What the scan counted

**CHECKED · Cutoff.** This is the 2 January morning pass. I opened the priority sources around 10:43 UTC and refreshed the main feeds and heads around 11:19 UTC (06:19 Eastern). Individual public search windows end at different times. The [second head comparison](work/recheck.tsv) has 38 unchanged and three changed among 41 tracked repositories. Those three were [agents software](https://github.com/openai/openai-agents-python/commit/285540d7289fc8fdd9efac3f56cf9e562709961e), an [open problems update](https://github.com/BoundlessResearch/OpenProblems/commit/2c9a558885fef3c065c86d245820d61b06f41552) and the [second notebook snapshot](https://github.com/btw-research/yang-mills/commit/532f9c25e26da4d22725d6e958fe7d93b9ba9a41) used in §14. I found no new institutional mathematics release at the priority labs in the refresh. The arXiv date query was still empty at 11:18:52 UTC. The later work on texts and disclosures used the captured candidate set. This leaves later Saturday postings open.

**CHECKED · Unit.** I screened **6,751 distinct paper records**. This includes preprints, dated revisions, independent research notes, written solutions and public formal theorem entries. One large notebook alone supplied 429 records. The counting unit is a separately identifiable result or manuscript, including separately titled pieces of some collections. Neither a GitHub repository nor one changed file automatically qualifies. Screening used titles, metadata, abstracts, text extraction, disclosure and subject filters. I read the selected arguments in depth. The count does not mean 6,751 proofs were read or verified.

**CHECKED · Sources.** A dated appearance uses the public release, submission, revision, commit, issue or DOI registration date supplied by that service. Where timestamps are available the collection uses 2 January UTC. An older result can first appear on a new service today. I grouped records by source URL, normalized title, same repository and path across formats, selected long title matches and [explicit joins](work/unions.tsv). Both false merges and missed aliases remain possible. The [prior comparison](work/prior.tsv) used the nearby 24–27 December and 1 January lists. Among final queued IDs, 584 had a normalized title match there before curation. I excluded identifiable unchanged GitHub repeats. I retained dated revisions and new venues. For example §9 has a [24 December title match](https://doi.org/10.5281/zenodo.25603198), §13 a [1 January match](https://doi.org/10.5281/zenodo.25867707) and §11 an [earlier Gonzalez version](https://github.com/vince-gonzalez/yang-mills-energy-decay/blob/38e288877d7fe38fbac7610a4031b0daad2c2749/paper/paper.tex). Today's date does not establish priority.

**CHECKED · How to read the table.** Appearances count retained records before merging mirrors. Signal counts appearances with an indication of AI assistance, including indirect indications. Distinct and queued assign a merged group to just one preferred link. A different member can supply the attribution. The Zenodo collection row separates papers split out of multi-work deposits. The other DataCite row excludes Zenodo.

| Source | Appearances | Signal | Distinct | Queued |
|---|---:|---:|---:|---:|
| [AIRR](https://airr.science/catalog.json) | 113 | 113 | 113 | 113 |
| [Other DataCite](https://api.datacite.org/dois) | 97 | 35 | 66 | 22 |
| [GitHub](work/projects.tsv) | 4,745 | 3,436 | 3,786 | 2,762 |
| [Hexagon](https://hexagonmath.org/search) | 553 | 550 | 553 | 550 |
| [Is It Solved](https://isitsolved.com/journal?kind=paper) | 6 | 6 | 6 | 6 |
| [MathPreprints](https://mathpreprints.org/u/davegoel/) | 31 | 31 | 31 | 31 |
| [Palomar](https://data.palomar-registry.org/browse/2027-01-02/1.json) | 79 | 79 | 78 | 78 |
| [Physics Commons](https://github.com/OpenRSI-Foundation/physics-commons/issues) | 710 | 710 | 710 | 710 |
| [Zenodo](https://zenodo.org/) | 1,274 | 757 | 1,164 | 714 |
| [Zenodo collections](work/zen-targets.tsv) | 194 | 102 | 188 | 100 |
| [aiXiv](https://aixiv.online/api/v1/corpus.jsonl) | 323 | 323 | 56 | 56 |
| **Total** | **8,125** | **6,142** | **6,751** | **5,142** |

### How to use the reading list

**CHECKED.** [AI reading list](work/ai-papers.tsv) has **5,142** headerless rows in ID, URL, title order. In the absence of a new institutional paper, I led with seven third-party records explicitly crediting models in creator or author information, then the most relevant papers. A model credit is no evidence of institutional authorship or endorsement. I included disclosed help with calculations, checking, formalization, translation or writing. I excluded work solely about AI where identifiable, keeping papers with a mathematical contribution of their own.

**CHECKED.** Join the ID to column one of [attribution evidence](work/ai-evidence.tsv). Its next four fields are the contributing ID, source, basis and evidence link. A page number is a PDF position. A declaration may apply to a whole collection. The [review subset](work/attribution-review.tsv) separates **839** groups supported only by a project README, **99** with only a candidate byline or abstract match, and **30** with a linked AI trajectory and positive AI time in the submission. I retained those 968 for recall. They deserve the first attribution checks. Even the remaining methods can be mistaken, particularly about the scope of an acknowledgement or whether a reference is a citation. The [file history](work/file-checks.tsv) and [49 file-specific credits](work/commit-evidence.tsv) distinguish a commit touching the manuscript from activity elsewhere in its repository.

**CHECKED.** [Screened records](work/screened.tsv) gives ID, source, link, title, topic flags, decision and number of appearances. The flags mark 259 gauge or closely related hits and 657 more general method hits, with 63 overlapping. They are search aids. The [alias map](work/aliases.tsv) accounts for 1,374 additional appearances. The [1,609 unresolved records](work/no-attribution.tsv) include Ursachi, Gonzalez and the source in §10. Lack of a usable disclosure leaves authorship unknown. There are [scope and duplication decisions](work/removed.tsv) and a [separate early filter](work/excluded.tsv). No public search can identify private work, all researcher affiliations or undeclared assistance.

### Where records can be missing

**CHECKED · Repositories.** The 101 public GitHub query strings returned 5,325 distinct repository names. The [project ledger](work/projects.tsv) has 5,295 rows after selection and follow-up. Search result caps, indexing delay, empty searches, validation failures on supplemental usernames and nine projects without accessible commits limit recall. Of 667 additional tree comparisons, 86 reported truncation and four failed lookup. The [file pass](work/ghread.log) covered 46,480 paths including 45,175 changed paths and auxiliary attribution files. It obtained 41,371 text records, set aside 4,790 parts and 102 out-of-scope paths, found 34 empty, and missed 183 fetches, 28 of them changed paths. These are file counts. Many are supporting files or multiple forms of a single work. I checked the [Physics Commons submissions](work/pc.tsv) against issue numbers 19209–21014. The latest retained submission was at 11:14:19 UTC. Public submissions can contain incorrect or unreviewed arguments.

**CHECKED · DOI sources.** The [DataCite windows](work/dc-pages.tsv) and overlapping follow-up gave 7,425 distinct registrations before subject filtering, 1,543 candidates and [1,409 family representatives](work/dc.tsv), including 1,312 from Zenodo. A moving page boundary can skip a record. The Zenodo text pass covered 1,000 landing records and 1,219 PDF attempts. It obtained usable text in 1,215 after recovery, with one empty and three unrecovered. Of 97 non-Zenodo representatives, there were 63 usable PDF texts. ResearchGate returned 23 HTTP 403 responses. Some image-only files remained unreadable. Other records were screened on the available metadata.

**CHECKED · Long texts.** A further [page pass](work/tails.log) found six disclosures beyond page 200, one at page 1,796. Other follow-ups found credits at pages 252, 377 and 705. Four long Zenodo records remained checked only through the first pass after HTTP 429 responses on repeat downloads. These were [25888754](https://doi.org/10.5281/zenodo.25888754), [25890925](https://doi.org/10.5281/zenodo.25890925), [25825769](https://doi.org/10.5281/zenodo.25825769) and [25889955](https://doi.org/10.5281/zenodo.25889955). None is classified as unassisted.

**CHECKED · Other indexes.** I used [Hexagon's author tags](work/hex.tsv), the AIRR release and revision flags, the original links behind aiXiv imports, journal disclosures and [Palomar's formalization fields](work/formal-evidence.json). A formalization credit can refer to turning an existing argument into a proof script. [World Research State](https://worldresearchstate.com/research/) supplied no 2 January items in its captured index. A DOI registration, a formalization and a public solution issue have different meanings. The source and evidence fields preserve those distinctions.

**CITED · Two near misses.** [Kuang's YM-C10](https://github.com/fykuang02/open-problem/tree/4de236ed9a9e5df4c88b8d21cc5185a99ee1955f/problems/PC-141/YM-C10) narrows the mean face in a planar $U(N)$ limit near coupling ten. [YM-C9](https://github.com/ruoguli/physics-commons-solutions/tree/57e0df50829a702b2b2acaf0109a1eea4a34a78f/problems/PC-141/) separates SU(3) character scores and controls a central-label tail. **ARGUED.** The first leaves the finite-rank two-volume difference of §12 uncontrolled. The second leaves the stability of the low labels open. I would not use either as evidence for the missing physical-scale bound.

**CHECKED · Reproduction and limits.** The [request log](work/requests.log), [refresh log](work/refresh.log), [queue totals](work/totals.tsv) and [checkpoint](work/checkpoint.md) record the pass. A DataCite server error was recovered by subdividing the window. I corrected a listing selector, a Figshare field name and a text-reader import. The machine declined a request to lower process priority. The work stayed within the scan, with no configuration changes, proofs launched, purchases, account creation, posts, commits or edits to the lane. I used the supplied lane revision label 72d12c2db. The copy did not provide independent revision metadata. I could not verify the requested model and effort settings from the session. All CHECKED mathematics here is by hand. No new kernel-checked result is claimed.

RESULT: 6751 papers screened, 14 tools taught, 6 I would try on Yang–Mills.
