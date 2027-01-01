import RadiusCenterRemoval

/-! The integral with three exponential differences equals the original compensated pairing exactly. -/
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

def cutSeed (β : ℝ) (U : Field G N) :=
  seed U * cut β 0 0 U * cut β (axisAt N 0) 1 U * cut β (axisAt N 1) 0 U

omit [NeZero N] in
theorem cutSeed_cont (c : Continuous (seed (N:=N))) : Continuous (cutSeed (N:=N) β) :=
  ((c.mul (cut_cont β 0 (by decide : (0 : Fin 4) < 2))).mul
    (cut_cont β _ (by decide : (1 : Fin 4) < 2))).mul (cut_cont β _ (by decide))

include per size
theorem triple_cut (bp : 0 ≤ β) :
    (∫ U : Field G N, compensated β B U * cutSeed β U ∂base G N) =
    (∫ U : Field G N, compensated β B U * seed U ∂base G N) := by
  have hn : 4 ≤ N := by omega
  have l : (0:Fin 4) < 2 := by decide
  have m : (1:Fin 4) < 2 := by decide
  have z : (0 : Site N) 2 = 0 := rfl
  have d : axisAt N 0 2 = 0 := by simp [axisAt]
  have e : axisAt N 1 2 = 0 := by simp [axisAt]
  have c := seed_cont per size
  let H₁ := fun U : Field G N => seed U * cut β 0 0 U
  let H₂ := fun U : Field G N => H₁ U * cut β (axisAt N 0) 1 U
  have c₁ : Continuous H₁ := c.mul (cut_cont β 0 l)
  have c₂ : Continuous H₂ := c₁.mul (cut_cont β _ m)
  have a := remove_cut β per size (by simp [origins] : (0:Site N) ∈ origins N)
    z l bp c single_I (by
      intro U
      rw [seed,seed,(bottom_sign U hn).1,stable_source U hn,neg_mul])
  have b := remove_cut β per size (by simp [origins] : axisAt N 0 ∈ origins N)
    d m bp c₁ single_II (by
      intro U
      have f := through_same d m (single_II U) hn z l (by simp)
      simp only [H₁,seed,(bottom_sign U hn).2.1,stable_source U hn,cut,f,neg_mul])
  have g := remove_cut β per size (by simp [origins] : axisAt N 1 ∈ origins N)
    e l bp c₂ single_III (by
      intro U
      have f := through_same e l (single_III U) hn z l (by simp [Ne.symm (unit_ne hn 1)])
      have k := through_same e l (single_III U) hn d m (by simp)
      simp only [H₂,H₁,seed,(bottom_sign U hn).2.2,stable_source U hn,cut,f,k,neg_mul])
  exact g.trans (b.trans a)


#print axioms cutSeed_cont
#print axioms triple_cut
end Seam
end ObliqueWilson.Time.Staple.Radius
