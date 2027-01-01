import RadiusConsecutivePack

/-! Arbitrary coefficients on both adjacent halves are allowed, separately at every even position. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

variable {B : ℕ} (hn : 8 ≤ N) (per : N = 2*B) (bp : 0 ≤ β)
    (a b c : ℕ → ℝ)

omit [NeZero N] in
theorem pack_eq :
    pack B (fun i => bundle N (a i) (b i) (c i)) =
      train B a (center N) + train B b (inward N true) + train B c (inward N false) := by
  simp only [pack,bundle,map_add,map_smul,sum_add_distrib,train]

include hn per bp
theorem packed_floor :
    floorCost * (∑ i ∈ range B, a i^2) ≤
      (max 1 β)^2 * Q β
        (train B a (center N) + train B b (inward N true) + train B c (inward N false)) := by
  let F := fun i => bundle N (a i) (b i) (c i)
  have e := pack_bound β hn per F (fun _ => bundle_reads hn _ _ _)
  rw [← pack_eq]
  refine le_trans ?_ (mul_le_mul_of_nonneg_left e (sq_nonneg _))
  rw [mul_sum,mul_sum]
  exact sum_le_sum fun i _ => bundle_cost β hn (a i) (b i) (c i) bp (walls_out β hn (F i))

#print axioms pack_eq
#print axioms packed_floor
end Noise
end ObliqueWilson.Time.Staple.Radius
