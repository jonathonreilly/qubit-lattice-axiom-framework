import RadiusFeaturePrice

/-! Finite sums at one fixed degree. Only a bound independent of the lattice size is needed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

variable {B : ℕ} {D F : Fn N} {ι : Type} [Fintype ι] (X : ι → Fn N)
  (u : ∀ i, Upper B (X i))

variable {n m : ℕ} {C E : ℝ} {P Q : Fn N} {X}

theorem add_control (z : RP B D) (p : Upper B P) (q : Upper B Q) :
    energy D (fun U => P U + Q U) ≤ 2 * (energy D P + energy D Q) := by
  let H := fun U => P U - Q U
  have h : Upper B H := ⟨p.c.sub q.c,fun U V e => by simp only [H,p.h U V e,q.h U V e]⟩
  have i {V : Fn N} (c : Continuous V) :
      Integrable (fun U => D U * (V U * V (J U))) (base G N) :=
    (z.c.mul (c.mul (c.comp J_cont))).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have w (U) : D U * ((P U + Q U) * (P (J U) + Q (J U))) =
      2 * (D U * (P U * P (J U)) + D U * (Q U * Q (J U))) - D U * (H U * H (J U)) := by
    unfold H
    ring
  have k : Integrable (fun U => D U * (P U * P (J U)) + D U * (Q U * Q (J U))) (base G N) :=
    (i p.c).add (i q.c)
  unfold energy
  simp_rw [w]
  rw [integral_sub (k.const_mul _) (i h.c),integral_const_mul,integral_add (i p.c) (i q.c)]
  exact sub_le_self _ (z.pos H h)

theorem Price.add (p : Price B X n C P) (q : Price B X n E Q) :
    Price B X n (2*(C+E)) (fun U => P U + Q U) := by
  refine ⟨mul_nonneg (by norm_num) (add_nonneg p.pos q.pos),
    ⟨p.upper.c.add q.upper.c,fun U V h => by simp only [p.upper.h U V h,q.upper.h U V h]⟩,?_⟩
  intro D z F a
  simp only [add_mul]
  exact (add_control z (p.upper.mul a) (q.upper.mul a)).trans
    ((mul_le_mul_of_nonneg_left (add_le_add (p.bound _ z _ a) (q.bound _ z _ a))
      (by norm_num : (0:ℝ) ≤ 2)).trans_eq (by ring))

theorem no_cost : Price B X n 0 (fun _ => 0) := by
  refine ⟨le_rfl,⟨continuous_const,fun _ _ _ => rfl⟩,?_⟩
  intro D z F a
  simp [energy]

include u in
theorem prices {α : Type} (s : Finset α) (Y : α → Fn N) (p : 0 ≤ C)
    (h : ∀ i ∈ s, Price B X n C (Y i)) :
    Price B X n (4^s.card*C) (fun U => ∑ i ∈ s, Y i U) := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    simp only [sum_empty,card_empty,pow_zero,one_mul]
    exact no_cost.relax u p
  | @insert i s hi ih =>
    have v := Price.add (h i (mem_insert_self _ _)) (ih (fun j a => h j (mem_insert_of_mem a)))
    simp_rw [sum_insert hi,card_insert_of_notMem hi,pow_succ]
    exact v.relax u (by linarith only [le_mul_of_one_le_left p (one_le_pow₀
      (by norm_num : (1:ℝ) ≤ 4) (n:=s.card))])

#print axioms add_control
#print axioms Price.add
#print axioms no_cost
#print axioms prices
end Seam
end ObliqueWilson.Time.Staple.Radius
