# RB143i. Stop the Wilson integrations at a prescribed weak scale

21 December 2026 UTC. Working proof using a specified part of OpenAI's November RG construction. No formal replay or independent verification. The input is the producer **before** imposing a terminal coupling. The existence statement for a single tuned family alone would not justify the use below.

## 1. Statement

Use isotropic four-dimensional Wilson SU(2), unit quaternions, probability Haar and cost $\beta(1-\operatorname{ReTr}U_p/2)$ once per positive face. Write
$$
                     \kappa=11/(3\pi^2).
$$
Fix $\eta>0$. There are fixed integers $J\ge4$, odd $L\ge3$, a fixed patch kernel and fixed positive constants as below. For all sufficiently large $\beta$ and every $n\ge1$ with
$$
               r=L^n,\qquad (\kappa+\eta)\log r\le\beta,              \tag{1}
$$
one can choose arbitrarily large coarse four-tori of side $P$, with $P$ a multiple of any requested integer. On the fine torus of side $rP$ take the **given** $\beta$. Its normalized law goes by $n$ local probability kernels to the following normalized law on side $P$.

* It is a lawful representation of [History, lines 154–175][hist], with $\alpha=\beta-\kappa\log r$ as hatted parameter at level zero, and actual coefficient $b$ with $|b-\alpha|\le(\eta/4)\log r$. In particular $b\asymp_\eta\alpha\asymp_\eta\beta\to\infty$. The threshold is $t=\alpha^{-1/2}H$, $H=\exp((\log\log\alpha)^2)$. Thus $H$ beats every fixed power of $\log b$ and is $b^{o(1)}$.
* All parameters of the **stage** are fixed, in particular the direct and linear clip coefficients $a,d>0$, relaxation $\rho>0$, path width $\sigma>0$ and row, cubic and quartic absolute budgets $C$. The two-slot loop budget is $2H^\theta$ with fixed $\theta>0$. The regular and forced budgets are $\alpha^{-11/10}$ and $\exp(-H^{1/5})$. The path arrays and the coefficients inside these budgets may change. The exact density and the distinctions between these budgets matter for the local Gaussian comparison below the stopping scale.
* If a bounded gauge invariant observable reads a finite set of coarse links, its conditional expectation given the fine input is gauge invariant and has the same bound. Each coarse endpoint $x$ needs fine sites only within distance $C_J r$ of $r x$ in max norm. Observables with disjoint enlarged neighborhoods have conditionally independent outputs, increasing $C_J$ to include all intermediate randomness. Translations by coarse integers and signed coordinate permutations intertwine with this map. The finite kernels used in the map include the actual coefficients at every level, which may depend on the chosen auxiliary torus.

The proof does not assert convergence for the tuned November family at its own physical scale. In that regime (1) has no fixed margin.

## 2. Exact source interface

All links here refer to [the OpenAI source tree][tree] at c1bb5a5566b2bad9d593980d470439f815895317. We use the following mathematical inputs as argued. The line numbers distinguish a proved intermediate interface from a request to supply it. No assumption of a mass gap or of the weak-limit value of any Wilson observable enters.

1. [Law][law] lines 29, 55–58, [MatrixGroup][mat] lines 116–122 and [Colors][col] lines 173–184 fix the normalization. In the defining SU(2) representation the metric is $-\operatorname{ReTr}(XY)/2$, the three unit imaginaries have commutator twice the oriented third, and the trace of the square of each adjoint generator is $-8$. Thus the Casimir in those coordinates is $8$ and the slope in the history is $11\cdot8/(24\pi^2)$. The chord is Euclidean distance to $1$ on the unit three-sphere and curvature is the imaginary part in that orthonormal frame. This is a closed unitary matrix group, with the nonabelian real simplicity required by [Lie, lines 178–182](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Gauge/Lie.lean). The imaginary quaternions form the full Lie algebra and their cross product with any nonzero vector spans its orthogonal plane, ruling out a proper nonzero ideal.
2. Use [Pick][pick] lines 137–143 for a common kernel with penalty one, and [Finish][finish] lines 22–25, lemma `himalayasV`, with the choices through the delay request in [Producer][producer] lines 22–45. Specifically take first order index 4, orders $6+i$, powers $2+i$, support exponents $100+i$, constant $Q=1$. Choose one admissible floor and freeze the sheet $M.p$ **before** its block ratios. The part of the lemma used is universal over the rolls $P'$ of this sheet. For fixed rolls and the remaining choices it supplies delays. For any admitted bar, the lemma supplies a wait majorant. Every further wait increasing its three bounds, and every level system paid for that wait with the divisor property, gives a directed instance with those levels, a factor and its archive. The producer's other objectives are unused. In particular we need the quantifier over enlarged waits and the archive for that same instance.
3. [Intent][intent] lines 24–52, 115–164 define the sheet, rolls, bar, waits and payment. The block constraints hold for **all sufficiently large odd** choices at each stage by lines 53–84. [Divisors][div] lines 21–26 give a paid level system with arbitrarily late periods divisible by each given integer. [History][hist] lines 53–146 define the parameters, scale and kernel requirements. [Scale][scale] defines the denominator by multiplication from one.
4. In [Core][core] lines 73–88 use exactly the local construction of `hp N p : Y.Issues N p` **up to but excluding** the invocation of `Y.races`. This is inside the proof of `winnowCanonical`. It uses the archive for the initial curve and the factor for its steps. It is not an inference from the output of shooting. In [Criteria][criteria] lines 63–106, these clauses give a curve of exact raw starters over the whole top band and, for **every closed interval**, one advance of any live curve whose coefficients are inside the current band. The output is live, with exact equality of unnormalized densities under the push and an additive drift bound. Output membership in the next band must be proved. Curve restriction is lines 59–62. This interface is essential. Using only the final history or replacing the pressure by the scalar coefficient would not give it.

