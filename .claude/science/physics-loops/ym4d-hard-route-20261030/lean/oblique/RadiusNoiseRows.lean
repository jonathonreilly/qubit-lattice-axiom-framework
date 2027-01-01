import RadiusNoiseFrame

/-! In the two transported tangent frames, the squared overlap remaining after the shear projection has trace at least one. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Overlap.Two Tangent Spatial.Spin Information.Junction

theorem parseval (a b x : SU) :
    ∑ i, (contraction (frame a b i) x)^2 = 1 - (τ x)^2 := by
  have one : τ 1 = 1 := by simp [τ,G,reTrace]
  have h := resolve a b x x
  rw [inv_mul_cancel,one] at h
  have v := resolve a b x 1
  simp only [mul_one,trace_inv] at v
  let r (i) := τ ((frame a b i)⁻¹*x)
  let t (i) := τ (frame a b i)
  have m (i) : (contraction (frame a b i) x)^2 =
      r i * r i - 2 * (r i * t i) * τ x + t i ^ 2 * (τ x)^2 := by
    unfold Tangent.contraction r t
    ring
  simp_rw [m]
  unfold r t
  rw [sum_add_distrib,sum_sub_distrib,← sum_mul,← sum_mul,← mul_sum,h,v,scalar]
  ring

theorem four (a b c d : SU) :
    ∑ i, ∑ j, (contraction (frame a b i) (frame c d j))^2 = 3 := by
  rw [sum_comm]
  simp_rw [parseval]
  rw [sum_sub_distrib,scalar]
  norm_num

theorem nine (a b c d : SU) :
    1 ≤ ∑ i : Fin 3, ∑ j : Fin 3,
      (contraction (frame a b i.succ) (frame c d j.succ))^2 := by
  have row (x : SU) : ∑ j, (contraction x (frame c d j))^2 = 1 - (τ x)^2 := by
    simp_rw [flip x,parseval]
  have k := four a b c d
  rw [Fin.sum_univ_succ,row] at k
  conv_lhs at k =>
    rhs
    rw [sum_comm,Fin.sum_univ_succ]
    rhs
    rw [sum_comm]
  have m := parseval a b (frame c d 0)
  rw [Fin.sum_univ_succ] at m
  linarith only [k,m,sq_nonneg (τ (frame a b 0)),sq_nonneg (τ (frame c d 0)),
    sq_nonneg (contraction (frame a b 0) (frame c d 0))]

#print axioms parseval
#print axioms four
#print axioms nine
end Noise
end ObliqueWilson.Time.Staple.Radius
