import Thermal.RoomCube

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides}

theorem room_minus (β : ℝ) {f : Config N → ℝ} (hf : Continuous f) :
    wilsonMean β (fun X => 1 - f X) = 1 - wilsonMean β f := by
  simpa only [neg_one_mul,sub_eq_add_neg] using ribbon_affine β 1 (-1) hf

theorem room_bias_minus (β : ℝ) {H : Config N × Config N → ℝ} (hc : Continuous H) :
    roomBias β (fun z => 1-H z) = -roomBias β H := by
  have hi : Continuous (fun Y => wilsonMean β (fun X => H (X,Y))) := by
    let F (Y X : Config N) := density β X * H (X,Y)
    have hf : Continuous (Function.uncurry F) :=
      ((ribbon_density_cont β).comp continuous_snd).mul (hc.comp continuous_swap)
    have he : Continuous (fun Y => ∫ X, F Y X ∂haar N) := by
      simpa only [Measure.restrict_univ] using
        continuous_parametric_integral_of_continuous (μ := haar N) (f := F)
          hf (isCompact_univ : IsCompact (Set.univ : Set (Config N)))
    exact he.div_const _
  have hx (Y) := room_minus β (show Continuous (fun X => H (X,Y)) from
    hc.comp (continuous_id.prodMk continuous_const))
  unfold roomBias
  simp_rw [hx]
  rw [room_minus β (show Continuous (fun X => H (X,X)) from
    hc.comp (continuous_id.prodMk continuous_id)),room_minus β hi]
  ring

theorem room_first_minus (β : ℝ) (E : Finset (Link N)) {H : Config N × Config N → ℝ}
    (hc : Continuous H) :
    roomFirst β E (fun z => 1-H z) = fun z => 1 - roomFirst β E H z := by
  funext z
  have cc := roomFill_fibre_cont E z.1
  have cd := (ribbon_density_cont β).comp cc
  have ht := hc.comp (cc.prodMk (continuous_const (y := z.2)))
  unfold roomFirst roomMean roomIntegral
  simp only [mul_sub,mul_one]
  rw [integral_sub (f := fun Y => density β (roomFill E z.1 Y))
    (g := fun Y => density β (roomFill E z.1 Y) * H (roomFill E z.1 Y,z.2))
    (ribbon_int cd) (ribbon_int (cd.mul ht)),sub_div]
  exact congrArg (· - _) (div_self (room_pos β E z.1).ne')

theorem room_double_minus {ι : Type} {k : ℕ} (C : Rooms N ι k) (β : ℝ)
    (o : Fin (N 0)) (r l d : ℕ) {H : Config N × Config N → ℝ} (h : roomTest H) :
    roomDouble C β o r l d (fun z => 1-H z) = fun z => 1-roomDouble C β o r l d H z := by
  have cc := (room_first_test β (roomFree C o r d) h).1.comp continuous_swap
  unfold roomDouble
  rw [room_first_minus β _ h.1]
  exact congrArg (· ∘ Prod.swap) (room_first_minus β _ cc)

theorem room_back {ι : Type} [Fintype ι] [DecidableEq ι] {k r l d : ℕ} {o : Fin (N 0)}
    {C : Rooms N ι k} {β w : ℝ} (hb : 0 < β) (hw : 0 ≤ w) (hN : ∀ i, 2 ≤ N i)
    (hs : roomFits C o r d w) (hs' : roomFits C o l d w) (hg : r+d < l)
    {H : Config N × Config N → ℝ} (ht : roomTest H)
    (hr : roomReads (fun e => ribbonHeight o e.1 ≤ r) (fun e => l+d ≤ ribbonHeight o e.1) H) :
    roomBias β (roomDouble C β o r l d H) ≤ roomBias β H + 2 * roomError ι k d w := by
  have hc : roomTest (fun z => 1-H z) :=
    ⟨continuous_const.sub ht.1,fun z => ⟨sub_nonneg.mpr (ht.2 z).2,sub_le_self _ (ht.2 z).1⟩⟩
  have hu := (room_two hb hw hN hs hs' hg hc
    (fun _ _ _ _ hx hy => congrArg (1 - ·) (hr _ _ _ _ hx hy))).2.2
  have cp := (room_two hb hw hN hs hs' hg ht hr).1
  rw [room_double_minus _ _ _ _ _ _ ht,room_bias_minus _ ht.1,room_bias_minus _ cp.1] at hu
  linarith only [hu]

#print axioms room_back
#print axioms room_minus
#print axioms room_bias_minus
#print axioms room_first_minus
#print axioms room_double_minus
end
end GapChain.Thermal
