# PL131. A whole Wilson row with the earlier successes paid

21 December 2026. Working argument on [LP130](lifts130.md) and [WH129](whole129.md), no empirical or arithmetic input. The conditional sampling below is on continuous links. An actual Wilson estimate removes high angular moments uniformly, including on the selected histories. The remaining low moments are uncontrolled.

## 1. Two lifts at the same period

Use LP130 §1 exactly. Pure isotropic four-dimensional Wilson SU(2), probability Haar, face cost $\beta(1-\operatorname{ReTr}U_f/2)$, both spatial half weights, all temporal integrations, actual Perron divisor and an independent uniform flat average in each quarter. At spatial side $s$ and period $2p$ take the **raw** antipodes $X,Y$ of law $F$, $D=F_X\otimes F_Y$, $g=\log\operatorname{Tr} P_0 R^{2p}$. For $a=\operatorname{Aff}(F,D)$, LP130 (3) before coding gives $g/2\le-\log a\le 3g/2$.

Reveal all of $X$, then the $N=3s^3$ links of $Y$ in any fixed order. At a prefix $w=(X,Y_{<i})$ let $f,h$ be the next-link densities with and without $X$, always under the original law. Define
$$
 M=(f+h)/2,\quad d=(f-h)/(f+h),\quad
 L=M(1-d^2)=2fh/(f+h).
$$
Start with the actual $X$ marginal. Successive $M$ kernels give a probability $P$. Successive $L$ kernels give subprobabilities of masses $r_i$ after $i$ links, $r_0=1$. Write $Q_i$ for their normalizations. With $u_i$ the proposed next link define
$$
 V_i(w)=\int M d^2,\qquad J=\sum_i-\log(1-d(w,u_i)^2).
$$
Then
$$
 \boxed{\quad g/2\le -\log r_N
 =-\log E_P e^{-J}
 =\sum_i -\log(1-E_{Q_{i-1}}V_i)\le3g .\quad}                    \tag{1}
$$
Indeed $L\le\sqrt{fh}$ and $LM=fh$. Multiplying before integrating and using Cauchy against the normalized **entire** proposal gives $a^2\le r_N\le a$. The sum is the chain of actual conditional success prices. Replacing $Q_{i-1}$ by the proposal or the true prefix can change that chain. At every stage $D_{\rm KL}(Q_i\Vert P_{\le i})\le-\log r_i$ directly. Also $D_{\rm KL}(Q_i\Vert F_{\le i})+D_{\rm KL}(Q_i\Vert D_{\le i})\le-2\log r_i$ by $L\le\sqrt{fh}$. All prefixes here include $X$.

Thus LP130 (4)'s whole-row lower tail at this same period is equivalent to $P(J\le u)\ge e^{-u}$ for some $u=o(s)$, by splitting the exponential expectation at a threshold and by restriction in the other direction. In this version there is one term per physical link. Taking just $\sum d^2$ in $J$ would miss near-disjoint conditional laws.

## 2. A Wilson estimate after every prior success

For any fixed $A>0$ the following replacements in (1) cost $O(s^{-A})$ **in total log mass**, uniformly in $p$ and $\beta$. Use the true prefixes and retain just Haar polynomial moments of $f,h$ through degree
$$
 k=\lceil C_A(1+\beta+\log s)\rceil .                              \tag{2}
$$
This is a restriction on the next-link observable only. Both the conditioning and the remaining circle integrations are exact.

Indeed condition on all other links and flat signs. In unit quaternion coordinates the six incident plaquettes give the density
$$
 \phi_b(u)=e^{b\cdot u}/\int e^{b\cdot v}\,dv,\qquad |b|\le6\beta .
$$
Both forecasts are positive mixtures of these densities with their respective posterior weights. In particular both are at least $e^{-12\beta}$. Taylor expansion through $k$ has uniform absolute error at most $e^{12\beta}(6\beta)^{k+1}/(k+1)!$ for each normalized exponential, leaving its denominator unchanged. The Haar orthogonal projection onto polynomial restrictions of degree at most $k$ has sup norm at most the square root of the dimension, by Cauchy and the constant diagonal of its kernel by rotations. The dimension is $O((1+k)^3)$ by reducing the fourth coordinate squared. Comparing to the Taylor polynomial and using $n!\ge(n/e)^n$ shows the projected forecasts are positive, normalized and within relative $s^{-A-5}$ of the originals, by increasing $C_A$. They are obtained from the indicated moments.

