import Overlap
import Variance

/-! Comparison between the variance before the two observations
and the mean variance after observing them. All other links on the
middle slice are still held fixed. -/
open MeasureTheory Real Finset
namespace Separation
noncomputable section

variable {ι Y : Type*} [Fintype ι] [MeasurableSpace Y]

theorem redraw (σ : Measure (Links ι)) [IsProbabilityMeasure σ]
    (ν : Measure Y) [IsProbabilityMeasure ν]
    {β r b : ℝ} (hb : 0 ≤ β)
    (hs : ∀ᵐ s ∂σ, UnitLinks s)
    (cap : ∀ x, UnitLinks x → b ≤ σ.real (Metric.closedBall x r))
    (h : Links ι) (u : Y → Links ι) (hh : ∀ i, ‖h i‖ ≤ 4) (hu : ∀ y i, ‖u y i‖ ≤ 2)
    (f : Links ι → ℝ) (q : Y → ℝ)
    (iq : Integrable q ν) (isq : Integrable (fun y => (q y)^2) ν)
    (hq : (∫ y, q y ∂ν) = 0)
    (int : ∀ y, Integrable (errorTerm (density σ β (h+u y)) f (q y)) σ)
    (id : Integrable (fun y => ∫ s, errorTerm (density σ β (h+u y)) f (q y) s ∂σ) ν) :
    let δ := b * exp (-(β * costs h r))
    let D := ∫ y, ∫ s, errorTerm (density σ β (h+u y)) f (q y) s ∂σ ∂ν
    δ * (D + ∫ y, (q y)^2 ∂ν) ≤ (2+δ)*D := by
  apply averageRisk ν iq isq id hq
  intro y z
  obtain ⟨iy,py⟩ := density_bound σ hb hs (h+u y)
  obtain ⟨_,pz⟩ := density_bound σ hb hs (h+u z)
  have p : 0 ≤ density σ β (h+u y) := fun s => (exp_pos _).le.trans (py s)
  have q' : 0 ≤ density σ β (h+u z) := fun s => (exp_pos _).le.trans (pz s)
  exact pairRisk σ p q' (min_int σ _ _ iy p q') (int y) (int z)
    (overlap σ hb hs cap h _ _ hh (hu y) (hu z))

theorem five {h : Links (Fin 5)} (hh : ∀ i, 19/5 ≤ ‖h i‖) :
    costs h (1/1000) < 8/3 := by
  have step (i : Fin 5) : price ‖h i‖ ≤ 10/19 := by
    have h1 := hh i
    rw [price, if_neg (by linarith : ¬ ‖h i‖ ≤ 2)]
    exact (div_le_iff₀ (by linarith : 0 < ‖h i‖)).mpr (by linarith)
  calc
    _ ≤ ∑ _ : Fin 5, (10/19 + 6*(1/1000) : ℝ) :=
      sum_le_sum fun i _ => by linarith [step i]
    _ < _ := by norm_num

theorem budget : (8/3:ℝ) * (11/(3*π^2)) < 1 := by
  have h := Real.pi_gt_d2
  field_simp
  nlinarith

#print axioms redraw
#print axioms five
#print axioms budget
end
end Separation
