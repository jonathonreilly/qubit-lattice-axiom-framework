import Thermal.RoomPair

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {β : ℝ} {E : Finset (Link N)}
variable {H : Config N × Config N → ℝ}
variable {ι : Type} [Fintype ι] [DecidableEq ι] {d : ℕ}

theorem room_conditional (β : ℝ) (E : Finset (Link N)) (U : Config N) (h : roomTest H)
    (S : (ι → Fin d) → Finset (Link N))
    (D : Config N × Config N → ι → Fin d → ℝ) (hd : ∀ b i, Continuous (fun z => D z b i))
    (hw : ∀ p z, roomDiff β E H U (roomSwap (S p) z) =
      -(roomDiff β E H U z * Real.exp (-(∑ b, D z b (p b)))))
    (hx : ∀ p z b i, D (roomSwap (S p) z) b i = if i = p b then -D z b i else D z b i)
    {A : Config N → ℝ} (ca : Continuous A)
    (ha : ∀ z, (∑ b, ∏ j, unpaired (D z b j)) ≤ A (roomFill E U z.1) + A (roomFill E U z.2)) :
    roomMean β E (fun X => H (X,X)) U -
      roomMean β E (fun X => roomFirst β E H (X,X)) U ≤ 2 * roomMean β E A U := by
  have hc := room_diff_cont β E U h.1
  apply le_of_mul_le_mul_right _ (sq_pos_of_pos (room_pos β E U))
  rw [← room_diff_integral β E U h,room_cancel S D hc hd hw hx,← room_charge_integral β E U ca]
  have cc : Continuous (fun z => 1 - ∑ p, roomPlan (D z) p) :=
    continuous_const.sub (continuous_finsetSum _ fun p _ => room_plan_cont p hd)
  have cx := (roomFill_fibre_cont E U).comp (continuous_fst (Y := Config N))
  have cy := (roomFill_fibre_cont E U).comp (continuous_snd (X := Config N))
  have cm := (((ribbon_density_cont β).comp cx).mul ((ribbon_density_cont β).comp cy)).mul
    ((ca.comp cx).add (ca.comp cy))
  refine integral_mono (ribbon_int (hc.mul cc)) (ribbon_int cm) fun z => ?_
  dsimp only [roomDiff]
  rw [mul_assoc]
  refine mul_le_mul_of_nonneg_left ?_ (mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le)
  obtain ⟨hn,hu⟩ := room_plan_miss (D z)
  exact (mul_le_of_le_one_left hn ((sub_le_self _ (h.2 _).1).trans (h.2 _).2)).trans
    (hu.trans (ha z))

theorem room_bias_bound (β : ℝ) (E : Finset (Link N)) (h : roomTest H)
    {A : Config N → ℝ} (ca : Continuous A)
    (hh : ∀ U, roomMean β E (fun X => H (X,X)) U -
      roomMean β E (fun X => roomFirst β E H (X,X)) U ≤ 2 * roomMean β E A U) :
    roomBias β H ≤ roomBias β (roomFirst β E H) + 2 * wilsonMean β A := by
  have hc : Continuous (fun X => H (X,X)) := h.1.comp (continuous_id.prodMk continuous_id)
  have he : Continuous (fun X => roomFirst β E H (X,X)) := (room_first_test β E h).1.comp (continuous_id.prodMk continuous_id)
  have hm := room_mean_cont β E ca
  have hu : wilsonMean β (fun U => 2 * roomMean β E A U) = 2 * wilsonMean β A := by
    simpa only [zero_add,room_project β E ca] using ribbon_affine β 0 2 hm
  have ht := pin_wilson_order β ((room_mean_cont β E hc).sub (room_mean_cont β E he))
    (hm.const_mul 2) hh
  have hv (Y) :
      wilsonMean β (fun X => roomFirst β E H (X,Y)) = wilsonMean β (fun X => H (X,Y)) :=
    room_project β E (h.1.comp (continuous_id.prodMk continuous_const))
  change wilsonMean β (fun U => roomMean β E (fun X => H (X,X)) U -
      roomMean β E (fun X => roomFirst β E H (X,X)) U) ≤
    wilsonMean β (fun U => 2 * roomMean β E A U) at ht
  rw [hu,pin_wilson_sub β (room_mean_cont β E hc) (room_mean_cont β E he),
    room_project β E hc,room_project β E he] at ht
  simp only [roomBias,hv]
  linarith only [ht]

#print axioms room_conditional
#print axioms room_bias_bound
end
end GapChain.Thermal
