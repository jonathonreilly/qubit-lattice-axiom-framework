import RadiusConsecutiveInside

/-! Each cell combines a central clover with the halves contributed by its left and right neighbors. The two-wall residual detects the central coefficient. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

def bundle (N : ℕ) (a b c : ℝ) := a • center N + b • inward N true + c • inward N false

variable (hn : 8 ≤ N) (a b c : ℝ)

theorem bundle_reads : (cell hn).closed.reads (bundle N a b c) := by
  intro U W
  simp only [bundle,ContinuousMap.add_apply,ContinuousMap.smul_apply]
  rw [center_reads hn U W,inward_reads hn true U W,inward_reads hn false U W]

theorem still_free {g : Obs G N} (h : (cell hn).around.reads g) :
    Separate (slide 2 (-3) (a • (g - b • inward N true - c • inward N false))) := by
  intro U u t
  have z := on_boundary hn h U u t
  have l := inward_private hn true U u t
  have r := inward_private hn false U u t
  simp only [delta,map_smul,map_sub,ContinuousMap.smul_apply,smul_eq_mul,
    ContinuousMap.sub_apply] at z l r ⊢
  linear_combination a*z - a*b*l - a*c*r

theorem bundle_cost (bp : 0 ≤ β) {g : Obs G N} (h : (cell hn).around.reads g) :
    floorCost * a^2 ≤ (max 1 β)^2 * Q β (bundle N a b c - g) := by
  by_cases e : a = 0
  · rw [e,zero_pow (by decide : 2 ≠ 0),mul_zero]
    exact mul_nonneg (sq_nonneg _) (nonneg _ _)
  let y := a⁻¹ • (g - b • inward N true - c • inward N false)
  have p : slide 2 (-3) (center N) = mark N := by
    rw [center,← slide_add,show (-3:ZMod N)+4=1 by ring]
    rfl
  have w : Separate (slide 2 (-3) y) := still_free hn a⁻¹ b c h
  have d := cost β (by omega : 4 ≤ N) bp w
  rw [← p,← map_sub,show Q β (slide 2 (-3) (center N-y)) = Q β (center N-y) from
    invariant β _ _ _] at d
  have m : bundle N a b c - g = a • (center N-y) := by
    unfold bundle y
    rw [smul_sub,smul_inv_smul₀ e]
    abel
  rw [m,scaleQ]
  linarith only [mul_le_mul_of_nonneg_right d (sq_nonneg a)]

#print axioms bundle_reads
#print axioms still_free
#print axioms bundle_cost
end Noise
end ObliqueWilson.Time.Staple.Radius
