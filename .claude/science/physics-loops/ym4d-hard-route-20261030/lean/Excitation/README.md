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
that excites this phase. The last implication in OnePhase to the semigroup gap requires the four-time
inequality. No full Wightman reconstruction is claimed here.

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

## What clustering alone misses

Take the scalar moments
$C(k)=\int_0^1 q^k(1-q)\,dq=1/((k+1)(k+2))$.
Second differencing multiplies the density by $(1-q)^2$. The new
moments have successive ratios $(k+1)/(k+5)$ approaching one.
[Tail](Tail.lean) checks the rational sequence directly. This tests
the inference from power decay and positivity alone. It makes no
claim about the spectrum of the Wilson theory.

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
