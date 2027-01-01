import RadiusLawWilson
import Mathlib.Topology.ContinuousMap.Weierstrass

/-! All positive integer moments determine the compact probability law, including its mass at zero. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

open Polynomial

def power (n : ℕ) (x : Base) := x.val ^ n

theorem power_integrable (μ : Weights) (n : ℕ) : Integrable (power n) (μ : Measure Base) :=
  (BoundedContinuousFunction.mkOfCompact
    ⟨power n,continuous_subtype_val.pow n⟩).integrable _

theorem evaluate (μ : Weights) (p : Polynomial ℝ) :
    (∫ x : Base, p.eval x.val ∂(μ : Measure Base)) =
      ∑ n ∈ Finset.range (p.natDegree+1), p.coeff n *
        ∫ x, power n x ∂(μ : Measure Base) := by
  have e (x : Base) : p.eval x.val =
      ∑ n ∈ Finset.range (p.natDegree+1), p.coeff n * power n x :=
    eval_eq_sum_range _
  simp_rw [e]
  rw [integral_finsetSum _ (fun n _ => (power_integrable μ n).const_mul _)]
  simp_rw [integral_const_mul]

theorem error (μ : Weights) (f : BoundedContinuousFunction Base ℝ) (p : Polynomial ℝ) :
    |(∫ x : Base, p.eval x.val ∂(μ : Measure Base)) - (∫ x, f x ∂(μ : Measure Base))| ≤
      ‖p.toContinuousMapOn _ - f.toContinuousMap‖ := by
  have a : Integrable (fun x : Base => p.eval x.val) (μ : Measure Base) :=
    (BoundedContinuousFunction.mkOfCompact (p.toContinuousMapOn _)).integrable _
  rw [← integral_sub a (f.integrable _),← Real.norm_eq_abs]
  let b := p.toContinuousMapOn (Set.Icc (0:ℝ) 1) - f.toContinuousMap
  apply le_trans (norm_integral_le_of_norm_le_const (C:=‖b‖)
    (Eventually.of_forall fun x => b.norm_coe_le_norm x))
  simp [b]

theorem unique {μ ν : Weights} (e : ∀ n : ℕ, 0 < n →
    (∫ x, power n x ∂(μ : Measure Base)) = ∫ x, power n x ∂(ν : Measure Base)) : μ = ν := by
  have w (n : ℕ) : (∫ x, power n x ∂(μ : Measure Base)) = ∫ x, power n x ∂(ν : Measure Base) := by
    rcases Nat.eq_zero_or_pos n with rfl|a
    · simp [power]
    exact e n a
  apply Subtype.ext
  change (μ : Measure Base) = (ν : Measure Base)
  apply ext_of_forall_integral_eq_of_IsFiniteMeasure
  intro f
  by_contra d
  obtain ⟨p,r⟩ := exists_polynomial_near_continuousMap 0 1 f.toContinuousMap _
    (half_pos (abs_pos.mpr (sub_ne_zero.mpr d)))
  have a := (error μ f p).trans_lt r
  have b := (error ν f p).trans_lt r
  rw [evaluate] at a b
  simp_rw [w] at a
  have k := abs_sub_le ((∫ x, f x ∂(μ : Measure Base))) (∑ n ∈ Finset.range (p.natDegree+1),
    p.coeff n * ∫ x, power n x ∂(ν : Measure Base)) (∫ x, f x ∂(ν : Measure Base))
  rw [abs_sub_comm _ (∫ x, f x ∂(μ : Measure Base))] at a
  linarith only [k,a,b]

#print axioms power_integrable
#print axioms evaluate
#print axioms error
#print axioms unique
end ObliqueWilson.Time.Staple.Radius.Channel.Law
