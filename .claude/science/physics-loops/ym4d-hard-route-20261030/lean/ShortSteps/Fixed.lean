import Double
import Small
import GapChain.Assembly

namespace GapChain.ShortSteps
open Wilson.Assembly
noncomputable section

theorem fixed_seed {β : ℝ} (hβ : 0 < β) (h : β ≤ 1/2000) :
    (torusData β hβ).seed 3 ≤ 1/150 := by
  have hv : (cube 6).Valid := ⟨by decide,by decide,by decide⟩
  have hr : passes ((torusData β hβ).spectrum (cube 6)) 3 (1/80) := by
    unfold passes
    rw [torusData_weight _ _ _ hv (by decide), torusData_weight _ _ _ hv (by decide)]
    exact small_ratio hβ.le h
  exact invert (by decide) hr (by norm_num) (by norm_num) (by norm_num) (by norm_num)

/-- Fixed lattice coupling and a uniform bound for every spatial cube
of side at least six. The unit of time is one lattice spacing. -/
theorem fixed_gap {β : ℝ} (hβ : 0 < β) (h : β ≤ 1/2000) {L : ℕ} (hL : 6 ≤ L) :
    0 < Real.log (5/3) / 3 ∧
    ((Real.log (5/3) / 3 : ℝ) : EReal) ≤
      ((torusData β hβ).spectrum (cube L)).gap := by
  have hlog : 0 < Real.log (5/3) := Real.log_pos (by norm_num)
  refine ⟨by positivity, ?_⟩
  simpa only [Nat.cast_ofNat] using
    lattice (torusData β hβ) (n := 3) (L := L) (by decide) (fixed_seed hβ h) hL

theorem fixed_decay {β : ℝ} (hβ : 0 < β) (h : β ≤ 1/2000) (k : ℕ) :
    90*(torusData β hβ).seed (2^k*3) ≤ (3/5:ℝ)^(2^k) :=
  powers _ (n := 3) (by decide) (fixed_seed hβ h) k

#print axioms fixed_seed
#print axioms fixed_gap
#print axioms fixed_decay
end
end GapChain.ShortSteps
