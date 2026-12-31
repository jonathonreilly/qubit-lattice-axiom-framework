import WilsonPlaneLeg

/-! Uniform first and centered second differences for a single face. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]
variable (d : Step) (j : Fin 3) (dy : 0 < d.y)

theorem tilt : 1 - d.x ≤ d.y^2 := by
  nlinarith only [d.unit,mul_nonneg d.pos (sub_nonneg.mpr d.hi)]

include dy in
theorem vector (b : Bool) (v : SU) :
    |τ (spin d j b * v) - τ v - (if b then d.y else -d.y)*coord v j.succ| ≤ d.y^2 ∧
    |τ (spin d j b * v) - τ v| ≤ 2*d.y := by
  have a : |τ v| ≤ 1 := su_bound 2 (by decide) v
  have h : |(d.x-1)*τ v| ≤ d.y^2 := by
    rw [abs_mul,abs_of_nonpos (sub_nonpos.mpr d.hi)]
    apply (mul_le_mul_of_nonneg_left a (by linarith only [d.hi])).trans
    linarith only [tilt d]
  let u := (if b then d.y else -d.y)*coord v j.succ
  have e : |u| ≤ d.y := by
    unfold u
    rw [abs_mul,show |if b then d.y else -d.y| = d.y by split <;> simp [abs_of_pos dy]]
    exact mul_le_of_le_one_right dy.le (Response.bound v _)
  have k : τ (spin d j b * v) - τ v = (d.x-1)*τ v + u := by
    rw [Response.linear]; unfold u; ring
  rw [k,show (if b then d.y else -d.y)*coord v j.succ = u from rfl,add_sub_cancel_right]
  exact ⟨h,(abs_add_le _ _).trans (by
    have y : d.y ≤ 1 := by nlinarith only [d.unit,sq_nonneg d.x]
    nlinarith only [h,e,y,dy])⟩

def shift (x : Site N) (i : Fin 4) (p : Face N) (U : Field G N) (b : Bool) :=
  YangMills.Wilson.energy G U p - energyAfter x i p U (spin d j b)

omit [NeZero N] in
include dy in
theorem face_bounds (hn : 2 ≤ N) (x : Site N) (i : Fin 4) (p : Face N) (U : Field G N) :
    (∀ b, |shift d j x i p U b| ≤ 2*d.y) ∧
    |shift d j x i p U true + shift d j x i p U false| ≤ 2*d.y^2 := by
  by_cases a : Temporal.hit x i p
  · obtain ⟨v,h⟩ := at_leg x i p U hn a
    have e (b) : shift d j x i p U b = τ (spin d j b*v) - τ v := by
      rw [shift,← neutral x i p U,h,h,one_mul]
      ring
    simp only [e]
    refine ⟨fun b => (vector d j dy b v).2,?_⟩
    have k := single_cost d j true v
    rw [Bool.not_true,abs_le] at k
    rw [abs_le]
    constructor <;> linarith only [k,tilt d]
  simp only [shift,energyAfter,Temporal.unchanged x _ a,sub_self,add_zero,abs_zero]
  exact ⟨fun _ => by positivity,by positivity⟩

#print axioms vector
#print axioms face_bounds
end ObliqueWilson.Time.Tangent
