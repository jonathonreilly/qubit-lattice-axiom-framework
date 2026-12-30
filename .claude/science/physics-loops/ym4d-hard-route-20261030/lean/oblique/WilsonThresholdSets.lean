import Mathlib

/-!
An integral comparison on open threshold events. Only positive
parts occur, so the result can be applied to a function and its
negative separately. Absolute differences measure disagreement.
-/
noncomputable section
open MeasureTheory Set Function
namespace ObliqueWilson.Wave.Band

def bit (x t : ℝ) : ℝ := (Ico 0 x).indicator (fun _ => 1) t

theorem area (x : ℝ) : (∫ t, bit x t) = max x 0 := by
  change (∫ t, (Ico 0 x).indicator (1 : ℝ → ℝ) t) = _
  rw [integral_indicator_one measurableSet_Ico,
    Real.volume_real_Ico,sub_zero]

theorem bit_int (x : ℝ) : Integrable (bit x) volume := by
  apply (integrable_indicator_iff measurableSet_Ico).mpr
  exact integrableOn_const (by rw [Real.volume_Ico]; exact ENNReal.ofReal_ne_top)

theorem piece {x y : ℝ} (le : y ≤ x) :
    (∫ t, |bit x t - bit y t|) = |max x 0 - max y 0| := by
  have h (t) : |bit x t - bit y t| = bit x t - bit y t := by
    apply abs_of_nonneg
    apply sub_nonneg.mpr
    simp only [bit,indicator,mem_Ico]
    split_ifs <;> grind
  simp_rw [h]
  rw [integral_sub (bit_int x) (bit_int y),area,area,abs_of_nonneg
    (sub_nonneg.mpr (max_le_max le le_rfl))]

theorem difference (x y : ℝ) :
    (∫ t, |bit x t - bit y t|) = |max x 0 - max y 0| := by
  rcases le_total y x with e|e
  · exact piece e
  simp_rw [abs_sub_comm (bit x _),abs_sub_comm (max x 0)]
  exact piece e

variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [MeasurableSpace X]
  [OpensMeasurableSpace X] (μ : Measure X) [IsFiniteMeasure μ]

theorem bit_prod (f : C(X,ℝ)) :
    Integrable (uncurry fun u t => bit (f u) t) (μ.prod volume) := by
  have h : MeasurableSet {p : X × ℝ | p.2 ∈ Ico 0 (f p.1)} :=
    (measurableSet_le measurable_const measurable_snd).inter
      (measurableSet_lt measurable_snd (f.continuous.measurable.comp measurable_fst))
  have m : Measurable (uncurry fun u t => bit (f u) t) := by
    exact (measurable_const (a := (1:ℝ))).indicator h
  rw [integrable_prod_iff m.aestronglyMeasurable]
  refine ⟨Filter.Eventually.of_forall (fun u => bit_int (f u)),?_⟩
  have e (x t : ℝ) : ‖bit x t‖ = bit x t := by
    simp only [bit,indicator]
    split <;> simp
  simp only [uncurry_apply_pair,e,area]
  exact (f.continuous.max continuous_const).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)

theorem positive_error (f g : C(X,ℝ)) (a b : ℝ) {e : ℝ → ℝ} (he : Integrable e volume)
    (h : ∀ t : ℝ, a * (∫ u, bit (f u) t ∂μ) ≤ b * (∫ u, |bit (f u) t - bit (g u) t| ∂μ) + e t) :
    a * (∫ u, max (f u) 0 ∂μ) ≤ b * (∫ u, |max (f u) 0 - max (g u) 0| ∂μ) + ∫ t, e t := by
  have x := bit_prod μ f
  have y : Integrable (uncurry fun u t => |bit (f u) t - bit (g u) t|) (μ.prod volume) :=
    (x.sub (bit_prod μ g)).abs
  have l := integral_mono (x.integral_prod_right.const_mul a) ((y.integral_prod_right.const_mul b).add he) h
  simp only [Pi.add_apply] at l
  rw [integral_add (y.integral_prod_right.const_mul b) he,integral_const_mul,integral_const_mul] at l
  have p := integral_integral_swap x
  have q := integral_integral_swap y
  simp only [uncurry_apply_pair] at l
  rw [← p,← q] at l
  simpa only [area,difference] using l

theorem positive_compare (f g : C(X,ℝ)) (a b : ℝ)
    (h : ∀ t : ℝ, a * (∫ u, bit (f u) t ∂μ) ≤ b * ∫ u, |bit (f u) t - bit (g u) t| ∂μ) :
    a * (∫ u, max (f u) 0 ∂μ) ≤ b * ∫ u, |max (f u) 0 - max (g u) 0| ∂μ := by
  simpa using positive_error μ f g a b (integrable_zero ℝ ℝ volume) (by simpa using h)

#print axioms positive_error
#print axioms area
#print axioms difference
#print axioms positive_compare
end ObliqueWilson.Wave.Band
