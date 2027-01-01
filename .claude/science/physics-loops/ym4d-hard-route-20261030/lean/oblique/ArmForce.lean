import ArmRotation

/-! The patch error for the linear response, with the angle eliminated. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Tangent
variable (j : Fin 3) (i : Fin 4) (bp : 1 ≤ β)
  (L : Slab N) (l : L.a = 5) (op : L.opposed)
  {q : ℕ} (large : 3 ≤ q) (fit : 2*q+3 < N)

def cost (β : ℝ) (q : ℕ) := 32 * Tangent.price β q * β^2

include bp l op large fit in
theorem force_bound :
    Q β (residue β L (2*q+3) (force β j i N)) ≤ cost β q := by
  let R := residue β L (2*q+3)
  let f := force β j i N
  let C := 2 * (2*51280)^2 * β^4
  have c : 0 ≤ C := by unfold C; positivity
  change Q β (R f) ≤ _
  by_contra! bad
  obtain ⟨d,dy,small,k⟩ := Ward.tiny β (by linarith) c (sub_pos.mpr bad)
  have y : d.y ≤ 1 := by nlinarith only [bp,dy,small]
  let g := twist β d j i N
  let e := g - 1 - d.y • f
  have a : Q β (R g) ≤ 16 * (price β q * (β*d.y)^2) :=
    rotate_bound β d j i dy bp small L l op large fit
  have b : Q β (R e) ≤ (2 * (51280 * (β*d.y)^2))^2 :=
    residual_bound β L _ e (first_order β d j i dy bp small (by omega))
  have u : d.y • R f = R g + (-1:ℝ) • R e := by
    dsimp only [e]
    rw [map_sub,map_sub,map_smul,show R 1 = 0 from residue_unit _ _ _,neg_one_smul]
    abel
  have v : Q β (R f) ≤ cost β q + C * d.y^2 := by
    apply le_of_mul_le_mul_left _ (sq_pos_of_pos dy)
    rw [← scaleQ,u]
    refine (add_cost _ _ _).trans ?_
    rw [scaleQ]
    unfold cost C
    linarith only [a,b]
  have t := mul_le_mul_of_nonneg_left (pow_le_of_le_one (le_of_lt dy) y (by decide : 2 ≠ 0)) c
  linarith only [t,v,k]

#print axioms force_bound
end Arm
end ObliqueWilson.Time.Shear.Ward
