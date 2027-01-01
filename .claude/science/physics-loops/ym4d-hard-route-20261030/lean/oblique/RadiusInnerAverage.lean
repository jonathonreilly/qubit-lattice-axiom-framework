import RadiusTwistCost

/-! Average the insertion over the first three links with the outer two held fixed. The remaining factor costs only one thirty-second. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Local Tube
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)
variable {x : Site N} {a : Fin 4} {U V : Field G N}
  (bp : 0 ≤ β) (small : β ≤ 1/64000)

open Tangent Spatial.Spin
def innerMean (U : Field G N) (u t : SU) :=
  spinAvg (fun k => spinAvg (fun j => spinAvg (fun i =>
    insertion (Tube.twist U i j k u t))))

omit [NeZero N] in
theorem inner_bound (hn : 4 ≤ N) (U : Field G N) (u t : SU) :
    |innerMean U u t| ≤ 1/32 := by
  let a := signed (remainder U t) (electricWord U u) (magneticWord U t)
      (plaquette (above U) 0 1 false true) (plaquette (above U) 0 1 true false)
        (plaquette (above U) 0 1 false false)
  have w : |a| ≤ 2 := by
    have h := oriented U 1 1 1 u t hn
    exact (congrArg abs h.symm).le.trans (Shear.bounded _)
  let z := channel (L U 0) (R U 0 1) u
  let p : SU := above U 0 0
  let r : SU := above U (axisAt N 1) 0
  let m : SU := t * (show SU from above U (axisAt N 0) 1)
  have e (i j k : SU) : insertion (Tube.twist U i j k u t) =
      faceProduct (channel (L U 0) (R U 0 0) i)
        (channel (L U (axisAt N 0)) (R U (axisAt N 0) 1) j)
        (channel (L U (axisAt N 1)) (R U (axisAt N 1) 0) k) z p m r * a := by
    refine (substitute U i j k u t hn).trans ?_
    have w : R U 0 1 = (show G.Carrier from U 0 1 * U (axisAt N 1) 2) := by simp [R]; rfl
    unfold z integrand
    rw [w]
    rfl
  unfold innerMean
  simp_rw [e,avg_scale]
  rw [Tube.transport,abs_mul,abs_div,abs_of_pos (by norm_num : (0:ℝ) < 64)]
  have g : |τ (p*m*r⁻¹*z⁻¹)| ≤ 1 := su_bound 2 (by decide) _
  exact (mul_le_mul (div_le_div_of_nonneg_right g (by norm_num)) w
    (abs_nonneg _) (by norm_num)).trans (by norm_num)

theorem mean_le {f g : SU → ℝ} (h : ∀ x, f x ≤ g x) : spinAvg f ≤ spinAvg g :=
  div_le_div_of_nonneg_right (sum_le_sum (fun i _ => add_le_add (h _) (h _))) (by norm_num)

theorem plus_const (f : SU → ℝ) (r : ℝ) :
    spinAvg (fun x => f x + r) = spinAvg f + r := by
  unfold spinAvg
  rw [Fin.sum_univ_four,Fin.sum_univ_four]
  ring


#print axioms inner_bound
#print axioms mean_le
#print axioms plus_const
end Seam
end ObliqueWilson.Time.Staple.Radius
