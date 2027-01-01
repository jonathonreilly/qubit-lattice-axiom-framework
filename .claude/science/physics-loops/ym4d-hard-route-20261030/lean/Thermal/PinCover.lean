import Thermal.PinEnds

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {X : Type} [TopologicalSpace X] [CompactSpace X] [Nonempty X]

/-- A finite partition of unity obtained by comparing whole rows. -/
theorem pin_cover (A : C(X,C(X,ℝ))) {δ : ℝ} (hd : 0 < δ) :
    ∃ (s : Finset X) (_ : Nonempty s) (w : s → C(X,ℝ)),
    (∀ x, ∑ i, w i x = 1) ∧ (∀ i x, 0 ≤ w i x) ∧
      ∀ i x, w i x ≠ 0 → dist (A i) (A x) < δ := by
  let D (i x : X) := dist (A i) (A x)
  have cd (i) : Continuous (D i) := continuous_const.dist A.continuous
  let V (i : X) := {x | D i x < δ}
  have ho (i) : IsOpen (V i) := isOpen_lt (cd i) continuous_const
  have hs : (Set.univ : Set X) ⊆ ⋃ i, V i := fun x _ =>
    Set.mem_iUnion.mpr ⟨x,show D x x < δ by simpa [D] using hd⟩
  obtain ⟨s,hs⟩ := isCompact_univ.elim_finite_subcover V ho hs
  have hx (x : X) : ∃ i : s, D i x < δ := by
    obtain ⟨i,hi,hu⟩ := Set.mem_iUnion₂.mp (hs (Set.mem_univ x))
    exact ⟨⟨i,hi⟩,hu⟩
  let v (i : s) (x : X) := max (δ - D i x) 0
  let d (x : X) := ∑ i, v i x
  have cv (i : s) : Continuous (v i) := (continuous_const.sub (cd i)).max continuous_const
  have cc : Continuous d := continuous_finsetSum _ fun i _ => cv i
  have hp (x : X) : 0 < d x := by
    obtain ⟨i,hi⟩ := hx x
    exact lt_of_lt_of_le ((sub_pos.mpr hi).trans_le (le_max_left _ 0))
      (Finset.single_le_sum (f := fun j => v j x) (fun _ _ => le_max_right ..)
        (Finset.mem_univ i))
  obtain ⟨x₀⟩ := ‹Nonempty X›
  obtain ⟨i₀,_⟩ := hx x₀
  refine ⟨s,⟨i₀⟩,fun i => ⟨fun x => v i x / d x,(cv i).div cc fun x => (hp x).ne'⟩,?_,?_,?_⟩
  · intro x
    simp only [ContinuousMap.coe_mk,← Finset.sum_div]
    exact div_self (hp x).ne'
  · exact fun _ x => div_nonneg (le_max_right ..) (hp x).le
  intro i x h
  by_contra! hn
  exact h (by simp [v,max_eq_right (sub_nonpos.mpr (show δ ≤ D i x from hn))])

theorem pin_log_distance {a b c : ℝ} (pa : 0 < a) (pb : 0 < b)
    (h : dist (Real.log a) (Real.log b) ≤ c) :
    Real.exp (-c)*b ≤ a ∧ a ≤ Real.exp c*b := by
  rw [Real.dist_eq,abs_sub_le_iff] at h
  refine ⟨?_,(bulk_log_le pa pb).mp h.1⟩
  rw [Real.exp_neg,inv_mul_le_iff₀ (Real.exp_pos _)]
  exact (bulk_log_le pb pa).mp h.2

#print axioms pin_cover
#print axioms pin_log_distance
end
end GapChain.Thermal
