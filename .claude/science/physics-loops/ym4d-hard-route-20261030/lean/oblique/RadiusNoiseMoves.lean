import RadiusNoisePreimage

/-! Compose two distinct single-link moves. No independence of the two links is needed in the probability estimate. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Overlap.Two Tangent Spatial.Spin Information.Junction

def upper (N : ℕ) := Tube.axisAt N 2 + Tube.axisAt N 0

def Outside (K : Set (Field G N)) : Prop :=
  ∀ (u t : SU) (U : Field G N), stir U u t ∈ K ↔ U ∈ K

def leg (u : G.Carrier) (j : Fin 4) : G.Carrier := if j = 1 then u else 1

omit [NeZero N] in
theorem move_pair (hn : 4 ≤ N) (U : Field G N) (u t : G.Carrier) :
    stir U u t = changeLinks (leg t) (upper N)
      (changeLinks (leg u) 0 U) := by
  change Tube.twist U 1 1 1 u t = _
  have h (x : Site N) (e : x = upper N) : x ≠ 0 ∧ x ≠ Tube.axisAt N 0 := by
    have v : x 2 = 1 := by simp [e,upper,Tube.axisAt]
    constructor <;> intro b <;> apply Tube.z1 hn <;> rw [← v,b] <;> simp [Tube.axisAt]
  funext x i
  by_cases p : i = 1
  · subst i
    by_cases a : x = upper N
    · have v : x = Tube.axisAt N 2 + Tube.axisAt N 0 := a
      simp only [Tube.twist,Tube.turns,changeLinks,leg,if_neg (h x a).1,
        if_neg (h x a).2,if_pos a,if_pos v,if_neg (show (1:Fin 4) ≠ 0 by decide),↓reduceIte]
    have w : x ≠ Tube.axisAt N 2 + Tube.axisAt N 0 := a
    simp [Tube.twist,Tube.turns,changeLinks,leg,a,w,ite_mul]
  simp [Tube.twist,Tube.turns,changeLinks,leg,p]

omit [NeZero N] in
theorem no_change (x : Site N) (U : Field G N) :
    changeLinks (leg 1) x U = U := by
  funext y i
  simp [changeLinks,leg]

omit [NeZero N] in
theorem both_inv (hn : 4 ≤ N) {K : Set (Field G N)} (inv : Outside K) (d : Step)
    (i : Fin 3) (s : Bool) :
    turn d i 0 s ⁻¹' K = K ∧ turn d i (upper N) s ⁻¹' K = K := by
  constructor
  · ext U
    have e := move_pair hn U (spin d i s) 1
    rw [no_change] at e
    exact (congrArg (· ∈ K) e.symm).to_iff.trans (inv (spin d i s) 1 U)
  ext U
  have e := move_pair hn U 1 (spin d i s)
  rw [no_change] at e
  exact (congrArg (· ∈ K) e.symm).to_iff.trans (inv 1 (spin d i s) U)

#print axioms move_pair
#print axioms no_change
#print axioms both_inv
end Noise
end ObliqueWilson.Time.Staple.Radius
