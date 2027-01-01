import RadiusNoiseTurn

/-! The double difference cancels the additive terms and reads a single contraction with coefficient minus one quarter of the squared sine. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Overlap.Two Tangent Spatial.Spin Information.Junction

def delta (f : Bool → Bool → ℝ) := f true true - f true false - (f false true - f false false)

variable (d : Step) (i j : Fin 3) (a b c e : SU)

theorem mixed_contract :
    delta (fun s t => contraction (spun d i a b s) (spun d j c e t)) =
      4*d.y^2 * contraction (frame a b i.succ) (frame c e j.succ) := by
  unfold delta
  rw [contract_second,contract_second,← mul_sub,contract_diff]
  ring

theorem mixed_signed (h : Bool → ℝ) (x y z : SU) :
    delta (fun s t => Tube.signed (h t) (spun d i a b s) (spun d j c e t) x y z) =
      -(d.y^2/4) * contraction (frame a b i.succ) (frame c e j.succ) := by
  have k := mixed_contract d i j a b c e
  unfold delta at k
  unfold delta Tube.signed
  linear_combination -k / 16

theorem tangent_energy (h : Fin 3 → Bool → ℝ) (x y z : SU) :
    (d.y^2/4)^2 ≤ ∑ i : Fin 3, ∑ j : Fin 3,
      (delta (fun s t => Tube.signed (h j t) (spun d i a b s) (spun d j c e t) x y z))^2 := by
  simp_rw [mixed_signed,mul_pow,neg_sq,← mul_sum]
  exact le_mul_of_one_le_right (sq_nonneg _) (nine a b c e)

#print axioms mixed_contract
#print axioms mixed_signed
#print axioms tangent_energy
end Noise
end ObliqueWilson.Time.Staple.Radius
