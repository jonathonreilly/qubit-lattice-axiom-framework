import WilsonClosedLimit

/-!
Transport the conditional integral and coordinate oscillations to
an arbitrary link origin. The interaction neighborhood has the
same cardinality bound anywhere on the torus.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Local.Star.Closed
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] (y : Site N)
  {f : Field G N → ℝ} {c : Site N → ℝ}

omit [NeZero N] in
theorem osc_move (o : Osc f c) :
    Osc (fun U => f (move y U)) (fun i => c (-y+i)) := by
  refine ⟨fun i => o.pos _,?_⟩
  intro i U V e
  apply o.change
  intro j hj
  exact e (y+j) (fun h => hj (by rw [← h,neg_add_cancel_left]))

theorem avg_move (β : ℝ) (U : Field G N) :
    avg y β (fun V => f (move y V)) U = avg 0 β f (move y U) := by
  let e : Field G N ≃ᵐ Field G N :=
    ⟨⟨move y,move (-y),fun X => by simpa using undo (-y) X,undo y⟩,
      (move_pres _).measurable,(move_pres _).measurable⟩
  have hp : MeasurePreserving e (base G N) (base G N) := move_pres _
  have a (V : Field G N) : put 0 (move y U) (e V) = move y (put y U V) := by
    funext x
    change (if x = 0 then V (y+x) else U (y+x)) =
      (if y+x = y then V (y+x) else U (y+x))
    simp
  unfold avg
  rw [← hp.integral_comp' (fun V => weight β (put 0 (move y U) V) * f (put 0 (move y U) V)),
    ← hp.integral_comp' (fun V => weight β (put 0 (move y U) V))]
  simp only [a,weight,translate_action]

theorem patch_cost (b : Site N → ℝ)
    (at_zero : b y = 2) (off : ∀ i ∈ patch N, i ≠ 0 → b (y+i) = 0) :
    (∑ i ∈ patch N, raised (nbr y) y b (y+i)) ≤ 1/4 := by
  have a : (∑ i ∈ patch N, raised (nbr y) y b (y+i)) =
      ∑ i ∈ patch N, if y+i ∈ nbr y then (2:ℝ)/200 else 0 := by
    apply sum_congr rfl
    intro i hi
    by_cases h : i = 0
    · simp [h,raised,at_zero]
    have ne : y ≠ y+i := by simpa using h
    simp [raised,at_zero,off i hi h,ne]
  rw [a,← sum_filter,sum_const,nsmul_eq_mul]
  have k : ((patch N).filter (fun i => y+i ∈ nbr y)).card ≤ (nbr y).card :=
    card_le_card_of_injOn (fun x => y+x) (fun i hi => (mem_filter.mp hi).2)
      (fun _ _ _ _ e => add_left_cancel e)
  have z : (((patch N).filter (fun i => y+i ∈ nbr y)).card : ℝ) ≤ 25 :=
    by exact_mod_cast k.trans (count_nbr y)
  linarith only [z]

#print axioms osc_move
#print axioms avg_move
#print axioms patch_cost
end ObliqueWilson.Local.Star.Closed
