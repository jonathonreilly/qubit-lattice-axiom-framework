import Thermal.LogRank
import ShortSteps.Fixed

/-! A count uniform in the side for the fixed strong coupling regime.
The smallness assumption here is on the Wilson coefficient β. -/

namespace GapChain.Thermal
open Filter ShortSteps Wilson.Assembly
noncomputable section

theorem fixed_rate {β : ℝ} (hβ : 0 < β) (h : β ≤ 1/2000) :
    HasSeedRate (torusData β hβ) (Real.log (5/3) / 6) := by
  have hh := fixed_decay hβ h 9
  have h₀ : (3/5:ℝ)^256 ≤ (3/5:ℝ)^16 :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) (by decide)
  have h₁ : 20164*((3/5:ℝ)^256) ≤ 90 := by linarith only [h₀]
  refine ⟨2^9*3,by decide,?_⟩
  have he : Real.exp (-(Real.log (5/3)/6)*(↑(2^9*3:ℕ):ℝ)) = (3/5:ℝ)^256 := by
    rw [show -(Real.log (5/3)/6)*(↑(2^9*3:ℕ):ℝ) =
      (↑(256:ℕ):ℝ)*(-Real.log (5/3)) by push_cast; ring,Real.exp_nat_mul,
      Real.exp_neg,Real.exp_log (by norm_num : (0:ℝ) < 5/3)]
    rw [show (5/3:ℝ)⁻¹ = 3/5 by norm_num]
  rw [he]
  rw [show 2^9 = 256 + 256 by decide,pow_add] at hh
  have hp := mul_le_mul_of_nonneg_right h₁ (by positivity : 0 ≤ (3/5:ℝ)^256)
  exact le_of_mul_le_mul_left (by
    rw [show 2^9 = 256 + 256 by decide]
    linarith only [hh,hp]) (by norm_num : (0:ℝ) < 90)

theorem fixed_rank {β : ℝ} (hβ : 0 < β) (h : β ≤ 1/2000) :
    ∀ᶠ n : ℕ in atTop,
      RankBound ((torusData β hβ).spectrum (cube (2*n))) (logTime (Real.log (5/3)/6) (2*n)) :=
  log_rank (div_pos (Real.log_pos (by norm_num)) (by norm_num)) (fixed_rate hβ h)

#print axioms fixed_rate
#print axioms fixed_rank
end
end GapChain.Thermal
