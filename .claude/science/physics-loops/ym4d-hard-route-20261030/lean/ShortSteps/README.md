# Wilson torus tests and the scalar SU(2) limit

The continuum problem is open. The current
[work log](../../parts/gap--short-steps.md) has check receipts,
source revisions, failed steps and remaining obligations.

## Results

Write Zₙ(t,β) for the periodic Wilson integral on t × (2n)³ with
Haar mass one and one term 1 − Re tr(Uₚ)/2 per geometric
plaquette. Define

    Pₙ(β) = 2 log Zₙ(n,β) − log Zₙ(2n,β).

Both integrals use the same spatial cube. No infinite-volume free
energy has to be subtracted.

* [fixed_gap](Fixed.lean) gives a Wilson transfer gap of at least
  log(5/3)/3 in lattice units on every spatial cube of integer side
  at least six, for every 0 < β ≤ 1/2000. This is unconditional
  within the model of [GapChain](../gapchain/GapChain/Assembly.lean).
* [su2](Application.lean) keeps the witnesses of the imported
  fixed-observable limit. Fix a positive integer A. At arbitrarily
  large indices j of the extracted sequence, suppose one integer
  n in [800, A L^(Kⱼ)] has Pₙ(βⱼ) ≤ log(23/22). Then the centred
  scalar limit has a unique vacuum and a positive gap at rate
  gapRate(262144 A). The same test with the Pfaffian-weighted sum
  in place of Z gives gapRate(1024 A). The size n may vary with j.
  The bare coupling βⱼ is the one prescribed at that index.