Monotonicity and degree-one homogeneity give the same relative error for $L$. This holds even when $\int L$ is exponentially small. Multiply over any prefix, integrate, then normalize. All prefix masses change by log $O(Ns^{-A-5})$ and the normalized prefix densities by at most twice that log bound. One can instead keep $Q_{i-1}$ exact and replace only the current integral of $L$ in each term. Neither assertion uses a count of typical runs. The prior finite-rank construction [AL26S](alpoge26-spectrum.md) concerns a transfer approximation. Here no accumulated error proportional to the number of time slices appears.

A simultaneous finite pin version is also possible. For $B=1+\beta$ take a positive Haar quadrature on the unit three-sphere of degree $l=\lceil C_A B(B+\log s)\rceil$, using $O((1+l)^3)$ nodes. Such a rule follows by taking the Haar moment vector in the convex hull of the evaluation vectors and eliminating affine dependences. Evaluate the full antipodal density against the product rules, normalize it and form its own two marginals. Its log affinity differs from $\log a$ by $O(s^{-A})$.

To see this, in any one variable each of the raw joint density and the product of marginals is a positive mixture of $e^{b\cdot u}$ with $|b|\le6\beta$, including constant multipliers. Divide each by its value at zero in this extension. On $u_j=\cos z_j$, $|\Im z_j|\le c/B$ for small absolute $c$, the exponentials have arguments of magnitude below $\pi/4$. Thus both mixtures and the product of their principal square roots are analytic there, bounded by $e^{CB}$, and at least $e^{-CB}$ on the real sphere. Shifting the four Fourier contours bounds coefficients by $e^{CB-c\|n\|_1/B}$. Keep frequencies $|n_j|\le\lfloor l/4\rfloor$. Evenness in each coordinate makes this a polynomial of degree at most $l$ in total. The discarded sum is $O(B^4 e^{CB-cl/(4B)})$, giving relative accuracy $s^{-A-5}$ with sufficient constant. Positivity lets us replace one coordinate at a time, with all others arbitrary. Apply this first to the two marginals with the opposite row fixed, then to the normalizer and the affinity integrand. The finite rule does not replace a vertex gauge projector. At WH129 growth the log alphabet per link here is $O_A(\log(2+\beta+\log s))$. The full table can still be exponentially large.

## 3. Posterior calls and the price of repeated labels

Propose $u$ from $M$ by a fair choice of the two circles. For a label at that $u$, repeat a fresh fair choice and an independent circle with just its indicated pins. Retain the chosen sign ($+$ for $f$) with probability $\phi_b(u)/B_0$, otherwise repeat. One may take $B_0=C(1+\beta)^{3/2}$ since a spherical cap of radius $(1+|b|)^{-1/2}$ about the maximum has Haar mass at least $c(1+|b|)^{-3/2}$ and exponent loss at most one. Conditional on $u$ the accepted label has mean $d$ and costs $B_0/M(u)$ expected posterior calls, hence **exactly** $B_0$ averaged over the proposal at any surviving prefix. The signs and the accepted circles require fresh trials.

For $j=2N$ independent labels accept this link with probability $1-\bar\sigma^2$, using their mean. Its expectation is $(1-1/j)(1-d^2)$. The earlier-success law is exactly $Q_i$ and final acceptance is $(1-1/j)^N r_N\ge r_N/2$. This costs $O(B_0 N^2)$ expected posterior calls per outer attempt. Reusing one label throughout gives zero acceptance.

Here is a faster rate test. First propose the whole path by $P$. Use [LP130 (5)](lifts130.md) on the independent bounded labels at the realized links. Its proof uses only boundedness and the prescribed means. In addition require an independent test per link. Draw $k'=\lceil256\log(2N)\rceil$ labels. If each sign occurs at least $k'/8$ times, pass. Otherwise pass only if two new labels disagree. Writing $t=1-d^2$, the latter probability is $t/2$.

