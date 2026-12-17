# Round 57. Full thermal information and the slowest state

17 December 2026 UTC. [Pushed input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/a264be0d282e9cae41c28e85eb6b357be7b3cdda) · [prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round57.md) · [prior handoff](sources56.md). All arguments are exploratory. The continuum problem for the supplied SU(2) action and the general Yang–Mills problem remain open. No empirical premise, framework axiom, independent standing or formal verification.

## First estimate on resumption

For the isotropic pure Wilson SU(2) action, probability Haar and half trace, try [AN57 (1)](annulus57.md) with full spatial row $Y$, $M=2mj$, $n=2M$, $s=1$, $N=mj$ and $h=\alpha/j$. Bound the integrated projection $B_{1,N}$ by $\exp[-2\alpha m+o(m)]$ for fixed $\alpha>0$ at $aj$ bounded and $m/\log(2+\beta j)\to\infty$. The comparison already controls everything above diffusion rate of order $\beta/j^2$. Try the exact Poisson formulation in [CP57 §1](critic57.md) on the signed weighted source $U$ before requiring a gap for every function of the full path. Include the actual observation label law. A topological mode invisible to the source need not cost anything. A hidden arbitrarily slow **physical** direction, irrespective of its stationary probability, must be priced. Challenge with CP57 §4's Gaussian product including an arbitrarily weak extra signal. The scalar bound on a stationary segment alone can miss multiplicities.

On a bounded physical interval, the independent target in [PE57 (3)](period57.md) needs only the square $[0,\beta]^2$ and a strict upper below $\log(1+1/\sqrt{44})$ on spatial side $4M$. Try estimating the two transported conditional covariance blocks with the crossing coefficient $\beta-s$ retained. The sign version has a correction of either sign. [TT57 (5)](tensor57.md) allows finite output harmonics without expanding the unlikely pins. Its conditional sum is over true prefixes and the bounded alternative [SS57 (1)](sharp57.md) can tolerate fast rare channels which spoil the squared-density test. [EN57](enter57.md) and CP57 §5 use absolute log odds under either fixed assignment law, correcting the initial sampling statement. Neither single test on selected packets nor ordinary stationary probability can replace the thermal upper.

## What the fixed-coupling proof does

[OD57](outside57.md) and [CO57](critod57.md) at [6e6dd66](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/6e6dd664ad162468ef556686133a095fddcb885f) restore the torus holonomies after integrating a second field of straight lines. For $0\le\beta_W\le0.42$ the integrated assignment score is below $10^{-9}$ at period $1024$, spatial side $4096$ and two opposite segments of length $16$. The large-side lattice rate at least $\log(1.07)$ on the stated enlargement inputs would collapse nonconstant positive-time signals upon refinement at those couplings. Private pinnings obstruct a simple extension of that comparison to large inverse coupling. Seek a bound after averaging the troublesome pins, preserving the price of normalized rare readings. No identification with a continuum trajectory.

## Matching obligation in parallel

[MA57](match57.md) on its named symmetry, reflection, transfer and initial signal inputs defines a last local crossing $m$ if the maximal correlation eventually falls below $q$ at each coupling. The resulting normalized buffered Gram completion has a nonconstant vector and a simple vacuum. A gapless control survives this choice. Prove the eventual upper and bound the heat seed duration **above** by a fixed multiple of $m$, or try the [GA30](activation30.md) auxiliary logarithmic period in MA57 (3). [CM57](critma57.md) reduces the required growth for raw second-norm bounded readings by conditional interior estimates. The fixed-coupling hypothesis MA57 (8) is a distinct order of limits. The large-coupling estimates are open. Uniform integrability for a bounded witness and identification of the Yang–Mills fields are separate. Do not exchange fixed-cutoff enlargement, volume limits and matched refinement. Only a full operator estimate on the total system gives a positive fractional norm loss after every wait.

## Source and reproduction record

* Reused [OpenAI reading](reading-openai.md). [TT57 §6](tensor57.md) pins Euclidean coefficient extraction, arithmetic common words, minors and digits, adelic and simultaneous comparisons and the actual change of sector and digit tests in the Dedekind application. A common conditional record and a paid output error survive here. No divisibility or height estimate transfers.
* Separately [Alpöge reading](reading-alpoge.md) and [PE57 §5](period57.md) distinguish the original iterated theta lift, multiplicity and common Bessel period outline from the December Alpöge–Anonymous–Claude project-zeros modules. The latter reading uses an unofficial mirror without verifying archive equivalence or replaying Lean. The upstream disjoint-support and simultaneous-witness steps still have unaudited dependencies. Independent posterior copies cost actual extra integrations. No arithmetic claim enters a Wilson proof.
* The outside readings, exact hypotheses and failed transfers are in the prior search, OD57, CO57, CP57, TT57, PE57, MA57 and CM57, including any mirror dependence. Main rechecked at 8b11ae2bb95e641494fe75ed83d108ee712fa3a9. Research lead, proofs, fresh hostile readers, computation, writing, integration, GitHub verification and report use explicitly selected OpenAI GPT-6.3 Astra max with fresh contexts. Launcher model and effort unconfirmed, dispatch and relay only. Every review was same-family. No critical-path item has independent closure.

Run in this directory with Python 3.12, NumPy and SciPy. Finite diagnostics only. The signed integral has a quadrature error study. The direct strong-coupling coefficient was made uniform by enlarging the coupling to $0.42$ before estimating it. The diagnostic uses expm1 to avoid a spurious zero. In EN57 the near-static rare-bit case alone could not separate the wrong hyperbolic argument at the requested decimal precision. A moderate bit supplies the adverse check. CM57 uses the explicit corner load on a cube because the proposed strict comparison failed on a rectangular patch.

~~~bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for n in enter57 critic57 outside57 critod57 tensor57 period57 sharp57 match57 critma57 annulus57
do
  python3 -B "$n.py" | cmp - "${n^^}.txt"
done
~~~
