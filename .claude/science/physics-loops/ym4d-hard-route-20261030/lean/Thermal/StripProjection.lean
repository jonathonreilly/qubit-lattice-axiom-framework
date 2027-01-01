import Thermal.StripGauge

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {R : Box}

def rawStrip (β : ℝ) (R : Box) (t : ℕ) : C(Slice R × Slice R,ℝ) :=
  ⟨fun z => halfWeight β R z.1 * halfWeight β R z.2 * Real.exp (slabLog β R t z),by fun_prop⟩

theorem raw_initial (β : ℝ) (x y : Slice R) :
    transferKernel β R (x,y) =
      ∫ g, rawStrip β R 0 (x,gaugeAction R (y,g)) ∂gaugeHaar R := by
  simp only [rawStrip,ContinuousMap.coe_mk,magnetic_half,integral_const_mul]
  rfl

theorem raw_step (β : ℝ) (t : ℕ) (x y : Slice R) :
    rawStrip β R (t+1) (x,y) =
      ∫ w, rawStrip β R t (x,w) * rawStrip β R 0 (w,y) ∂sliceHaar R := by
  change halfWeight β R x * halfWeight β R y *
    Real.exp (middleAverage (stripLog β (slabLog β R t)) (x,1,y)) = _
  rw [middle_formula,← integral_const_mul]
  apply integral_congr_ae
  refine ae_of_all _ fun w => ?_
  simp only [stripLog,rawStrip,ContinuousMap.coe_mk,slabLog,halfWeight,← Real.exp_add]
  congr 1
  ring

theorem end_project (β : ℝ) (t : ℕ) (x y : Slice R) :
    cylinder β R t (x,y) = ∫ g, rawStrip β R t (x,gaugeAction R (y,g)) ∂gaugeHaar R := by
  induction t generalizing y with
  | zero => exact raw_initial β x y
  | succ t ih =>
    let a := gaugeAction R
    let k := transferKernel β R
    let f := rawStrip β R t
    let J (w : Slice R) (g : Gauges R) := f (x,a (w,g)) * k (w,y)
    let H (w : Slice R) (g : Gauges R) := f (x,w) * rawStrip β R 0 (w,a (y,g))
    have hi : Integrable (Function.uncurry J) ((sliceHaar R).prod (gaugeHaar R)) :=
      Continuous.integrable_of_hasCompactSupport (by unfold Function.uncurry J; fun_prop)
        (HasCompactSupport.of_compactSpace _)
    have hj : Integrable (Function.uncurry H) ((sliceHaar R).prod (gaugeHaar R)) :=
      Continuous.integrable_of_hasCompactSupport (by unfold Function.uncurry H; fun_prop)
        (HasCompactSupport.of_compactSpace _)
    have he (g : Gauges R) : (∫ w, J w g ∂sliceHaar R) =
        ∫ w, f (x,w) * transferKernel β R (w,y) ∂sliceHaar R := by
      rw [← frame_integral g (fun w => f (x,w) * transferKernel β R (w,y)) (by fun_prop)]
      simp only [first_gauge]
      rfl
    rw [cylinder_succ]
    simp_rw [ih,← integral_mul_const,raw_step]
    change (∫ w, ∫ g, J w g ∂gaugeHaar R ∂sliceHaar R) =
      ∫ g, ∫ w, H w g ∂sliceHaar R ∂gaugeHaar R
    rw [integral_integral_swap (f := J) hi,← integral_integral_swap (f := H) hj]
    simp only [he,integral_const,probReal_univ,one_smul,H,integral_const_mul]
    simp_rw [raw_initial β _ y]
    rfl

#print axioms raw_initial
#print axioms raw_step
#print axioms end_project
end
end GapChain.Thermal
