import Thermal.LiftLocal

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {p : Site N × Plane} {k : ℕ} {β : ℝ}

theorem local_mean_error (hb : 64 ≤ β) (hk : 0 < k)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j)
    (hn : ∀ i, k ≤ N i) (p : Site N × Plane) :
    wilsonMean β (fun U => |liftMean β (faceValue p) U - localTrace β k p U|) ≤
      4 * Real.exp (-(β*k/4)) := by
  have hd : Continuous (density β (n := N)) :=
    Continuous.rexp (continuous_const.mul (continuous_action _))
  have hi : Continuous (faceValue p) := value_cont p
  have he := penalty_mean hb k p hN
  rw [← mean_preserved β (penalty_cont β k p)] at he
  refine le_trans (b := 2 * wilsonMean β (liftMean β (defectPenalty β k p))) ?_
    (by linarith only [he])
  rw [wilsonMean,wilsonMean,← mul_div_assoc,← integral_const_mul]
  refine div_le_div_of_nonneg_right (integral_mono ?_ ?_ ?_) (partition_pos β N).le
  · exact (hd.mul ((lift_mean_cont β hi).sub (local_trace_cont β k p)).abs
      ).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  · exact (continuous_const.mul (hd.mul (lift_mean_cont β (penalty_cont β k p)))
      ).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  intro U
  dsimp only
  rw [mul_left_comm (2:ℝ)]
  exact mul_le_mul_of_nonneg_left (local_trace_error hb hk hn p U) (Real.exp_pos _).le

theorem local_replace (hb : 64 ≤ β) (hk : 0 < k)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j) (hn : ∀ i, k ≤ N i)
    (p : Site N × Plane) (g : Config N → ℝ) (hg : Continuous g) (hg' : ∀ U, |g U| ≤ 1)
    (h : remoteTest p k g) :
    |wilsonMean β (fun U => faceValue p U * g U) -
      wilsonMean β (fun U => localTrace β k p U * g U)| ≤ 12 * Real.exp (-(β*k/4)) := by
  have hd : Continuous (density β (n := N)) :=
    Continuous.rexp (continuous_const.mul (continuous_action _))
  have ht := lift_mean_cont β (show Continuous (faceValue p) from value_cont p)
  have hl := local_trace_cont β k p
  have he := local_mean_error hb hk hN hn p
  have hr := replace_one hb hN hn hg hg' h
  refine (abs_sub_le _ (wilsonMean β (fun U => liftMean β (faceValue p) U * g U)) _).trans ?_
  rw [show (12:ℝ) = 8+4 by norm_num,add_mul]
  refine add_le_add hr (le_trans ?_ he)
  rw [wilsonMean,wilsonMean,wilsonMean,← sub_div,abs_div,abs_of_pos (partition_pos β N),
    ← integral_sub (show Integrable (fun U => density β U * (liftMean β (faceValue p) U * g U))
      (haar N) from (hd.mul (ht.mul hg)).integrable_of_hasCompactSupport
        (HasCompactSupport.of_compactSpace _))
      (show Integrable (fun U => density β U * (localTrace β k p U * g U)) (haar N) from
        (hd.mul (hl.mul hg)).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))]
  refine div_le_div_of_nonneg_right ((abs_integral_le_integral_abs).trans ?_) (partition_pos β N).le
  refine integral_mono ?_ ?_ ?_
  · exact ((hd.mul (ht.mul hg)).sub (hd.mul (hl.mul hg))).abs.integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  · exact (hd.mul (ht.sub hl).abs).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  intro U
  dsimp only
  have hw : 0 < density β U := Real.exp_pos _
  rw [← mul_sub,← sub_mul,abs_mul,abs_of_pos hw,abs_mul]
  exact mul_le_mul_of_nonneg_left (mul_le_of_le_one_right (abs_nonneg _) (hg' U)) hw.le

theorem local_products (hb : 64 ≤ β) (hk : 0 < k)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j) (hn : ∀ i, k ≤ N i)
    (s : Plaquettes N) (hs : scattered k s) {f : Config N → ℝ} (hf : signFree f) :
    |wilsonMean β (fun U => f U * ∏ p ∈ s, faceValue p U) -
      wilsonMean β (fun U => f U * ∏ p ∈ s, localTrace β k p U)| ≤
        s.card * (12 * Real.exp (-(β*k/4))) :=
  replace_products (local_trace_free β k) (local_replace hb hk hN hn) s hs hf

#print axioms local_mean_error
#print axioms local_replace
#print axioms local_products
end
end GapChain.Thermal
