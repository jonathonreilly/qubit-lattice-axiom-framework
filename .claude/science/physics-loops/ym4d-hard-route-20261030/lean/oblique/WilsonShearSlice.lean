import WilsonShearReverse

/-! Reassemble the gauge invariant observable from the two
spatial orientations in each channel. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Ward
open Information Information.Junction Overlap.Two
local notation "R" => Time.reflect (G:=G) (N:=N) 0
variable {B : ℕ} (per : N = 2*B) (d : Step) (j : Fin 3) (i : Fin 4)

omit [NeZero N] in
theorem four_terms (U : Field G N) : ∑ j : Fin 3,
    (signal β j 1 N U + backward β j 1 N U +
      (signal β j 3 N U + backward β j 3 N U)) = (4*β) * clover N U := by
  change _ = (4*β) * (term U 1 + term U 3)
  rw [expand_term,expand_term,← sum_add_distrib,mul_sum]
  apply sum_congr rfl
  intro k _
  rw [Ward.combine β k 1 (Or.inl rfl),Ward.combine β k 3 (Or.inr rfl)]
  ring

def pair (N : ℕ) [NeZero N] (c : Site N → ℝ) :=
  expand c (signal β j i N) + expand c (backward β j i N)

theorem build (c : Site N → ℝ) :
    (∑ j : Fin 3, (pair β j 1 N c + pair β j 3 N c)) =
      (4*β) • expand c (clover N) := by
  ext U
  simp only [pair,ContinuousMap.sum_apply,ContinuousMap.add_apply,apply_sum,
    ContinuousMap.smul_apply,smul_eq_mul,← sum_add_distrib,← mul_add]
  rw [sum_comm,mul_sum]
  apply sum_congr rfl
  intro x _
  rw [← mul_sum,four_terms,mul_left_comm]

theorem add_cost (X Y : Obs G N) : Q β (X+Y) ≤ 2 * (Q β X + Q β Y) := by
  have e : Q β (X+Y) = Q β X + Q β Y + 2 * bil β X Y := by
    rw [Q,map_add,sym β (X+Y) X,sym β (X+Y) Y,map_add,map_add,sym β Y X,Q,Q]
    ring
  linarith only [e,Columns.two β X Y]

theorem sum_cost {ι : Type*} [Fintype ι] (f : ι → Obs G N) :
    Q β (∑ j, f j) ≤ Fintype.card ι * ∑ j, Q β (f j) := by
  have v := sum_le_sum (s:=univ) (fun x _ =>
    sum_le_sum (s:=univ) (fun y _ => Columns.two β (f x) (f y)))
  simp only [← mul_sum,sum_add_distrib,sum_const,card_univ,nsmul_eq_mul] at v
  rw [Q,bil_sum]
  simp_rw [map_sum]
  linarith only [v]

variable (bp : 0 ≤ β) {c : Site N → ℝ} (hc : spatial c)
include per bp hc
theorem pair_cost (b : i = 1 ∨ i = 3) :
    Q β (pair β j i N c) ≤ 149299488 * norm2 c := by
  apply (add_cost β _ _).trans
  linarith only [forward β j i per b bp hc,backward_cost β j i per b bp hc]

theorem slice :
    β^2 * Q β (expand c (clover N)) ≤ 335923848 * norm2 c := by
  let f (k : Fin 3) := pair β k 1 N c + pair β k 3 N c
  have p (k) (_ : k ∈ univ) : Q β (f k) ≤ 597197952 * norm2 c := by
    apply (add_cost β _ _).trans
    linarith only [pair_cost β per k 1 bp hc (Or.inl rfl),pair_cost β per k 3 bp hc (Or.inr rfl)]
  have r := (sum_cost β f).trans (mul_le_mul_of_nonneg_left (sum_le_sum p) (by positivity))
  unfold f at r
  rw [build,scaleQ,sum_const,card_univ,nsmul_eq_mul,Fintype.card_fin,Nat.cast_ofNat] at r
  linarith only [r]

#print axioms build
#print axioms sum_cost
#print axioms slice
end Ward
end ObliqueWilson.Time.Shear
