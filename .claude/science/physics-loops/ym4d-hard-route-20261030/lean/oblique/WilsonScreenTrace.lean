import WilsonScreenCurve

/-! First two moments of a one-visit trace under the local moves. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable (p : Face N)

theorem trace_pair (d : Step) (t : SU) :
    let v := fun i : Move => τ (spin d i.1 i.2 * t)
    (∑ i, v i) = 6*d.x*τ t ∧
    (∑ i, v i ^ 2) = (8*d.x^2-2) * (τ t)^2 + 2*(1-d.x^2) := by
  have e : coord t 0 = τ t := by
    unfold τ G
    rw [reTrace]
    rfl
  have n := Response.norm t
  rw [Fin.sum_univ_four,e] at n
  dsimp only
  simp only [Fintype.sum_prod_type,Fin.sum_univ_three,Fintype.sum_bool,linear,
    Bool.false_eq_true,↓reduceIte]
  constructor
  · ring
  change τ t ^ 2 + coord t (0:Fin 3).succ ^ 2 + coord t (1:Fin 3).succ ^ 2 +
    coord t (2:Fin 3).succ ^ 2 = 1 at n
  linear_combination 2*d.y^2 * n + 2*(1-τ t^2) * d.unit

variable {f : Obs G N}

omit [NeZero N] in
theorem rolls (h : singleVisit p f) (U : Field G N) :
    (∑ i, f (rot β p i U)) = 6*(choose β).x*f U ∧
    (∑ i, f (rot β p i U)^2) =
      (8*(choose β).x^2-2)*f U^2 + 2*(1-(choose β).x^2) := by
  obtain ⟨B,b,e⟩ := h
  let t := readLink U p.val.1 p.val.2.1 * B U
  have a (i : Move) : f (rot β p i U) = τ (spin (choose β) i.1 i.2 * t) := by
    have k : fst i.1.castSucc = i.1 := by obtain ⟨j,s⟩ := i; fin_cases j <;> rfl
    rw [e,← b U (rot β p i U) (unchanged _ _ _ _ _ U)]
    change τ (moves (choose β) p i.1.castSucc i.2 i.2 p.val.1 p.val.2.1 *
      readLink U p.val.1 p.val.2.1 * B U) = _
    simp only [moves,leg,↓reduceIte,k,mul_assoc,t]
  simp only [a,e U]
  exact trace_pair _ t

omit [NeZero N] in
theorem unit_bound (h : singleVisit p f) (U : Field G N) : |f U| ≤ 1 := by
  obtain ⟨B,_,e⟩ := h
  rw [e]
  exact su_bound 2 (by decide) _

#print axioms trace_pair
#print axioms rolls
#print axioms unit_bound
end ObliqueWilson.Response.Screen
