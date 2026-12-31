import WilsonPlaneAngle

/-! Sum only over the affected faces at one site. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]
variable (d : Step) (j : Fin 3) (dy : 0 < d.y)
variable (i : Fin 4) (x : Site N) (U : Field G N)

def moveLeg (d : Step) (j : Fin 3) (i : Fin 4) (b : Bool) :=
  Temporal.leg i (spin d j b)

def change (b : Bool) :=
  action G U - action G (changeLinks (moveLeg d j i b) x U)

theorem local_sum (b : Bool) :
    change d j i x U b = ∑ p ∈ Local.affected x, shift d j x i p U b := by
  unfold change action
  rw [← sum_sub_distrib]
  symm
  apply sum_subset (filter_subset _ _)
  intro p _ a
  have h : p.val.1 ∉ Local.src x := fun k => a (mem_filter.mpr ⟨mem_univ _,k⟩)
  exact sub_eq_zero.mpr (Local.far_face x p h (Junction.fixed _ _ _))

include dy in
theorem bounds (hn : 2 ≤ N) :
    (∀ b, |change d j i x U b| ≤ 160*d.y) ∧
    |change d j i x U true + change d j i x U false| ≤ 160*d.y^2 := by
  have c : ((Local.affected x).card:ℝ) ≤ 80 := by exact_mod_cast Local.count_affected x
  constructor
  · intro b
    rw [local_sum]
    refine (abs_sum_le_sum_abs _ _).trans
      ((sum_le_sum (fun p _ => (face_bounds d j dy hn x i p U).1 b)).trans ?_)
    rw [sum_const,nsmul_eq_mul]
    linarith only [mul_le_mul_of_nonneg_right c dy.le]
  rw [local_sum,local_sum,← sum_add_distrib]
  refine (abs_sum_le_sum_abs _ _).trans
    ((sum_le_sum (fun p _ => (face_bounds d j dy hn x i p U).2)).trans ?_)
  rw [sum_const,nsmul_eq_mul]
  linarith only [mul_le_mul_of_nonneg_right c (sq_nonneg d.y)]

include dy in
theorem cost_rest (hn : 2 ≤ N) (L : Slab N) (hi : i < 2) (b : Bool) :
    |Temporal.rest L x hi (spin d j b) U| ≤ 160*d.y := by
  let A := univ.erase (Temporal.face x hi) ∩ Local.affected x
  have c : (A.card:ℝ) ≤ 80 := by
    exact_mod_cast (card_le_card inter_subset_right).trans (Local.count_affected x)
  let f := fun p => Temporal.effect L x (i:=i) (spin d j b) p U
  have e : Temporal.rest L x hi (spin d j b) U = ∑ p ∈ A, f p := by
    symm
    refine sum_subset inter_subset_left (fun p hp ha => ?_)
    have k : p.val.1 ∉ Local.src x := fun v =>
      ha (mem_inter.mpr ⟨hp,mem_filter.mpr ⟨mem_univ _,v⟩⟩)
    unfold f
    rw [Temporal.effect,Local.far_face _ _ k (Junction.fixed _ x U),sub_self,mul_zero]
  have k (p) : |f p| ≤ 2*d.y := by
    change |Split.fraction L.depth true p * shift d j x i p U b| ≤ _
    rw [abs_mul]
    exact (mul_le_of_le_one_left (abs_nonneg _) (show |Split.fraction L.depth true p| ≤ 1 by
      unfold Split.fraction; split_ifs <;> norm_num)).trans ((face_bounds d j dy hn x i p U).1 b)
  rw [e]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum (fun p _ => k p)).trans ?_)
  rw [sum_const,nsmul_eq_mul]
  linarith only [mul_le_mul_of_nonneg_right c dy.le]

#print axioms bounds
#print axioms cost_rest
end ObliqueWilson.Time.Tangent
