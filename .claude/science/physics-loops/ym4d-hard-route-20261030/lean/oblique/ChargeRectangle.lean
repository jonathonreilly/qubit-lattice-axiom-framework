import ChargeGlue

/-! Morera across a horizontal line. A crossing rectangle is split
at the line. Its common side cancels and continuity is enough there. -/
noncomputable section
open Filter Topology Complex
namespace StressCharge.Annulus

open Set
variable {z w : ℂ} {f : ℂ → ℂ}

def Border (f : ℂ → ℂ) (z w : ℂ) := wedgeIntegral z w f + wedgeIntegral w z f

theorem same_side (c : ContinuousOn f wide)
    (d : ∀ a ∈ wide, a.im ≠ 0 → DifferentiableAt ℂ f a)
    (h : Rectangle z w ⊆ wide) (e : max z.im w.im ≤ 0 ∨ 0 ≤ min z.im w.im) :
    Border f z w = 0 := by
  rw [Border,wedgeIntegral_add_wedgeIntegral_eq]
  apply integral_boundary_rect_eq_zero_of_continuousOn_of_differentiableOn
    _ _ _ (c.mono h)
  intro a ha
  have m := mem_reProdIm.mp ha
  have hw : a ∈ wide := h (mem_reProdIm.mpr ⟨Ioo_subset_Icc_self m.1,
    Ioo_subset_Icc_self m.2⟩)
  apply (d a hw _).differentiableWithinAt
  exact e.elim (fun p => (m.2.2.trans_le p).ne) fun p => (p.trans_lt m.2.1).ne'

theorem vertical (c : ContinuousOn f wide) (h : Rectangle z w ⊆ wide)
    {r : ℝ} (hr : r ∈ uIcc z.re w.re) {a b : ℝ} (ha : a ∈ uIcc z.im w.im)
    (hb : b ∈ uIcc z.im w.im) :
    IntervalIntegrable (fun t : ℝ => f (↑r + t * I)) MeasureTheory.volume a b := by
  apply ContinuousOn.intervalIntegrable
  apply ContinuousOn.comp (f := fun t : ℝ => (↑r + t * I)) c (by fun_prop)
  intro t ht
  apply h
  rw [Rectangle,mem_reProdIm]
  simpa using And.intro hr (uIcc_subset_uIcc ha hb ht)

theorem split_border (c : ContinuousOn f wide) (h : Rectangle z w ⊆ wide)
    (hz : z.im ≤ 0) (hw : 0 ≤ w.im) :
    Border f z w = Border f z (↑w.re) + Border f (↑z.re) w := by
  have m : (0:ℝ) ∈ uIcc z.im w.im := uIcc_of_le (hz.trans hw) ▸ ⟨hz,hw⟩
  have k : ∀ r ∈ uIcc z.re w.re,
      (∫ t : ℝ in z.im..w.im, f (↑r + t * I)) =
        (∫ t : ℝ in z.im..0, f (↑r + t * I)) +
        (∫ t : ℝ in (0:ℝ)..w.im, f (↑r + t * I)) :=
    fun _ hr => (intervalIntegral.integral_add_adjacent_intervals
      (vertical c h hr left_mem_uIcc m) (vertical c h hr m right_mem_uIcc)).symm
  simp only [Border,wedgeIntegral_add_wedgeIntegral_eq,ofReal_re,ofReal_im]
  rw [k w.re right_mem_uIcc,k z.re left_mem_uIcc,smul_add,smul_add]
  abel

theorem vanish_border (c : ContinuousOn f wide)
    (d : ∀ a ∈ wide, a.im ≠ 0 → DifferentiableAt ℂ f a)
    (h : Rectangle z w ⊆ wide) (o : z.im ≤ w.im) : Border f z w = 0 := by
  rcases le_total w.im 0 with q|q
  · exact same_side c d h (Or.inl (max_le (o.trans q) q))
  rcases le_total 0 z.im with p|p
  · exact same_side c d h (Or.inr (le_min p (p.trans o)))
  have m : (0:ℝ) ∈ uIcc z.im w.im := by rw [uIcc_of_le o]; exact ⟨p,q⟩
  rw [split_border c h p q]
  have l : Rectangle z (↑w.re) ⊆ wide := by
    intro a ha
    simp only [Rectangle,mem_reProdIm,ofReal_re,ofReal_im] at ha
    exact h (mem_reProdIm.mpr ⟨ha.1,uIcc_subset_uIcc left_mem_uIcc m ha.2⟩)
  have r : Rectangle (↑z.re) w ⊆ wide := by
    intro a ha
    simp only [Rectangle,mem_reProdIm,ofReal_re,ofReal_im] at ha
    exact h (mem_reProdIm.mpr ⟨ha.1,uIcc_subset_uIcc m right_mem_uIcc ha.2⟩)
  rw [same_side c d l (Or.inl (by simp [p])),same_side c d r (Or.inr (by simp [q])),add_zero]

#print axioms same_side
#print axioms split_border
#print axioms vanish_border
end StressCharge.Annulus
