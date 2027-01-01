import Thermal.PatchWalk
import Thermal.Pointwise

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {X : Type} [DecidableEq X] [Fintype X]

def walkBudget (a : ℝ) (s : Finset X) := a^5 * (1/2:ℝ)^(19*s.card)

omit [DecidableEq X] in
theorem budget_by_count {a : ℝ} (ha : 0 ≤ a) {C : Finset (Finset X)} {B : ℕ}
    (hc : ∀ m : ℕ, (C.filter (fun s => s.card = m)).card ≤ B * 512^(2*m)) :
    (∑ s ∈ C, walkBudget a s) ≤ 2 * B * a^5 := by
  let t := Finset.range (Fintype.card X+1)
  have ht (s : Finset X) (_ : s ∈ C) : s.card ∈ t :=
    Finset.mem_range.mpr (Nat.lt_succ_of_le (Finset.card_le_univ s))
  rw [← Finset.sum_fiberwise_of_maps_to ht]
  calc
    _ ≤ ∑ m ∈ t, (B:ℝ) * a^5 * (1/2:ℝ)^m := by
      refine Finset.sum_le_sum fun m _ => ?_
      let u := (C).filter (fun s => s.card = m)
      have he : (∑ s ∈ u, walkBudget a s) = u.card * (a^5 * (1/2:ℝ)^(19*m)) := by
        rw [← nsmul_eq_mul,← Finset.sum_const]
        exact Finset.sum_congr rfl fun s hs => by rw [walkBudget,(Finset.mem_filter.mp hs).2]
      rw [he]
      have hb : (u.card:ℝ) ≤ B * (512:ℝ)^(2*m) := by exact_mod_cast hc m
      refine (mul_le_mul_of_nonneg_right hb (by positivity : 0 ≤ a^5*(1/2:ℝ)^(19*m))).trans_eq ?_
      have hmul : (512:ℝ)^(2*m) * (1/2:ℝ)^(19*m) = (1/2:ℝ)^m := by
        rw [pow_mul,pow_mul,← mul_pow]
        norm_num
      rw [← hmul]
      ring
    _ ≤ _ := by
      have hsum : (∑ m ∈ t, (1/2:ℝ)^m) ≤ 2 := by
        have h := geom_sum_mul (1/2:ℝ) (Fintype.card X+1)
        unfold t
        linarith only [h,show 0 ≤ (1/2:ℝ)^(Fintype.card X+1) by positivity]
      rw [← Finset.mul_sum]
      refine (mul_le_mul_of_nonneg_left hsum (by positivity :
        0 ≤ (B:ℝ)*a^5)).trans_eq ?_
      ring

theorem walk_budget_sum {a : ℝ} (ha : 0 ≤ a) (d : Moves X) :
    (∑ s ∈ linkedSets d, walkBudget a s) ≤ 2 * Fintype.card X * a^5 :=
  budget_by_count ha (walk_count d)

theorem root_budget {a : ℝ} (ha : 0 ≤ a) (d : Moves X) (p : X) :
    (∑ s ∈ rootedSets d p, walkBudget a s) ≤ 2 * a^5 := by
  simpa only [Nat.cast_one,mul_one] using budget_by_count ha (root_count d p)

abbrev shortFaces (n : ℕ) := Site (sides n (cube (2*n))) × Plane

theorem short_faces_card (n : ℕ) : Fintype.card (shortFaces n) = 48*n^4 := by
  have h : Fintype.card Plane = 6 := by decide
  unfold shortFaces
  rw [Fintype.card_prod,h,
    ← Fintype.card_congr (Periodic.site n (cube (2*n))),
    Fintype.card_prod,Fintype.card_fin,volume_even]
  ring

theorem walk_budget_box {a T : ℝ} (ha : 0 ≤ a) {n : ℕ} (ht : a*((n:ℝ)+4) ≤ T)
    (d : Moves (shortFaces n)) :
    (∑ s ∈ linkedSets d, walkBudget a s) ≤ 96*T^4*a := by
  refine (walk_budget_sum ha d).trans ?_
  rw [short_faces_card]
  push_cast
  have hn : a*n ≤ T := by linarith
  have h := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity) hn 4) ha
  linarith only [h]

#print axioms budget_by_count
#print axioms root_budget
#print axioms walk_budget_sum
#print axioms short_faces_card
#print axioms walk_budget_box
end
end GapChain.Thermal
