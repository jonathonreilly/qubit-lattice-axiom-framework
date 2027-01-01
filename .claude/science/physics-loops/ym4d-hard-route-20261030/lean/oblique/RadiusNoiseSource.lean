import RadiusNoiseMixed

/-! Uniform mixed response on the actual pair of Wilson links. The field outside them and the residual depending separately on each link are arbitrary. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Overlap.Two Tangent Spatial.Spin Information.Junction

variable (d : Step)

def stir (U : Field G N) (u t : SU) := Tube.twist U 1 1 1 u t

def Separate (F : Field G N → ℝ) : Prop :=
  ∀ (U : Field G N) (u t : Bool → SU), delta (fun s r => F (stir U (u s) (t r))) = 0

def test (F : Field G N → ℝ) (U : Field G N) (i j : Fin 3) (s t : Bool) :=
  F (stir U (spin d i s) (spin d j t))

omit [NeZero N] in
theorem response (hn : 4 ≤ N) (U : Field G N) :
    (d.y^2/4)^2 ≤ ∑ i, ∑ j, (delta (test d Seam.source U i j))^2 := by
  let a := (U 0 2)⁻¹
  let b := U 0 1 * U (Tube.axisAt N 1) 2 * (Tube.above U 0 1)⁻¹
  let c := Tube.above U 0 0
  let e := Tube.above U (Tube.axisAt N 0) 1 * (Tube.above U (Tube.axisAt N 1) 0)⁻¹ *
    (Tube.above U 0 1)⁻¹
  have k := tangent_energy d a b c e (fun j t => Tube.remainder U (spin d j t))
    (plaquette (Tube.above U) 0 1 false true) (plaquette (Tube.above U) 0 1 true false)
    (plaquette (Tube.above U) 0 1 false false)
  apply k.trans_eq
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  apply congrArg (fun g => (delta g)^2)
  funext s t
  unfold test Seam.source stir
  rw [Tube.oriented U 1 1 1 (spin d i s) (spin d j t) hn]
  congr 1
  · have l (w : G.Carrier) : a*w*b = Tube.electricWord U w := by
      simp only [a,b,Tube.electricWord,mul_assoc]
    exact l (spin d i s)
  · have l (w : G.Carrier) : c*w*e = Tube.magneticWord U w := by
      simp only [c,e,Tube.magneticWord,mul_assoc]
    exact l (spin d j t)

omit [NeZero N] in
theorem residual {F : Field G N → ℝ} (free : Separate F) (hn : 4 ≤ N) (U : Field G N) :
    (d.y^2/4)^2 ≤ ∑ i, ∑ j, (delta (test d (Seam.source - F) U i j))^2 := by
  have e (i j) : delta (test d (Seam.source - F) U i j) =
      delta (test d Seam.source U i j) := by
    have k := free U (spin d i) (spin d j)
    simp only [delta,test,Pi.sub_apply] at k ⊢
    linarith only [k]
  simp_rw [e]
  exact response d hn U

#print axioms response
#print axioms residual
end Noise
end ObliqueWilson.Time.Staple.Radius
