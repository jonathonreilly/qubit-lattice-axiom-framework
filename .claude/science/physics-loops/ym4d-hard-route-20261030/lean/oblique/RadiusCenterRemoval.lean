import RadiusCenterSupport

/-! Insert one exponential difference at no cost by subtracting an odd integral. -/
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
  (hx : x ∈ origins N) (z : x 2 = 0) (l : a < 2) (e : singleAt x a U V)

def compensated (β : ℝ) (B : ℕ) (U : Field G N) :=
  reduced β B (marks N) U * Real.exp (-β * sheet U)

def loss (β t : ℝ) := 1 - Real.exp (-β*t)
def cut (β : ℝ) (x : Site N) (a : Fin 4) (U : Field G N) :=
  loss β (throughTime U x a)

def seed (U : Field G N) := loopTrace U * source U

omit [NeZero N] in
theorem through_cont (x : Site N) {a : Fin 4} (l : a < 2) :
    Continuous (fun U => throughTime U x a) := by
  simp_rw [fun U => temporal_trace U x a l]
  exact continuous_const.sub (face_cont G ct (vertical x l))

omit [NeZero N] in
theorem cut_cont (x : Site N) {a : Fin 4} (l : a < 2) : Continuous (cut β x a) :=
  continuous_const.sub (Real.continuous_exp.comp (continuous_const.mul (through_cont x l)))

include per
theorem compensated_cont (bp : 0 ≤ β) : Continuous (compensated (N:=N) β B) :=
  (reduced_rp β per bp (marks N)).c.mul (Real.continuous_exp.comp (continuous_const.mul sheet_cont))

include size
omit [NeZero N] in
theorem seed_cont : Continuous (seed (N:=N)) := by
  have h : Continuous (loopTrace (N:=N)) := by
    rw [← show traceFace (ground N) = loopTrace from funext ground_trace]
    exact continuous_const.sub (face_cont G ct _)
  exact h.mul (source_upper per size).c

include z l hx
theorem remove_cut (bp : 0 ≤ β) {H : Fn N} (hc : Continuous H)
    {i j k : G.Carrier} (r : ∀ W, singleAt x a (Tube.twist W i j k 1 1) W)
    (odd : ∀ W, H (Tube.twist W i j k 1 1) = - H W) :
    (∫ W, compensated β B W * (H W * cut β x a W) ∂base G N) =
      ∫ W, compensated β B W * H W ∂base G N := by
  let F := fun W => compensated β B W * H W
  let A := fun W => F W * Real.exp (-β * throughTime W x a)
  have c : Continuous F := (compensated_cont β per bp).mul hc
  have d : Continuous A :=
    c.mul (Real.continuous_exp.comp (continuous_const.mul (through_cont x l)))
  have eq (W : Field G N) : A (Tube.twist W i j k 1 1) = - A W := by
    have s := single_reduced β per size hx z l (r W)
    simp only [mul_add,Real.exp_add] at s
    unfold A F compensated
    rw [odd]
    linear_combination -H W * s
  have v := (Mean.rotate d i j k 1 1).value
  change (∫ W, A (Tube.twist W i j k 1 1) ∂base G N) = ∫ W, A W ∂base G N at v
  simp_rw [eq,integral_neg] at v
  have y : (∫ W, A W ∂base G N) = 0 := by linarith
  have m (W) : compensated β B W * (H W * cut β x a W) = F W - A W := by
    unfold A F cut loss
    ring
  simp_rw [m]
  rw [integral_sub (c.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (d.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)),y,sub_zero]


#print axioms through_cont
#print axioms cut_cont
#print axioms compensated_cont
#print axioms seed_cont
#print axioms remove_cut
end Seam
end ObliqueWilson.Time.Staple.Radius
