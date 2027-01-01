import Thermal.RoomSwap

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {ι : Type} [Fintype ι] [DecidableEq ι] {d : ℕ}

/-- Try the heights in order, keeping only the first accepted move. -/
def roomChoice (D : Fin d → ℝ) (i : Fin d) :=
  (1 - unpaired (D i)) * ∏ j ∈ Finset.univ.filter (· < i), unpaired (D j)

theorem room_choice_sum (D : Fin d → ℝ) :
    ∑ i, roomChoice D i = 1 - ∏ i, unpaired (D i) := by
  have h (s : Finset (Fin d)) :
      ∑ i ∈ s, (1 - unpaired (D i)) * ∏ j ∈ s.filter (· < i), unpaired (D j) =
        1 - ∏ i ∈ s, unpaired (D i) := by
    induction s using Finset.induction_on_max with
    | empty => simp
    | insert a s hlt ih =>
      have ha : a ∉ s := fun u => lt_irrefl a (hlt a u)
      rw [Finset.sum_insert ha,Finset.prod_insert ha]
      have he : (insert a s).filter (· < a) = s := by
        ext j
        simp only [Finset.mem_filter,Finset.mem_insert]
        exact ⟨fun h => h.1.resolve_left h.2.ne,fun hj => ⟨Or.inr hj,hlt j hj⟩⟩
      rw [he,Finset.sum_congr rfl (s₁ := s) (g := fun i =>
        (1 - unpaired (D i)) * ∏ j ∈ s.filter (· < i), unpaired (D j)) (by
          intro i hi
          rw [Finset.filter_insert,if_neg (not_lt.mpr (hlt i hi).le)])]
      rw [ih]
      ring
  exact h _

def roomPlan (D : ι → Fin d → ℝ) (p : ι → Fin d) := ∏ b, roomChoice (D b) (p b)

theorem room_plan_sum (D : ι → Fin d → ℝ) :
    ∑ p, roomPlan D p = ∏ b, (1 - ∏ j, unpaired (D b j)) := by
  simp only [← room_choice_sum, Fintype.prod_sum, roomPlan]

omit [DecidableEq ι] in
theorem room_plan_flip (p : ι → Fin d) {D R : ι → Fin d → ℝ}
    (hf : ∀ b j, R b j = if j = p b then -D b j else D b j) :
    Real.exp (-(∑ b, D b (p b))) * roomPlan R p = roomPlan D p := by
  rw [← Finset.sum_neg_distrib,Real.exp_sum,roomPlan,roomPlan,← Finset.prod_mul_distrib]
  apply Finset.prod_congr rfl
  intro b _
  have h : (∏ j ∈ Finset.univ.filter (· < p b), unpaired (R b j)) =
      ∏ j ∈ Finset.univ.filter (· < p b), unpaired (D b j) := by
    refine Finset.prod_congr rfl fun j hj => ?_
    rw [hf, if_neg (Finset.mem_filter.mp hj).2.ne]
  rw [roomChoice,roomChoice,h,hf,if_pos rfl,← mul_assoc,unpaired_match]

theorem room_plan_miss (D : ι → Fin d → ℝ) :
    0 ≤ 1 - ∑ p, roomPlan D p ∧
    1 - ∑ p, roomPlan D p ≤ ∑ b, ∏ j, unpaired (D b j) := by
  let q (b : ι) := ∏ j, unpaired (D b j)
  have h0 (b) : 0 ≤ q b := Finset.prod_nonneg fun _ _ => (unpaired_range _).1
  have h1 (b) : q b ≤ 1 := Finset.prod_le_one (fun _ _ => (unpaired_range _).1)
    (fun _ _ => (unpaired_range _).2)
  rw [room_plan_sum]
  have h (s : Finset ι) :
      0 ≤ 1 - ∏ b ∈ s, (1 - q b) ∧ 1 - ∏ b ∈ s, (1 - q b) ≤ ∑ b ∈ s, q b := by
    classical
    induction s using Finset.induction_on with
    | empty => simp
    | @insert b s hb ih =>
      rw [Finset.prod_insert hb,Finset.sum_insert hb]
      have hh := mul_nonneg (sub_nonneg.mpr (h1 b)) ih.1
      have ht := mul_nonneg (h0 b) ih.1
      constructor <;> linarith only [hh,ht,ih.2,h0 b]
  exact h _

#print axioms room_choice_sum
#print axioms room_plan_sum
#print axioms room_plan_flip
#print axioms room_plan_miss
end
end GapChain.Thermal
