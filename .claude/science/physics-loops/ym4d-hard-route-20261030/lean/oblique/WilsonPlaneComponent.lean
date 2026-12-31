import WilsonPlaneAngleBound

/-! A patch error growing only as the square root of β/q.
The coordinates are the three nonscalar ones of a single loop.
A bound at long physical time separation does not follow. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]
variable (j : Fin 3) (β : ℝ) (bp : 1 ≤ β)
variable (L : Slab N) (l : L.a = 5) (op : L.opposed) (i : Fin 4) (hi : i < 2)
variable {q : ℕ} (large : 3 ≤ q) (fit : 2*q+3 < N)

include bp in
theorem small_angle {ε : ℝ} (ep : 0 < ε) :
    ∃ d : Step, 0 < d.y ∧ 160 * (β*d.y) ≤ 1 ∧ 200 * (β*d.y)^2 ≤ ε := by
  let a := min (1/160:ℝ) (Real.sqrt (ε/200))
  have p : 0 < a := by unfold a; positivity
  have b : a ≤ 1/160 := min_le_left _ _
  have v : 0 < β := by linarith
  let y := a/β
  have hp : 0 < y := by unfold y; positivity
  have h : y ≤ 1 := (div_le_iff₀ v).mpr (by linarith)
  have e : β*y = a := mul_div_cancel₀ _ v.ne'
  have z : 0 ≤ 1-y^2 := by nlinarith
  have s := Real.sq_sqrt z
  let d : Step := ⟨Real.sqrt (1-y^2),y,by linarith,Real.sqrt_nonneg _,by
    nlinarith only [s,sq_nonneg y]⟩
  refine ⟨d,hp,?_,?_⟩
  · change 160 * (β*y) ≤ _
    rw [e]
    linarith
  change 200 * (β*y)^2 ≤ _
  rw [e]
  have t := pow_le_pow_left₀ p.le (show a ≤ Real.sqrt (ε/200) from min_le_right _ _) 2
  rw [Real.sq_sqrt (by positivity)] at t
  linarith

include bp l op large fit in
theorem component_bound :
    energyOf β (residue β L (2*q+3) (component j i N hi)) ≤
      18 * 51360 * Real.sqrt (110592 * β / (q:ℝ)) := by
  rw [mul_assoc]
  change _ ≤ 18 * price β q
  by_contra! a
  obtain ⟨d,p,z,u⟩ := small_angle β bp (half_pos (sub_pos.mpr a))
  have h := angle_bound d j p β bp z L l op i hi large fit
  linarith only [a,h,u]

#print axioms small_angle
#print axioms component_bound
end ObliqueWilson.Time.Tangent
