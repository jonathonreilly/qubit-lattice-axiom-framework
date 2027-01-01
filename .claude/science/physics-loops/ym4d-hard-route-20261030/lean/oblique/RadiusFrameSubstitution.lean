import RadiusTemporalFaces

/-! Insert the actual link rotations into the transported expression. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

def L (U : Field G N) (x : Site N) : SU := (U x 2)⁻¹
def R (U : Field G N) (x : Site N) (a : Fin 4) : SU := U x a * U (x+axisAt N a) 2

variable (U : Field G N) (i j k u t : G.Carrier)
  (hn : 4 ≤ N)

omit [NeZero N] in
theorem carry_twist (x : Site N) (a : Fin 4) :
    carry (twist U i j k u t) x a =
    channel (L U x) (R U x a) (turns N i j k u t x a) := by
  rw [carry,fixed_link U i j k u t _ 2 (by decide) (by decide),
    fixed_link U i j k u t _ 2 (by decide) (by decide)]
  change (U x 2)⁻¹ * (turns N i j k u t x a * U x a) * U (x+axisAt N a) 2 =
    (U x 2)⁻¹ * turns N i j k u t x a * (U x a * U (x+axisAt N a) 2)
  simp only [mul_assoc]

include hn
omit [NeZero N]

theorem upper_links :
    above (twist U i j k u t) 0 0 = above U 0 0 ∧
    above (twist U i j k u t) (axisAt N 0) 1 = t * above U (axisAt N 0) 1 ∧
    above (twist U i j k u t) (axisAt N 1) 0 = above U (axisAt N 1) 0 := by
  have e (x : Site N) (a : Fin 4) (h : x 2 = 0) :
      above (twist U i j k u t) x a =
        if a = 1 ∧ axisAt N 2 + x = axisAt N 2 + axisAt N 0 then t * above U x a
          else above U x a :=
    raised U i j k u t hn (by simp [axisAt,h] : (axisAt N 2 + x) 2 = 1) a
  rw [e 0 0 rfl,e _ 1 (by simp [axisAt]),e _ 0 (by simp [axisAt])]
  simp

theorem substitute :
    insertion (twist U i j k u t) =
    integrand (remainder U t) (channel (L U 0) (R U 0 0) i)
      (channel (L U (axisAt N 0)) (R U (axisAt N 0) 1) j)
      (channel (L U (axisAt N 1)) (R U (axisAt N 1) 0) k)
      (channel (L U 0) (R U 0 1) u) (above U 0 0) (t * above U (axisAt N 0) 1)
      (above U (axisAt N 1) 0) (above U 0 1) (plaquette (above U) 0 1 false true)
      (plaquette (above U) 0 1 true false) (plaquette (above U) 0 1 false false) := by
  obtain ⟨p,q,r⟩ := upper_links U i j k u t hn
  rw [upper_word,p,q,r,oriented U i j k u t hn]
  simp only [carry_twist,turns,unit_ne hn,↓reduceIte,show (1:Fin 4) ≠ 0 by decide]
  unfold integrand
  have h : R U 0 1 = (show G.Carrier from U 0 1 * U (axisAt N 1) 2) := by simp [R]; rfl
  rw [h]
  rfl

#print axioms carry_twist
#print axioms upper_links
#print axioms substitute
end Tube
end ObliqueWilson.Time.Staple.Radius
