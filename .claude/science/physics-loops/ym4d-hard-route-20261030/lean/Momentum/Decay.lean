import Spatial
import Time
import Cost

/-! From the time and axial translation integrals to a positive rate on
each spatial window. Both integrals must use the same measure. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal CStarAlgebra
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Momentum
noncomputable section

variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}

def ConeLaw (σ : TupleFunctional) (hp : IsPosSemidef (reflectionForm σ)) : Prop :=
  ∀ x : PhysicalSpace σ hp, ∃ μ : Measure (Fin 2 → ℝ), IsFiniteMeasure μ ∧
    (∀ᵐ p ∂μ, |p 1| ≤ p 0) ∧
    μ.real Set.univ = ‖x‖^2 ∧
    (∫ p, Real.exp (-(2 * p 0)) ∂μ) = ‖timeShift σ hp 1 x‖^2 ∧
    ∀ a : ℝ, (∫ p, Real.cos (a * p 1) ∂μ) = (⟪x,spaceShift σ hp (axis a) x⟫_ℂ).re

set_option maxHeartbeats 600000 in
theorem spatial_cost (h : ConeLaw σ hp) {N : ℕ} {a : ℝ} (ha : |a| ≤ N)
    (x : PhysicalSpace σ hp) :
    ‖x‖^2 - (⟪x,spaceShift σ hp (axis a) x⟫_ℂ).re ≤
      costAt N * (‖x‖^2 - ‖timeShift σ hp 1 x‖^2) := by
  obtain ⟨μ,hμ,hcone,hm,ht,hu⟩ := h x
  have he : ∀ᵐ p ∂μ, 0 ≤ p 0 := hcone.mono fun _ hh => (abs_nonneg _).trans hh
  rw [← hu a,← ht,← hm]
  refine integrated_cost (μ := μ) (E := fun p => p 0) (R := N) (u := fun p => a * p 1) (Nat.cast_nonneg _) he ?_ ?_ ?_
  · filter_upwards [hcone] with p hp'
    rw [abs_mul]
    exact mul_le_mul ha hp' (abs_nonneg _) (Nat.cast_nonneg _)
  · exact (integrable_const (μ := μ) (1:ℝ)).mono' (by apply Measurable.aestronglyMeasurable;fun_prop)
      (Eventually.of_forall fun p => by rw [Real.norm_eq_abs];exact Real.abs_cos_le_one _)
  · apply (integrable_const (μ := μ) (1:ℝ)).mono' (by apply Measurable.aestronglyMeasurable;fun_prop)
    filter_upwards [he] with p hp'
    rw [Real.norm_eq_abs,abs_of_pos (Real.exp_pos _)]
    exact Real.exp_le_one_iff.mpr (by linarith)

theorem compression (hr : HasReconstruction σ hp) (h : ConeLaw σ hp)
    {N : ℕ} (hn : 0 < N) {x : PhysicalSpace σ hp} (hx : x ∈ band (screen σ hp N)) :
    ‖timeShift σ hp 1 x‖^2 ≤ ratio N * ‖x‖^2 := by
  have hl (i : ℤ) (hi : i ∈ line N) : |(i : ℝ)| ≤ N := by
    obtain ⟨hi₁,hi₂⟩ := Finset.mem_Ico.mp hi
    rw [abs_of_nonneg (by exact_mod_cast hi₁ : 0 ≤ (i:ℝ))]
    exact_mod_cast hi₂.le
  refine step hn (screen_symm hr N) (fun i hi => spatial_cost h (hl i hi) x) ?_ hx
  intro i hi
  have he : -axis (i:ℝ) = axis (-(i:ℝ)) := by ext j;fin_cases j <;> simp [axis]
  unfold back
  rw [he]
  exact spatial_cost h (by rw [abs_neg];exact hl i hi) x

theorem decay (hr : HasReconstruction σ hp) (h : ConeLaw σ hp)
    {N : ℕ} (hn : 0 < N) {x : PhysicalSpace σ hp} (hx : x ∈ band (screen σ hp N))
    (t : ℝ≥0) :
    ‖timeShift σ hp t x‖ ≤ Real.exp (-rate N * (t:ℝ)) * ‖x‖ := by
  apply real_time (dynamics hr) (positive_rate N) _ t
  intro k
  rw [exponent]
  exact compression hr h hn (stable (screen_comm hr N k) hx)

#print axioms spatial_cost
#print axioms compression
#print axioms decay
end
end Momentum
