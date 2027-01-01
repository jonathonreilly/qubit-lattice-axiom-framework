import RadiusSpectrum
import WilsonScreenTrace

/-! Control the cost of a first difference using both senses of
a rotation. The observable may have an arbitrary exterior offset. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

def mode (f : Obs G N) :=
  moved β p i f + moved β p (Screen.reverse i) f = (2*(Response.choose β).x) • f

omit [NeZero N] in
theorem advance (h : mode β p i f) :
    moved β p i (Screen.jump β p i f) =
      (2*(Response.choose β).x) • Screen.jump β p i f + Screen.jump β p (Screen.reverse i) f := by
  ext U
  have a := ContinuousMap.congr_fun h U
  have b := ContinuousMap.congr_fun h (rot β p i U)
  simp only [Screen.jump,moved,ContinuousMap.coe_mk,ContinuousMap.sub_apply,
    ContinuousMap.add_apply,ContinuousMap.smul_apply,smul_eq_mul,unrot] at a b ⊢
  linarith only [a,b]

theorem combination (u v : Obs G N) (c : ℝ) :
    Q β (c • u + v) ≤ 2*c^2*Q β u + 2*Q β v := by
  have h := (Wave.square (law G N β)).para (c • u) v
  have a := Columns.nonneg β (c • u - v)
  have b : Q β (c • u + v) ≤ 2*Q β (c • u)+2*Q β v := by
    change Q β (c • u - v) + Q β (c • u + v) = 2*Q β (c • u)+2*Q β v at h
    linarith only [h,a]
  rwa [scaleQ,← mul_assoc] at b

theorem cheap (h : mode β p i f) (le : Q β (Screen.jump β p (Screen.reverse i) f) ≤
    Q β (Screen.jump β p i f)) :
    diagonal β p i (Screen.jump β p i f) ≤ 24 * Q β (Screen.jump β p i f) := by
  let u := Screen.jump β p i f
  let v := Screen.jump β p (Screen.reverse i) f
  let c := 2*(Response.choose β).x
  have d : 0 ≤ c := mul_nonneg (by norm_num) (Response.choose β).pos
  have l : c ≤ 2 := by unfold c; linarith only [(Response.choose β).hi]
  have r : Q β (c • u + v) ≤ 10 * Q β u := by
    have b : c^2 ≤ 4 := by nlinarith only [d,l]
    linarith only [combination β u v c,le,mul_le_mul_of_nonneg_right b (Columns.nonneg β u)]
  have t : Q β ((c-1) • u + v) ≤ 4 * Q β u := by
    have b : (c-1)^2 ≤ 1 := by nlinarith only [d,l]
    linarith only [combination β u v (c-1),le,mul_le_mul_of_nonneg_right b (Columns.nonneg β u)]
  have a : moved β p i u = c • u + v := advance β p i h
  have b : Screen.jump β p i u = -((c-1) • u + v) := by
    rw [Screen.jump,a,sub_smul,one_smul]
    abel
  change Q β (Screen.jump β p i u) + 2*Q β (moved β p i u) ≤ 24*Q β u
  rw [a,b,← neg_one_smul ℝ,scaleQ]
  linarith only [t,r]

#print axioms advance
#print axioms combination
#print axioms cheap
end Spatial
end ObliqueWilson.Time.Staple.Radius
