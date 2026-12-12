import GapChain.Stage0

/-!
# The SU(2) seed on the Sussman–Alpoge family (row 2344): statement only

This file states the open input. It proves nothing.

* `GapChain.Wilson.partition β n` is the Wilson partition function of the periodic 4-torus
  with sides `n : Fin 4 → ℕ`: Haar probability on each SU(2) link, weight `exp (-β * action)`,
  `action` = sum over geometric plaquettes of `1 - Re tr U_p / 2` (`Wilson.lean`, lines 125-161).
  No twist is inserted. `fun _ => D` is the torus with all four sides equal to `D`.
* `GapChain.betaAt L M k g₀` is the inverse squared bare coupling that the release of Ethan
  Sussman and Levent Alpoge (with Claude and Codex as authors of their text) selects at
  cutoff `k` (`Stage0.lean`, line 151).

The prose source is FINISH row 2214, Reduction R-E (`library/cmte-pressure-opus.md`).
-/

set_option autoImplicit false
noncomputable section

namespace GapChain.KernelSeed

/-- `Phi2 β D = 16 log Z(D⁴) − log Z((2D)⁴)`, with `Z` the untwisted Wilson partition
function of the periodic 4-torus with all four sides equal. -/
def Phi2 (β : ℝ) (D : ℕ) : ℝ :=
  16 * Real.log (Wilson.partition β (fun _ => D)) -
    Real.log (Wilson.partition β (fun _ => 2 * D))

/-- The entrance set `A r`: the cutoffs `k` at which the torus of side `r L^k`, at the
coupling of cutoff `k`, has `Phi2 ≤ 1/100`. -/
def entranceSet (L M : ℕ) (g₀ : ℝ) (r : ℕ) : Set ℕ :=
  {k | Phi2 (betaAt L M k g₀) (r * L ^ k) ≤ 1 / 100}

/-- The seed at physical side `r`: the entrance holds at infinitely many cutoffs. -/
def SeedSA (L M : ℕ) (g₀ : ℝ) (r : ℕ) : Prop :=
  (entranceSet L M g₀ r).Infinite

end GapChain.KernelSeed