* [su2_located](Location.lean) supplies a sequence with a positive
  lower bound on the physical size of any passing box at late
  cutoffs. This also proves a family of inequalities between the
  mean actions on the two tori. See [the size bound](#how-small-a-physical-length-is-possible).
* The fixed interval does not supply the hypothesis of su2.
  In the imported construction βⱼ/(Kⱼ log L) tends to 11/(3π²).
  A scalar result by itself would also leave the full field
  content and the other gauge groups in the
  [contract](../../library/cmtev-contract-r8.md) open.

## Two estimates behind the results

Fix the time n and two spatial periods. Vary the third period b.
Let y(b) be the sum over excited eigenvalue ratios raised to n.
Crossing, followed by monotonicity in the exchanged direction,
bounds the log inverse purity at b ≥ 2n by

    (b/n) log(1 + y(2n)).

The inverse purity at b is at least (1+y(b))²/(1+y(b)²).
To use the small root of the resulting quadratic one needs a
second bound. Since each ratio is at most one, the inverse purity
is also at least 1+y(b). See [invert and cross](Crossing.lean).

On the spatial cube of side 2n write yₙ for the excited sum at
time n. Lengthen the three spatial sides successively and finally
increase the time. [Double](Double.lean) gives 90 y₂ₙ ≤ (90 yₙ)²
from yₙ ≤ 1/150. [Grow](Grow.lean) gives

    (42 yₘ)⁵ ≤ (42 yₙ)⁶,     m = ⌈6n/5⌉, n ≥ 800, yₙ ≤ 1/42.

[Iterate](Iterate.lean) controls all intermediate integers.
[Width](Width.lean) compares the ordinary and neutral traces at
the aspect needed by the calibrated argument.

For the small-β initial value, colour the plaquette (x,i,j) with
i < j by (i,j,xⱼ mod 2). On even spatial periods, the first edge
(x,i) is private to that plaquette within its colour. Other edges
can be shared. Haar invariance under multiplying the first link
by −1 reverses just this trace within the colour. The cosh bound
applied successively gives an exponential moment for each colour.
Convexity combines the twelve moments. On V sites,

    log Z ≤ (−6β + 36β²) V.

Jensen on double time cancels the linear term. For n = 3 one gets
P₃ ≤ 46656 β². This controls the starting value at strong coupling.
The error grows like the volume, which limits this calculation.

## Dependence on β

Let A(t) be the expected **total** action under the Wilson weight
at time period t on the same spatial cube. [Response](Response.lean)
differentiates under the integral sign to give

    Dₙ(β) = Pₙ′(β) = A(2n) − 2 A(n).

Put H = log(65/64), l = log(77/76), n₀ = 1536 and
nₖ₊₁ = ⌈6nₖ/5⌉. [Band](Band.lean) gives P at the next size ≤ l
if P at the current size is ≤ H, at the same β. Here H − l
is at least 3/1235.

[Calibration](Calibration.lean) gives a necessary condition if the
scalar conclusion at gapRate(262144 × 1920) fails. All sizes on
this sequence must reach H. Let τₖ be the first positive coupling
at which P at size nₖ reaches H. The τₖ are strictly increasing.
There is one sequence of points σₖ between consecutive τₖ where
P at size nₖ₊₁ lies strictly inside the band. Write dₖ for D at
that size and coupling. Every dₖ is positive, and at all sufficiently
late cutoffs, for N = ⌈14βⱼ⌉,

    τ_N ≤ βⱼ,     ∑_{k<N} (H − l)/dₖ < βⱼ.

More than half of these N values dₖ exceed 1/60. The argument uses
the last visit to l before reaching H and the mean value theorem.
No monotonicity in β is assumed. The alternative is inclusive.
The existence of such a sequence would not show that a gap fails.

[Physical](Physical.lean) also treats a fixed distance B back from
βⱼ. Suppose at arbitrarily large cutoffs some size nᵢ ≤ A L^(Kⱼ)
has P ≤ H at a positive coupling a in [βⱼ − B, βⱼ]. At each
of the next r sizes assume D ≤ C on (a,βⱼ) only where l < P < H.
If A is a fixed positive integer, C ≥ 0 and C B < 3r/1235,
the scalar conclusion follows with
rate gapRate(262144 × 2ʳ A). These hypotheses are open. In
particular neither the bounded coupling shift nor its action
bound follows from the fixed-coupling proof.

## How small a physical length is possible?

[su2_located](Location.lean) uses the [passage extraction](../Excitation/Passage.lean)
for the same prescribed reference level. Write Sⱼ = L^(Kⱼ),
the number of lattice steps per physical unit. On this extraction
there is a fixed positive integer B such that, for every sufficiently
late j and **every** integer n with 800 ≤ n and Bn ≤ Sⱼ,
both the ordinary and the Pfaffian-weighted 23/22 tests fail at βⱼ.
In particular the ordinary ratio is strictly greater than 23/22
throughout that range. The statement is existential in B.
It uses the actual continuum construction.

Here is why. Put c = log(2^18/5041). For a positive integer D, suppose
either test passes with 131072 D n ≤ Sⱼ at arbitrarily late cutoffs.
Set b = max(n, 2^52) and N = 131072 b. The signed seed on side 2N
follows in both cases, using the wide box in the ordinary case.
The floor on b guarantees the 2^70 side requirement. Eventually
D N ≤ Sⱼ, so the lattice rate c/N is at least the mesh times D c.
[Rescale](Rescale.lean) applies the slab estimate in Stage3 at this
smaller or equal rate. The infinite-volume limit is taken separately
at each selected cutoff, before passing to the scalar continuum.
[Threshold](Threshold.lean) obtains the physical contraction rate D c.

If this succeeded for every D, use time 1/D. On the orthogonal
complement of the vacuum the contraction factor would be at most
exp(−c). Continuity at zero forces that whole complement to vanish,
contradicting [rank at least two](../Excitation/Rich.lean). Thus
[Ceiling](Ceiling.lean) supplies some D for which it fails. Take
B = 131072 D. The proof uses no lower bound on a nonzero mass.

[Onset](Onset.lean) shows that the ordered action responses above
now hold **unconditionally on this extraction**. The calibration
ratio is strictly below 3/8. For fixed B choose d with 1920 B ≤ L^d.
For K ≥ 76d we have (3/8)K ≤ 0.38(K−d). Thus even the last size
at index ⌈14 βⱼ⌉ fits below Sⱼ/B eventually. Rapid crossing of these
smaller sizes is compatible with a positive scalar gap.

At each sufficiently late cutoff take the index i with
B nᵢ ≤ Sⱼ < B nᵢ₊₁. Then τᵢ < βⱼ. Write dₖ for the derivative
of P at size nₖ₊₁ and coupling σₖ. For a fixed nonnegative
integer r define

    delay(i,r) = ∑_{i ≤ k < i+r} (H − l)/dₖ.

The [sum](Bracket.lean) is at most τᵢ₊ᵣ − τᵢ. If at arbitrarily
late cutoffs βⱼ − τᵢ ≤ delay(i,r), the ordinary test passes at
size nᵢ₊ᵣ ≤ 2ʳ Sⱼ and the scalar gap follows at rate
gapRate(262144 × 2ʳ). This is the open condition [Covers](Location.lean).
For example, an upper bound C > 0 on just those r selected dₖ
would give delay(i,r) ≥ 3r/(1235 C). We have no matching bound
on the remaining coupling distance βⱼ − τᵢ. The lower bound
on the required length supplies no upper bound on that length.

## Why the starting box needs more input

[Comparison](Comparison.lean) tests inference from these estimates
on a different local model. Take independent fair signs on the
oriented positive links of the same four-torus. At each vertex
let s be the product of incident signs and use local action 6(1−s).
A loop contributes twice. The [partition function](LinkModel.lean)
on V sites is exactly

    Z(V) = u^V + v^V,     u = (1 + exp(−12β))/2,   v = (1 − exp(−12β))/2.

On expansion, summing over an edge sign kills the term of any
vertex set that separates its endpoints. Connectivity leaves
only the empty and full vertex sets. The equivalent finite
[even-parity law](Parity.lean) gives weight
(1 + (−1)ᵏ) binom(V,k)/2^V to action 12k. See also the earlier
[parity example (21)](../../library/gap-solve10-astra62.md#what-the-complex-singularities-can-distinguish)
for twist ratios.

This model has the following properties.

* At β ≥ 0 and V ≥ 2 its log Z lies between −6βV and
  (−6β + 36β²)V. Its [log-ratio derivative](Smooth.lean)
  lies in [0,24] for all positive β and all volumes.
* [ParityTorus](ParityTorus.lean) supplies the same abstract
  TorusData interface. The positive gap bound for fixed β is
  uniform over all spatial cubes of side at least three.
  At time n on side 2n the excited sum is q^(8n⁴), q = v/u.
* [Freeze](Freeze.lean) treats any positive calibration with the
  displayed asymptotic ratio and strictly increasing integer cutoffs.
  At fixed β the excited sum tends to zero as n grows. For any
  fixed A and B it tends uniformly to one for 3 ≤ n ≤ A L^(Kⱼ)
  and nonnegative couplings a ≥ βⱼ − B. Indeed 1 − q(a)^V
  is at most 2V exp(−12a), and eventually a ≥ 0.35 Kⱼ log L.
  The ordinary 23/22 test then fails on the whole range.

The universal implication this example refutes is the following.
For every model with independent link variables, a fixed local
translation-invariant action, TorusData, the displayed two bounds
on log Z, a volume-independent fixed-β gap and a log-ratio derivative
in [0,24], the calibrated ordinary test succeeds for some fixed
A and B at arbitrarily large indices. The counterexample uses
a vertex interaction on signs. Its calibration is an imposed
sequence of real numbers. The SU(2) plaquette interaction, the
reference-response equation and the physical scalar witnesses
are outside this counterexample. It gives no evidence for or
against an actual Yang–Mills mass gap.

## Replay

Run from the directory containing this file with the lab's Lean
4.33.1 environment and the external Mathlib and YangMills modules
available as in the [GapChain receipt](../gapchain/RECEIPT-final.md).

```sh
python3 -B verify.py "$(mktemp -d)/run"
```

The verifier creates Check.lean and Check.log under the requested
new directory. The runner checks one assembled source file. The
source hash covers that file. [bundle.py](bundle.py) pins the
thirteen original local dependency files before taking the definitions and
witness API from Stage0. It removes unfinished roadmap proofs and
signature-check examples and spells out the clustering signature
in Stage3 and Stage3b. It also pins PurIo and the two Excitation files for
the selected sequence. As in [Excitation](../Excitation/bundle.py)
it keeps just the two required results from PurIo.
None of the missing proofs is declared as an axiom. The executable
checks every new theorem's axiom report against propext,
Classical.choice and Quot.sound. It checks the exact inherited
warnings and version as a single prefix and
rejects extra output. The installed external libraries were used
as compiled. This replay does not rebuild those libraries or
validate their provenance.
