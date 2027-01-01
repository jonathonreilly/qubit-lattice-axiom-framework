import RadiusSteadyEdges

/-! Locate the only two oriented faces that can change in the displaced observable. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

variable (U : Field G N) (i j k u t : G.Carrier)
  (hn : 4 ≤ N)

include hn
omit [NeZero N]

theorem second_edge (a b : Fin 4) (ha : a = 0 ∨ a = 2) (hb : b = 1 ∨ b = 3) (s v : Bool)
    (off : ¬(b = 1 ∧ v = true ∧ ((a = 0 ∧ s = true) ∨ (a = 2 ∧ s = false)))) :
    Shear.edge (above (twist U i j k u t)) (offset a s) b v =
      Shear.edge (above U) (offset a s) b v := by
  rcases hb with rfl|rfl
  · cases v
    · apply dir_one_back U i j k u t hn
      rcases ha with rfl|rfl <;> simp [offset]
    rw [at_upper,at_upper]
    simp only [Shear.edge,↓reduceIte]
    rcases ha with rfl|rfl <;> cases s <;> simp at off
    · let z := axisAt N 2 + offset (N:=N) 0 false
      have h : z 2 = 1 := by simp [z,axisAt,offset]
      have ne : z ≠ axisAt N 2 + axisAt N 0 := by
        intro w
        exact z2 hn (by simpa [z,axisAt,offset] using congrFun w 0)
      rw [raised U i j k u t hn h]
      simp [ne]
      rfl
    let z := axisAt N 2 + offset (N:=N) 2 true
    have ne : z 2 ≠ 0 := by
      simp only [z,axisAt,Pi.add_apply,offset,Pi.single_eq_same,↓reduceIte]
      intro e
      exact z2 hn (add_eq_zero_iff_eq_neg'.mp e).symm
    have g : z ≠ 0 := fun e => ne (by rw [e]; rfl)
    have k₀ : z ≠ axisAt N 0 := by intro e; apply ne; rw [e]; simp [axisAt]
    have k₁ : z ≠ axisAt N 2 + axisAt N 0 := by
      intro e
      exact z1 hn (by simpa [z,axisAt,offset] using (congrFun e 0).symm)
    change twist U i j k u t z 1 = U z 1
    simp [twist,turns,g,k₀,k₁]
  exact steady_edge U i j k u t _ _ (by decide) (by decide) _

theorem untouched (a b : Fin 4) (ha : a = 0 ∨ a = 2) (hb : b = 1 ∨ b = 3) (s v : Bool)
    (off : ¬(b = 1 ∧ v = true ∧ ((a = 0 ∧ s = true) ∨ (a = 2 ∧ s = false)))) :
    plaquette (above (twist U i j k u t)) a b s v = plaquette (above U) a b s v := by
  rw [plaquette,plaquette,base_b U i j k u t hn b hb,
    second_edge U i j k u t hn a b ha hb s v off]
  rcases ha with rfl|rfl
  · have h : (offset (N:=N) b v) 2 = 0 := by rcases hb with rfl|rfl <;> simp [offset]
    rw [dir_zero U i j k u t hn 0 rfl,dir_zero U i j k u t hn _ h]
  rw [steady_edge U i j k u t _ _ (by decide : (2 : Fin 4) ≠ 0) (by decide),
    steady_edge U i j k u t _ _ (by decide : (2 : Fin 4) ≠ 0) (by decide)]

#print axioms second_edge
#print axioms untouched
end Tube
end ObliqueWilson.Time.Staple.Radius