For $|d|\le1/2$ the extra test passes with probability at least $1-2e^{-k'/32}$ by the bounded Bernoulli tail. For $|d|>1/2$ it passes with probability at least $t/2\ge t^4$. When $t\le2^{-16}$ the minority probability is at most $t/2$, so the first route to passage has probability at most $(128t)^{k'/8}\le t/2$. Hence total passage then costs probability at most $t$. Elsewhere $-\log t\le 2^{16}d^2$. Together with LP130 (5), the conditional success lies between $c e^{-C J}$ and $C e^{-c J}$ for absolute $0<c<1<C$. Its mean $\rho$ is therefore between $c r_N^C$ and $C r_N^c$ by Jensen. This comparison uses $P$ throughout.

The LP130 cap gives $O(N\log(2N))$ accepted labels. A safe expectation for **posterior calls** is $O(B_0 N\log^2(2N))$. For each link and scale in LP130 the mean offered count is the scale and the maximum batch total per offer is $O(\log(2N))$ divided by the scale. Charge every potential label, independently of its value, before averaging $B_0/M(u)$ over $u$. The cap alone need not account for correlation between label demand and $1/M(u)$. At $\rho\ge e^{-v}$, $\lceil e^v/(\eta z^2)\rceil$ independent attempts suffice for relative error $z$ with failure probability at most $\eta$ by Chebyshev. Each hard-pin posterior call can use rejection from the free Haar links and sign priors with the pins fixed, at most $e^{24\beta p s^3}$ proposals in expectation by the face range. These are ideal sampling bounds.

## 4. Decision, controls and readings

At $2p\sim Cm\log S$, $S=s/m$ on WH129 (1), seek $\sum_i-\log E_{Q_{i-1}}\int L=o(s)$ using (2). A lower of order $s$ for that sum along a subsequence defeats this choice of $C$. On WH129's phase, reflection, comparison and fixed-window refinement inputs the upper would give the full centered edge $2/C$, hence contraction by $e^{-2t/C}$ over a further physical $t$ after any prior wait. The full-row upper, identification with an interacting continuum theory and vacuum uniqueness on that target remain open.

For $\lfloor S^3\rfloor$ independent binary modes at fixed energy $E>2/C$, log heat is $S^{3-CE+o(1)}=o(s)$. A hidden additional binary mode of energy zero or arbitrarily close to zero costs at most $\log 2$ and still passes. For $\lfloor(S/\log S)^3\rfloor$ modes at $1/\log S$, log heat is of order their count and (1) fails the sublinear budget. Compare the zero-deleted massless Bose lower in [GA30](activation30.md). These are spectral controls, without Wilson phase or totality inputs. [Checks](period131.py) include a wrong survivor law, repeated labels and a missing normalization.

After [the earlier reading](reading-alpoge.md), revisited Levent Alpöge's [outline](https://alpo.ge/remark.pdf), p. 3 footnote 4 and p. 4 items 8–10, 12, 14–16. The multiplicity at square-root length, lift price, divisibility, common Bessel period and further column estimate are separate. In the [November mirror][nov] Formalism/ThetaLiftIndependence/Statement.lean 10–45 includes the weighted composition and product of denominators. Under Development/AbelianVarietyTheory/Proofs, TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 uses the tower and three rung hypotheses. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 retains both normalizations, checks decay at each stage and exchanges finite sums. Here $LM=fh$ on one common path and the whole product of label penalties survives.

Separately read the [December Alpöge–Anonymous–Claude source list](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), target table and build. In the [December mirror][dec], M40988.lean 12–28 defines the profile and truncation, M29208.lean 18–58 the shares and displacement, M71675.lean 30–48 separate approximation and weighted constraints. M56340.lean 284–328 sums singleton bounds with nonnegative weights, M62381.lean 21–62 budgets square-root rounding and M98999.lean 46–109 separates the tail and shift. In (2) the one-link error is relative before multiplying over selected histories. No archive comparison, Lean replay or transfer of a divisibility theorem. Targeted searches on main, open PRs and the literature for Wilson heat, posterior affinity and sequential Hellinger processes furnished no further physical bound used here.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P
