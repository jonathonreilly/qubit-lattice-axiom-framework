# Time dependence on the fixed SU(2) energy limit

This directory works on the positive-time separated tensors of the
smeared plaquette energy. The target is a **common** physical decay
rate on the canonical components of a single calibrated limit. A
strictly positive lower bound on this rate is open. This sector does
not supply the full collection of Yang–Mills fields or the other
groups of [the contract](../../library/cmtev-contract-r8.md).

The underlying construction is by Ethan Sussman and Levent Alpoge,
with Claude and Codex credited on their release. The runner supplies
their Lean declarations. [Passage](Passage.lean) adapts the selection
in Formulation.FixedObservableContinuum and [PurIo](../gapchain/GapChain/PurIo.lean).
[Fixed](../TorusRedraw/Fixed.lean) supplies the torus functional and
its cutoff limit. All phase statements here concern the same S as
the finite torus and infinite-volume witnesses.

[Final](Final.lean) states the result for all canonical decompositions.
[Component](Component.lean) chooses one phase with a Schwinger sequence
satisfying the release's scalar OS predicate, a nonzero connected smooth
four-point test, a unique time-fixed vacuum and a nonzero orthogonal
vector. [First](First.lean) gives a positive limiting *first* difference
of the torus correlations at every fixed integer lag for the same test
that excites this phase. The implication in OnePhase to the semigroup
gap requires the four-time inequality. Full Wightman reconstruction
remains separate.

## Why consider second differences?

Write $T(t)$ for Euclidean time translation in an OS Hilbert space
and $C_Z(k)$ for the real connected autocorrelation at separation
$2k$. For $x$ the vector represented by $Z$,
$C_Z(k)=\|T(k)x\|^2-|\langle\Omega,x\rangle|^2$.
Define

$$
D_Z(k)=C_Z(k)-2C_Z(k+1)+C_Z(k+2)
      =\|T(k)(I-T(2))x\|^2.
$$

The last equality uses symmetry and the semigroup law. The three
terms involving the mean cancel exactly. This matters when the
limit mixes phases with different means. $D_Z(k)$ averages linearly
over phases. The centered $C_Z(k)$ need not do so. Even a continuum
of time-independent contributions cannot affect $D_Z(k)$.

## The two sides of the problem

* **Finite excitation.** The short-distance law gives upper and
  lower multipliers on a common main term. Their extreme ratio is
  $48$. At small scales the connected two-point function in every
  phase is at least $1/48$ of the strictly positive mixture value
  on the specified bump class. Choose two translates on opposite
  sides of the time plane. The nonzero connected function prevents
  the positive-time vector from lying on the vacuum line. In each
  phase, inverse-square clustering rules out additional fixed
  vectors. Injectivity at finite time and the equality case for a
  symmetric contraction then give strictly decreasing, positive
  $D_Z(k)$ for this common test. In particular
  $\frac12\log(D_Z(0)/D_Z(1))$ is a positive finite **upper** bound
  for a common rate.
* **Lower edge.** For $m>0$ put $r=\exp(-2m)$. It would suffice to
  establish $D_Z(1)\le rD_Z(0)$ with this same r for all positive-time
  tests Z. Equivalently one can seek $D_Z(k)\le B_Zr^k$ along
  an unbounded set of k depending on Z. Both tests can be asked of
  the finite torus by allowing arbitrary positive additive slack
  and arbitrarily late cutoffs for each fixed lag. No bound for a
  lag increasing with the cutoff follows from pointwise convergence.

For the passage from an average to all phases, put $a_k=D_Z(k)$
in a phase. The inequality
$2ra_{k+1}\le a_{k+2}+r^2a_k$ is a squared norm. Thus $a_k/r^k$
is convex in the discrete index. Its first slope gives

$$
k\max(a_1-ra_0,0)\le r a_k/r^k.
$$

On integrating, the right side stays bounded along the selected
lags. The positive part has zero integral. Continuity and full
support give the first-step inequality at every phase point.
In a phase the closure of the range of $I-T(2)$ is the orthogonal
complement of the vacuum. Density and the semigroup argument of
[Transfer](../TorusRedraw/Transfer.lean) then give the norm bound
for every real nonnegative time. Conversely, integrate the phase
bounds with the phase-specific $D_Z(0)$ as amplitude.

## What a finite set of tests can show

[Finite](Finite.lean) treats every fixed finite-dimensional complex
subspace V of positive-time tests, including all linear combinations.
First take the image in the reconstructed space under $I-T(2)$.
On its unit sphere $\|T(1)x\|<1$ holds strictly. Compactness yields
one rate $m_V>0$ for V, and the finite torus inequality with any fixed
positive slack holds eventually for each fixed test in V. There is no
uniform cutoff in the coefficients in this statement. The gap question
asks whether one can keep $m_V$ bounded below away from zero as V
varies. A check at a single finite V cannot settle this.

## What happens to translated excitations?

