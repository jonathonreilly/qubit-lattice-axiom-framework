import Thermal.RotatePoincare

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V p n d : ℕ} {β : ℝ} {b : ZMod V} {k : ℕ}
  {g H T : C(ChannelSpace V,ℝ)}

/-- A comparison using squared error ε at every configuration.
Only g needs a majorant. The comparison T can have a different mean. -/
theorem rotate_error_point [NeZero V] (hb : 0 ≤ β)
    (hh : ChannelMajorant (channelInside (channelRadius b) (k+1)) β g H)
    (hp : 24*β*d ≤ 2^p) (ht : RotateTest n d T)
    {ε : ℝ} (he : ∀ z, (g z - T z)^2 ≤ ε) (z u : ChannelSpace V) :
    (g u - g z)^2 ≤ 2 * rotateCost n d p * (H z + 16*ε) := by
  have he' : 0 ≤ ε := (sq_nonneg _).trans (he z)
  have hz : 0 ≤ H z := by
    have h := hh z 0 (fun _ => z) (fun _ => 0) (by intro a; simp [channelForm])
    simpa using h
  let E := Real.sqrt ε
  let M := Real.sqrt (Real.exp 1 * H z)
  let B := rotatePrice n p ^ d
  have he₀ : 0 ≤ E := Real.sqrt_nonneg _
  have hm₀ : 0 ≤ M := Real.sqrt_nonneg _
  have hB : 1 ≤ B := one_le_pow₀ (rotate_price ..)
  have herr (y) := Real.le_sqrt_of_sq_le (show |g y - T y|^2 ≤ ε by rw [sq_abs]; exact he y)
  have hdiff (y) : |(T y - T z) - (g y - g z)| ≤ 2*E := by
    rw [show T y - T z - (g y - g z) = (g z - T z) - (g y - T y) by ring]
    exact (abs_sub ..).trans (by unfold E; linarith only [herr y,herr z])
  obtain ⟨hd,hl,⟨s,hs,hf⟩,ha⟩ := ht z
  obtain ⟨x,hx⟩ := ha u
  have hm := rotate_spread hd hl hf (add_nonneg hm₀ (show 0 ≤ 2*E by positivity))
    (p := p) (fun v hv => by
      rw [rotate_one]
      have hh' : |g (rotateField z v) - g z| ≤ M :=
        Real.le_sqrt_of_sq_le (by rw [sq_abs]; exact rotate_local hb hh hp z v hv)
      linarith only [hh',abs_sub_abs_le_abs_sub (T (rotateField z v) - T z)
        (g (rotateField z v) - g z),hdiff (rotateField z v)]) x
  change T (rotateField z x) = T u at hx
  rw [hx,rotate_one] at hm
  have hprice : rotatePrice s.card p ^ d ≤ B := by
    apply pow_le_pow_left₀ (zero_le_one.trans (rotate_price ..))
    unfold rotatePrice
    gcongr
  have hu : |g u - g z| ≤ B*(M + 4*E) := by
    have h := abs_sub_abs_le_abs_sub (g u - g z) (T u - T z)
    rw [abs_sub_comm (g u - g z)] at h
    linarith only [h,hdiff u,hm,mul_le_mul_of_nonneg_right hB he₀,
      mul_le_mul_of_nonneg_right hprice (show 0 ≤ M + 2*E by positivity)]
  have hw : (M + 4*E)^2 ≤ 2*Real.exp 1*(H z+16*ε) := by
    have h₁ : M^2 = Real.exp 1 * H z := Real.sq_sqrt (by positivity)
    have h₂ : E^2 = ε := Real.sq_sqrt he'
    linarith only [sq_nonneg (M-4*E),h₁,h₂,
      mul_le_mul_of_nonneg_right (Real.one_le_exp_iff.mpr (by norm_num : (0:ℝ) ≤ 1)) he']
  have h := pow_le_pow_left₀ (abs_nonneg _) hu 2
  rw [sq_abs,mul_pow] at h
  exact h.trans ((mul_le_mul_of_nonneg_left hw (sq_nonneg _)).trans_eq
    (by unfold B rotateCost; ring))

#print axioms rotate_error_point
end
end GapChain.Thermal
