import GapChain.CampaignAbstract

/-!
# Row 2350, stage 1: the nodes over the project's definitions

`Phi2` is `GapChain.KernelSeed.Phi2` (row 2344, checked FAITHFUL by row 2348) and `betaAt` is
the calibrated inverse squared bare coupling of the Sussman-Alpoge release (`Stage0.lean`).
-/

set_option autoImplicit false
noncomputable section

open Filter
open scoped Topology

namespace GapChain.Campaign

open GapChain.KernelSeed

/-- Node A (anchor). At every late cutoff `K`, the torus of side `n L^K` at the coupling of
cutoff `K` has `Phi2 ≤ S`. Hand proof on file: rows 2299 and 2306. -/
def Anchor (L M : ℕ) (g₀ : ℝ) (n : ℕ) (S : ℝ) : Prop :=
  AnchorOn Phi2 (fun k => betaAt L M k g₀) L n S

/-- Node F (growth of the calibrated bare coupling; asymptotic freedom of the family). -/
def AFLimit (L M : ℕ) (g₀ : ℝ) : Prop :=
  AFOn (fun k => betaAt L M k g₀) (Real.log L) (11 / (3 * Real.pi ^ 2))

/-- Nodes W and B (crossover of bounded width in the coupling, from the level `S` to the
level `s`, for the SU(2) Wilson pressure defect on the tori of side `n L^K`). -/
def Cross (L n : ℕ) (S s : ℝ) : Prop := CrossOn Phi2 L n S s

theorem anchor_iff {L M : ℕ} {g₀ : ℝ} {n : ℕ} {S : ℝ} :
    Anchor L M g₀ n S ↔ ∀ᶠ K : ℕ in atTop, Phi2 (betaAt L M K g₀) (n * L ^ K) ≤ S := Iff.rfl

theorem afLimit_iff {L M : ℕ} {g₀ : ℝ} :
    AFLimit L M g₀ ↔ Tendsto (fun k : ℕ => betaAt L M k g₀ / ((k : ℝ) * Real.log L)) atTop
      (𝓝 (11 / (3 * Real.pi ^ 2))) := Iff.rfl

theorem cross_iff {L n : ℕ} {S s : ℝ} :
    Cross L n S s ↔ ∃ Δ b₀ : ℝ, 0 ≤ Δ ∧ ∀ᶠ K : ℕ in atTop, ∀ b b' : ℝ, b₀ ≤ b → b + Δ ≤ b' →
      Phi2 b' (n * L ^ K) ≤ S → Phi2 b (n * L ^ K) ≤ s := Iff.rfl

/-- **The nodes imply the target.** For `L > 1`: growth of the coupling (F), the anchor at
the level `S` (A), the weak-part crossover from `S` to `S₁` (W) and the band crossover from
`S₁` to `1/100` (B) give the seed `SeedSA` of row 2344 at the side `r = n L^J`. -/
theorem seed_of_nodes {L M n : ℕ} {g₀ S S₁ : ℝ} (hL : 1 < L) (hF : AFLimit L M g₀)
    (hA : Anchor L M g₀ n S) (hW : Cross L n S S₁) (hB : Cross L n S₁ (1 / 100)) :
    ∃ J : ℕ, SeedSA L M g₀ (n * L ^ J) := by
  have hℓ : 0 < Real.log (L : ℝ) := Real.log_pos (by exact_mod_cast hL)
  have hc : (0 : ℝ) < 11 / (3 * Real.pi ^ 2) := by positivity
  exact seedOn_of_nodes hℓ hc hF hA (CrossOn.trans hW hB)

/-- The growth node is false for any family whose calibrated couplings stay bounded. -/
theorem not_growth_of_bounded {β : ℕ → ℝ} {L : ℕ} {B : ℝ} (hL : 1 < L) (hB : ∀ k, β k ≤ B) :
    ¬ AFOn β (Real.log L) (11 / (3 * Real.pi ^ 2)) :=
  not_AFOn_of_bounded (Real.log_pos (by exact_mod_cast hL)) (by positivity) hB

end GapChain.Campaign

#print axioms GapChain.Campaign.seed_of_nodes
#print axioms GapChain.Campaign.not_growth_of_bounded