## 3. Parameter choices and descent

Let $J$ be the first index of the frozen sheet and $D$ the drift of its stage. Choose the rolls once with first length $L$ so large that $D/\log L\le\eta/4$. In the running finite maximum of the thresholds in the rolls existence proof include a constant lower threshold for this purpose. This is allowed **before** the remaining requests in item 2. Keep the menus, exchange and postage choices there, the allowed wages and a positive constant upper request for protection. Freeze the resulting delays (one may take the permitted extension equal to itself).

For the given input (1) use bar value **exactly** $\alpha$. This is an allowed bar for large $\beta$, since $\alpha\ge\beta\eta/(\kappa+\eta)$ and the remaining threshold condition holds for every large real value by [Length][length] lines 19–39. Starting with a zero wait, take the majorant from item 2. Replace its window at every stage by the maximum of its previous value and $n$. This remains sublinear in the real scale argument for each fixed request. The instance is allowed to change with $\beta,n$. Obtain paid levels by item 3. By the run condition at $J$, the index is $J$ at some $k\ge n$. By monotonicity and the first index it is $J$ **throughout** $0,\ldots,n$. The same-factor condition gives block length $L$ on each step. Thus
$$
                \widehat\beta_i=\alpha+\kappa i\log L,\qquad
                \widehat\beta_n=\beta .
$$
Pick the period after this choice. The first-level stage, width, coefficients of the clip, kernel choices and $L$ are unchanged across requests. The bar, schedule beyond the used levels, and produced interactions need not be.

At depth $N=n$ restrict item 4's initial curve to the singleton interval $[\beta,\beta]$. At each successive application of the advance use this same interval. Its variable indexes the original input. The running coefficient is a value of the curve. The drift gives inductively
$$
     |\beta_i-\widehat\beta_i|\le(n-i)D\le(\eta/4)\log r\le\alpha/4.
$$
This is inside $[\widehat\beta_i/2,2\widehat\beta_i]$ at every step, closing the induction. The bottom live representation gives the asserted constants. The equality of the pushes includes the scalar vacuum term. Normalizing is valid because [Block][block] and the branch conditions give probability kernels and the original finite partition is strictly positive. This proves the needed statement without solving the terminal equation.

## 4. Locality of the return to the original law

Use [Patch][patch] lines 41–55, 93–179 and [Block][block] lines 17–72, 112–134. Given the finer field, draw independent site tags with frame probabilities. Conditional on those tags draw independent bond tags with predictor probabilities, then independent group noises about the predictions. The site probabilities sum to one by the eligibility clause, and the bond probabilities by the convolved weight or the uniform choice. This realizes exactly the finite sum defining the density. The minimizing frame on its branch is unique, hence fixed by the data inspected in its patch, even though selected by an existence proof. The same holds for the best predictor on its branch. On the alternate branches the formulas use the tags and coordinate paths. The routes stay inside their endpoint box, connectors use a straight path of length $L$, and the patch radius is $(J+3)L$. Thus one step needs at most $(J+6)L$ around the embedded endpoints. In the iteration sum the geometric radii, taking for example $C_J=4(J+6)$. All contributing site and bond tags and link noises lie in the corresponding backward neighborhoods. Conditional independence on separated sets follows by using independent random numbers for these draws. Kernel gauge and signed spatial and temporal equivariance are the level system's block control [History][hist] lines 109–125, with Haar invariant under all changes of variables. This proves the last assertion of §1.

Verification is by source inspection only at this checkpoint. The transitive formal construction, the use of the interval before shooting and the uniformity on prolonged first stages need independent review.

[tree]: https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean
[hist]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/History.lean
[law]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Wilson/Law.lean
[mat]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Gauge/MatrixGroup.lean
[col]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Gauge/Colors.lean
[pick]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Branch/Pick.lean
[finish]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Extension/UV/Canon/Finish.lean
[producer]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Extension/UV/Canon/Producer.lean
[intent]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Price/Intent.lean
[div]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/Pane/Divisors.lean
[scale]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Lattice/Scale.lean
[core]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Extension/UV/Canon/Core.lean
[criteria]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Shoot/Criteria.lean
[length]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Price/Length.lean
[patch]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Patch.lean
[block]: https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Block.lean
