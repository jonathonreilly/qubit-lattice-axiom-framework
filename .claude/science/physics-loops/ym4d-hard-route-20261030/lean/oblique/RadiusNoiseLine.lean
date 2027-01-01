import RadiusNoiseCeiling

/-! Two-sided variance bounds for every signed row of the scaled clover on an even temporal sublattice, with constants independent of volume and coupling. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

theorem mean_zero :
    (∫ U, clover N U ∂law G N β) = 0 := by
  have k := integral_rev (0:ZMod N) ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β
    (clover N)
  have r (U : Field G N) : clover N (Time.reflect 0 U) = -clover N U := by
    have h : clover N (Time.reflect 0 U) =
        -slide 2 (2*0) (clover N) U := DFunLike.congr_fun ((Shear.odd (N:=N)).2 0) U
    simpa only [mul_zero,slide_zero] using h
  simp only [r,integral_neg] at k
  linarith only [k]

def row (N B : ℕ) (c : ℕ → ℝ) := max 1 β • train B c (clover N)

theorem centered (B : ℕ) (c : ℕ → ℝ) :
    (∫ U, row β N B c U ∂law G N β) = 0 := by
  have i (k) (_ : k ∈ range B) :
      Integrable (fun U => c k * atIndex k (clover N) U) (law G N β) :=
    (c k • atIndex k (clover N)).continuous.integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have a (k) : (∫ U, atIndex k (clover N) U ∂law G N β) = 0 :=
    (translate_int (Pi.single 2 (evenAt N k)) ct β (clover N)).trans (mean_zero β)
  simp only [row,train,ContinuousMap.smul_apply,smul_eq_mul,ContinuousMap.sum_apply]
  rw [integral_const_mul,integral_finsetSum _ i]
  simp only [integral_const_mul,a,mul_zero,sum_const_zero]

theorem variance_bounds {B : ℕ} (per : N = 2*B) (hn : 8 ≤ N) (bp : 0 ≤ β) (c : ℕ → ℝ) :
    floorCost * (∑ i ∈ range B, c i^2) ≤ Q β (row β N B c) ∧
      Q β (row β N B c) ≤ 132710400 * (∑ i ∈ range B, c i^2) := by
  have a : (max 1 β)^2 * Q β (clover N) ≤ 4147200 := by
    rcases le_total 1 β with h|h
    · rw [max_eq_right h]
      exact coupling_bound β per bp
    rw [max_eq_left h,one_pow,one_mul]
    linarith only [Shear.moment β N]
  rw [row,scaleQ]
  refine ⟨time_floor β hn per bp c,?_⟩
  have k := mul_le_mul_of_nonneg_left (time_upper β per c (clover N) Shear.odd)
    (sq_nonneg (max 1 β))
  linarith only [k,mul_le_mul_of_nonneg_left a
    (sum_nonneg (s:=range B) fun i _ => sq_nonneg (c i))]

#print axioms mean_zero
#print axioms centered
#print axioms variance_bounds
end Noise
end ObliqueWilson.Time.Staple.Radius
