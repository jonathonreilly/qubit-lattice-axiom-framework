import RadiusSquarePaths

/-! Separate the signed contribution of the lower edge. The remaining terms may still see the upper rotation. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

def magnet (U : Field G N) (t a : G.Carrier) : ℝ :=
  (Tangent.contraction a (magneticWord U t) -
    Tangent.contraction a (plaquette (above U) 0 1 false true) -
    (Tangent.contraction a (plaquette (above U) 0 1 true false) -
      Tangent.contraction a (plaquette (above U) 0 1 false false)))/4

def remainder (U : Field G N) (t : G.Carrier) : ℝ :=
  term (above U) 3 +
  (magnet U t (plaquette (above U) 2 1 true true) -
    (magnet U t (plaquette (above U) 2 1 true false) -
      magnet U t (plaquette (above U) 2 1 false false)))/4

variable (U : Field G N) (i j k u t : G.Carrier)
  (hn : 4 ≤ N)

include hn
omit [NeZero N]

theorem oriented :
    clover N (above (twist U i j k u t)) =
      signed (remainder U t) (electricWord U u) (magneticWord U t)
      (plaquette (above U) 0 1 false true) (plaquette (above U) 0 1 true false)
        (plaquette (above U) 0 1 false false) := by
  let W := above (twist U i j k u t)
  have all (a : Fin 4) (e : a = 0 ∨ a = 2) (s v : Bool) :
      plaquette W a 3 s v = plaquette (above U) a 3 s v :=
    untouched U i j k u t hn a 3 e (Or.inr rfl) s v (by simp)
  have stable : term W 3 = term (above U) 3 := by
    unfold term
    simp only [all 0 (Or.inl rfl),all 2 (Or.inr rfl)]
  have A (s v : Bool) (l : ¬(s = true ∧ v = true)) :
      plaquette W 0 1 s v = plaquette (above U) 0 1 s v :=
    untouched U i j k u t hn 0 1 (Or.inl rfl) (Or.inl rfl) s v (by cases s <;> cases v <;> simp_all)
  have B (s v : Bool) (l : ¬(s = false ∧ v = true)) :
      plaquette W 2 1 s v = plaquette (above U) 2 1 s v :=
    untouched U i j k u t hn 2 1 (Or.inr rfl) (Or.inl rfl) s v (by cases s <;> cases v <;> simp_all)
  have c (a : G.Carrier) :
      (alt fun x y => Tangent.contraction a (plaquette W 0 1 x y)) = magnet U t a := by
    rw [alt,A false true (by decide),A true false (by decide),A false false (by decide)]
    unfold W
    rw [magnetic_face U i j k u t hn]
    rfl
  change term W 1 + term W 3 = _
  rw [stable,term]
  simp_rw [c]
  rw [alt,B true true (by decide),B true false (by decide),B false false (by decide)]
  unfold W
  rw [electric_face U i j k u t hn]
  unfold signed remainder magnet
  ring

#print axioms oriented
end Tube
end ObliqueWilson.Time.Staple.Radius
