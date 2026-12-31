import WilsonShearCost

/-! Orthogonality outside a bounded set of offsets gives a
quadratic estimate for arbitrary translates on the whole torus. -/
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

theorem finite_range (f : Site N → Obs G N) (D : Finset (Site N))
    (h : ∀ x y, x-y ∉ D → bil β (f x) (f y) = 0) :
    Q β (∑ x, f x) ≤ D.card * ∑ x, Q β (f x) := by
  let a (x z : Site N) := bil β (f x) (f (x-z))
  have e (x) : (∑ y, bil β (f x) (f y)) = ∑ z ∈ D, a x z := by
    let E : Equiv.Perm (Site N) := ⟨fun z => x-z,fun z => x-z,sub_sub_cancel x,sub_sub_cancel x⟩
    rw [← Equiv.sum_comp E (fun y => bil β (f x) (f y))]
    symm
    apply sum_subset (subset_univ D)
    intro z _ k
    exact h x (x-z) (by simpa)
  have r (z : Site N) (_ : z ∈ D) : (∑ x, a x z) ≤ ∑ x, Q β (f x) := by
    have w := sum_le_sum (s:=univ) (fun x _ => Columns.two β (f x) (f (x-z)))
    rw [← mul_sum,sum_add_distrib] at w
    have k : (∑ x, Q β (f (x-z))) = ∑ x, Q β (f x) := by
      simp_rw [sub_eq_add_neg]
      exact Equiv.sum_comp (Equiv.addRight (-z)) (fun x => Q β (f x))
    rw [k] at w
    unfold a
    linarith only [w]
  rw [Q,bil_sum]
  simp_rw [map_sum,e]
  rw [sum_comm]
  apply (sum_le_sum r).trans_eq
  rw [sum_const,nsmul_eq_mul]

theorem remote (hn : 2 ≤ N) (bp : 0 ≤ β) (a : i ≠ 0) (x y : Site N)
    (off : x-y ∉ hood i N) :
    bil β (tr x (corrected β j i N)) (tr y (corrected β j i N)) = 0 := by
  let Z := corrected β j i N
  rw [← show tr x (tr (y-x) Z) = tr y Z by rw [← tr_add,add_sub_cancel],
      Columns.invariant,Columns.sym]
  apply orthogonal β j i hn bp a
  intro u s U
  change Z (Fold.move (y-x) (act u j i s U)) = Z (Fold.move (y-x) U)
  apply localize β j i off
  intro z ne
  have r : y-x+z ≠ 0 := by
    intro e
    apply ne
    rw [eq_neg_of_add_eq_zero_right e,neg_sub]
  funext k
  simp [Fold.move,act,changeLinks,r]

theorem bulk (per : N = 2*B) (b : i = 1 ∨ i = 3) (bp : 0 ≤ β) (c : Site N → ℝ) :
    Q β (expand c (corrected β j i N)) ≤ 37324872 * norm2 c := by
  have n : 2 ≤ N := by have := NeZero.pos N; omega
  have a : i ≠ 0 := by rcases b with rfl|rfl <;> decide
  let Z := corrected β j i N
  let f (x : Site N) := c x • tr x Z
  have h (x y : Site N) (off : x-y ∉ hood i N) : bil β (f x) (f y) = 0 := by
    rw [Columns.sym]
    unfold f
    rw [map_smul,Columns.sym,map_smul,remote β j i n bp a x y off,smul_zero,smul_zero]
  apply (finite_range β f (hood i N) h).trans
  have k (x : Site N) : Q β (f x) = c x ^ 2 * Q β Z := by
    rw [show f x = c x • tr x Z from rfl,scaleQ,Q,Columns.invariant]
    rfl
  simp_rw [k,← sum_mul]
  have d : ((hood i N).card:ℝ) ≤ 36 := by exact_mod_cast count (N:=N) i
  have l : ((hood i N).card:ℝ) * Q β Z ≤ 37324872 := by
    apply (mul_le_mul d (cost β per j i b bp) (nonneg β Z) (by norm_num)).trans
    norm_num
  have p : 0 ≤ norm2 c := sum_nonneg fun _ _ => sq_nonneg _
  rw [mul_left_comm,mul_comm]
  exact mul_le_mul_of_nonneg_right l p

#print axioms finite_range
#print axioms remote
#print axioms bulk
end Ward
end ObliqueWilson.Time.Shear
