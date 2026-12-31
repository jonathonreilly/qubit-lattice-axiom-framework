import WilsonPlaneResidual

/-! Small real shifts see a single nonscalar coordinate of the
temporal plaquette, with an explicit uniform quadratic remainder. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]
variable (d : Step) (j : Fin 3) (dy : 0 < d.y)
variable (β : ℝ) (bp : 1 ≤ β) (small : 160 * (β*d.y) ≤ 1)

include bp dy small in
theorem expand_ratio (v : SU) :
    |β*d.y * coord v j.succ - (TraceApprox.shifted β (spin d j true) v - 1)| ≤
      5*(β*d.y)^2 := by
  have hp : 0 < β := by linarith
  let z := τ (spin d j true*v) - τ v
  have a : |z - d.y*coord v j.succ| ≤ d.y^2 := (vector d j dy true v).1
  have b : |β*z| ≤ 2*(β*d.y) := by
    rw [abs_mul,abs_of_pos hp]
    linarith only [mul_le_mul_of_nonneg_left (show |z| ≤ _ from (vector d j dy true v).2) hp.le]
  have e := Real.abs_exp_sub_one_sub_id_le
    (b.trans (by linarith only [small] : 2*(β*d.y) ≤ 1))
  have t := pow_le_pow_left₀ (abs_nonneg _) b 2
  rw [sq_abs] at t
  have h := abs_le.mp e
  have c := abs_le.mp a
  change |β*d.y * coord v j.succ - (Real.exp (β*z) - 1)| ≤ _
  rw [abs_le]
  constructor <;> linarith only [h,t,mul_le_mul_of_nonneg_left c.1 hp.le,
    mul_le_mul_of_nonneg_left c.2 hp.le,
    mul_nonneg (sub_nonneg.mpr bp) (mul_nonneg hp.le (sq_nonneg d.y))]

variable (L : Slab N) (l : L.a = 5) (i : Fin 4) (hi : i < 2)

def component (N : ℕ) (hi : i < 2) : Obs G N :=
  let p : Face N := Temporal.face (Time.point 5) hi
  ⟨fun U => coord (Response.loop p U) j.succ,Response.comp_cont p j.succ⟩

def probeRatio : Obs G N :=
  halfRatio ct β (moveLeg d j i true) (Time.point 5) L true *
    Temporal.correction L (Time.point 5) hi (spin d j true) β

include bp dy small l in
theorem approximation (U : Field G N) :
    |((β*d.y) • component j i N hi - (probeRatio d j β L i hi - 1)) U| ≤ 5*(β*d.y)^2 := by
  simp only [ContinuousMap.sub_apply,ContinuousMap.smul_apply,smul_eq_mul,
    ContinuousMap.one_apply,probeRatio,moveLeg]
  rw [Temporal.multiplier L _ hi _ l (point_time L l)]
  exact expand_ratio d j dy β bp small _

#print axioms expand_ratio
#print axioms approximation
end ObliqueWilson.Time.Tangent
