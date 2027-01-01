import Thermal.TurnMove

namespace GapChain.Thermal
open Wilson Set
noncomputable section

variable {R : Box}

theorem peak_mid {f : SU2 → ℝ} (hc : Continuous f) (hp : ∀ z, 0 < f z)
    {C : ℝ} (h : ∀ z u, 0 ≤ halfTrace u → ∃ v, f z ^ 2 ≤ Real.exp C * f (z*u) * f v)
    (a b : SU2) : Real.log (f a) ≤ 3*C + Real.log (f b) := by
  obtain ⟨z,_,hz⟩ := isCompact_univ.exists_isMaxOn univ_nonempty hc.continuousOn
  have he (x u : SU2) (hu : 0 ≤ halfTrace u) :
      2 * Real.log (f x) ≤ C + Real.log (f (x*u)) + Real.log (f z) := by
    obtain ⟨v,hv⟩ := h x u hu
    have ht := Real.log_le_log (sq_pos_of_pos (hp x))
      (hv.trans (mul_le_mul_of_nonneg_left (hz (mem_univ v))
        (mul_pos (Real.exp_pos _) (hp _)).le))
    rwa [Real.log_pow,Nat.cast_ofNat,Real.log_mul (mul_pos (Real.exp_pos _) (hp _)).ne'
      (hp _).ne',Real.log_mul (Real.exp_pos _).ne' (hp _).ne',Real.log_exp] at ht
  obtain ⟨u,v,hu,hv,huv⟩ := turn_pair_positive (z⁻¹*b)
  have hh := he (z*u) v hv
  rw [mul_assoc,huv,mul_inv_cancel_left] at hh
  linarith only [Real.log_le_log (hp a) (hz (mem_univ a)),he z u hu,hh]

theorem axis_price {β : ℝ} (hb : 0 ≤ β) {g : SU2} {p : ℕ}
    (hg : ((2:ℝ)^p)^2 * (1-halfTrace g) ≤ 2) (R : Box) (d : Fin 3) :
    linePrice β (axisSet R d (2^p)) g ≤ Real.exp (12 * β / 2^p) := by
  have hm : ((axisSet R d (2^p)).card:ℝ) ≤ 2^p := by exact_mod_cast axis_card R d (2^p)
  rw [linePrice,Real.exp_le_exp,le_div_iff₀ (by positivity)]
  have he := mul_le_mul_of_nonneg_right hm
    (mul_nonneg (sub_nonneg.mpr (halfTrace_le_one g)) (show (0:ℝ) ≤ 2^p by positivity))
  linarith only [mul_le_mul_of_nonneg_left he hb,mul_le_mul_of_nonneg_left hg hb]

theorem top_peak {β : ℝ} (hb : 0 ≤ β) (t : ℕ) {p : ℕ} {hv : R.Valid} {d : Fin 3}
    (hm : 2^p < spatialSides R d) {y : Slice R} (hy : treeUnit hv y)
    (x : Slice R) (a b : SU2) :
    let f := topAmp hv (cylinder β R t) x y d
    Real.log (f a) ≤ 3*(12*β/2^p) + Real.log (f b) := by
  intro f
  have hc : Continuous f := by
    have := rotate_continuous (R := R) (highSite hv,d)
    unfold f topAmp
    fun_prop
  have hp (z) : 0 < f z := hide_positive _ (cylinder_strict _ _ _) _
  refine peak_mid hc hp ?_ _ _
  intro z u hu
  obtain ⟨g,hg,hs⟩ := small_root u hu p
  subst u
  exact ⟨_,(axis_mid hb t hm hy x z g).trans
    (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
      (axis_price hb hs _ _) (hp _).le) (hp _).le)⟩

#print axioms peak_mid
#print axioms axis_price
#print axioms top_peak
end
end GapChain.Thermal
