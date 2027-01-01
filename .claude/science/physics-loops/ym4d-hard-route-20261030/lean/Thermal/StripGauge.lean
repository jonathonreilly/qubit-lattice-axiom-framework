import Thermal.StripStep
import Thermal.Cylinder

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {R : Box}

theorem spatial_square (x : Vertex R) (i j : Fin 3) (h : i ≠ j) :
    spatialStep (spatialStep x i) j = spatialStep (spatialStep x j) i := by
  funext k
  by_cases hi : k = i
  · subst k; simp [spatialStep,h]
  by_cases hj : k = j
  · subst k; simp [spatialStep,Ne.symm h]
  simp [spatialStep,hi,hj]

theorem magnetic_gauge (x : Slice R) (g : Gauges R) :
    spatialAction (gaugeAction R (x,g)) = spatialAction x := by
  unfold spatialAction
  refine Finset.sum_congr rfl fun z _ => Finset.sum_congr rfl fun p _ => ?_
  let i := p.val.1
  let j := p.val.2
  have h : i ≠ j := ne_of_lt p.property
  have he := halfTrace_conjugate (g z)
    (x (z,i) * x (spatialStep z i,j) * (x (spatialStep z j,i))⁻¹ * (x (z,j))⁻¹)
  change faceLoss z p (gaugeAction R (x,g)) = faceLoss z p x
  refine congrArg (fun a : ℝ => 1-a) (Eq.trans ?_ he)
  congr 1
  simp only [gaugeAction,ContinuousMap.coe_mk]
  dsimp [i,j] at *
  rw [show spatialStep (spatialStep z p.val.1) p.val.2 =
      spatialStep (spatialStep z p.val.2) p.val.1 from spatial_square z _ _ h]
  group

theorem magnetic_half (β : ℝ) (x : Slice R) (g : Gauges R) :
    halfWeight β R (gaugeAction R (x,g)) = halfWeight β R x := by
  simp only [halfWeight,ContinuousMap.coe_mk,magnetic_gauge]

theorem slice_flip (F : Slice R → ℝ) (hf : Continuous F) :
    (∫ x, F (x⁻¹) ∂sliceHaar R) = ∫ x, F x ∂sliceHaar R := by
  let J (x y : Slice R) := F (x⁻¹*y)
  have hi : Integrable (Function.uncurry J) ((sliceHaar R).prod (sliceHaar R)) :=
    Continuous.integrable_of_hasCompactSupport (by unfold Function.uncurry J; fun_prop)
      (HasCompactSupport.of_compactSpace _)
  have h₁ (x : Slice R) : (∫ y, J x y ∂sliceHaar R) = ∫ y, F y ∂sliceHaar R :=
    integral_mul_left_eq_self F x⁻¹
  have h₂ (y : Slice R) : (∫ x, J x y ∂sliceHaar R) = ∫ x, F (x⁻¹) ∂sliceHaar R := by
    rw [← integral_mul_left_eq_self (μ := sliceHaar R) (fun x => J x y) y]
    simp [J,mul_assoc]
  have h := integral_integral_swap (f := J) hi
  simpa only [h₁,h₂,integral_const,probReal_univ,one_smul] using h.symm

theorem frame_integral (g : Gauges R) (F : Slice R → ℝ) (hf : Continuous F) :
    (∫ x, F (gaugeAction R (x,g)) ∂sliceHaar R) = ∫ x, F x ∂sliceHaar R := by
  let a : Slice R := fun e => g e.1
  let b : Slice R := fun e => (g (spatialStep e.1 e.2))⁻¹
  change (∫ x, F (a*x*b) ∂sliceHaar R) = _
  rw [integral_mul_left_eq_self (μ := sliceHaar R) (fun x => F (x*b)) a,
    ← slice_flip (fun x => F (x*b)) (by fun_prop),← slice_flip F hf,
    ← integral_mul_left_eq_self (μ := sliceHaar R) (fun x => F (x⁻¹*b)) b]
  simp [mul_assoc]

theorem first_gauge (β : ℝ) (x y : Slice R) (g : Gauges R) :
    transferKernel β R (gaugeAction R (x,g),y) = transferKernel β R (x,y) := by
  let a := gaugeAction R
  let w := halfWeight β R
  let k := temporal β R
  change w (gaugeAction R (x,g)) * w y *
    (∫ h, k (a (x,g),a (y,h)) ∂gaugeHaar R) = w x * w y * ∫ h, k (x,a (y,h)) ∂gaugeHaar R
  rw [magnetic_half,← integral_mul_left_eq_self (μ := gaugeHaar R)
    (fun h => k (a (x,g),a (y,h))) g]
  simp only [w,k,a,← gauge_mul,temporal_gauge]

#print axioms spatial_square
#print axioms magnetic_gauge
#print axioms magnetic_half
#print axioms slice_flip
#print axioms frame_integral
#print axioms first_gauge
end
end GapChain.Thermal