[Compact](Compact.lean) shows why relative compactness of the
unit-time image of the vacuum-complement ball would give a gap.
The image lies in a compact set in that ball. The maximum norm
after one further step is strictly less than one by vacuum
uniqueness. Symmetry turns this into a strict norm bound for the
first step.

[Spatial](Spatial.lean) rules out that hypothesis in every canonical
phase of the calibrated limit. Translate the centered excitation by
successive integers along one spatial direction. At any fixed finite
time its images have constant positive norm. Their pairings with
each fixed member of this sequence tend to zero by clustering. A
norm-convergent subsequence would give a limit orthogonal to itself.
This obstruction is compatible with a gap.

There is nevertheless a **uniform one-step inequality on an
infinite family**. [Line](Line.lean) gives the statement line_tests.
Fix a canonical decomposition. One upper tuple $X$, spacing $L>0$,
coefficient bound $\delta>0$ and rate $m>0$ work in all its phases
and in their mixture. For spatial locations $a_i$ indexed by
integers with $|(a_j-a_i)_0|\ge L|j-i|$, form any finite combination
$Z=\sum_i c_i U(a_i)X$ of the translated tests. The other two
spatial coordinates can be arbitrary. Then

$$
D_Z(0)\ge\delta\sum_i |c_i|^2,\qquad
D_Z(1)\le e^{-2m}D_Z(0).
$$

The first inequality also gives linear independence after applying
$I-T(2)$. On each fixed choice of locations and coefficients, the
finite torus values eventually satisfy both inequalities with
arbitrarily small positive additive slack. The constants are
existential. The cutoff may depend on the choice and slack.

* [Positions](Positions.lean) translates actual positive-time tests.
  [Translates](Translates.lean) expresses $D_Z(k)$ as a squared norm.
  Its Gram matrix has constant diagonal $D_X(k)$ and off-diagonal
  entries bounded in absolute value by $4C/(L^2|j-i|^2)$ once
  $L$ exceeds the common clustering radius.
* [Gram](Gram.lean) bounds the quadratic form error by the sum of
  this majorant over nonzero integer offsets times $\sum_i |c_i|^2$.
  The bound is independent of the number of terms. Compactness of
  the phase space and continuity give a positive minimum of
  $D_X(0)-D_X(1)$. Increase the spacing until the error coefficient
  is at most a quarter of this minimum.
* Time translation of such a sum need not belong to this family.
  Iterating the one-step inequality would require a further result.
  The bound leaves open the rate for general positive-time tests,
  including those in which the test shape or the time support varies.

## What clustering alone misses

Take the scalar moments
$C(k)=\int_0^1 q^k(1-q)\,dq=1/((k+1)(k+2))$.
Second differencing multiplies the density by $(1-q)^2$. The new
moments have successive ratios $(k+1)/(k+5)$ approaching one.
[Tail](Tail.lean) checks the rational sequence directly. This tests
the inference from power decay and positivity alone. It makes no
claim about the spectrum of the Wilson theory.

[Example](Example.lean) strengthens this check. Even after imposing
the inequalities for all sufficiently spaced sums, a scalar kernel
can fail the exponential test. Take

$$
K(k,x)=\frac1{(k+1)(k+2)+|x|^2/4}.
$$

At $x=0$ this is the preceding sequence. Off the diagonal bound
each term by $4/|x|^2$. The resulting estimate for second
differences is $16/|x|^2$. At large enough spacing the error
coefficient is at most $1/16$. The diagonal second differences at
zero and one are $1/4$ and $1/20$, so the ratio bound $3/5$ works
for all these sums. A singleton fails every positive exponential
rate. The Lean statements concern these real quadratic forms for
complex coefficients.

As a separate check by hand, this comparison has a positive
energy-momentum representation. Set $t=2k$ and
$F=((3/2+t/2)^2+|x|^2/4)^{-1}$. Take energy $\lambda/2$ and
momentum $(\lambda/2)u$, with $u$ uniform on the unit two-sphere
and measure $\lambda e^{-3\lambda/2}\,d\lambda$ on $\lambda>0$.
Averaging the Fourier factor gives
$\sin(\lambda |x|/2)/(\lambda |x|/2)$, with value one at zero.
Integrating it with the time factor $e^{-t\lambda/2}$ gives $F$.
The series $K=\sum_{n\ge0}4^{-n}F^{n+1}$ converges even at the
origin. Each term corresponds to convolution of positive measures
in the forward cone. This interpretation is outside the Lean check.
No identification with a Yang–Mills field is made.

## Checking

Use Python 3 and the supplied Lean 4.33.1 runner with Mathlib and
the November construction on its search path. From this directory run

```sh
python3 verify.py "$(mktemp -d)/proof"
```

The script writes the combined source and the full log to the fresh
directory. It pins the local source slices and runs Lean on the proof
bodies in order. It rejects warnings, missing reports, unexpected
output and axioms outside propext, Classical.choice and Quot.sound.
It uses the installed imports without rebuilding them. The
[work log](../../parts/gap--excitation.md) records the check status.
