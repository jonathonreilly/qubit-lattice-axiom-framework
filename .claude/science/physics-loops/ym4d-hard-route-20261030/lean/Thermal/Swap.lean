import Thermal.Cylinder

/-! The determinant of two copies of a real kernel.
Integrating its square yields the exact defect in the fourth moment. -/

namespace GapChain.Thermal
open MeasureTheory
noncomputable section

abbrev Four (X : Type*) := (X × X) × (X × X)

variable {X : Type*} [TopologicalSpace X] [CompactSpace X]
  [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]
  (μ : Measure X) [IsProbabilityMeasure μ]

abbrev fourLaw := (μ.prod μ).prod (μ.prod μ)

def direct (k : C(X × X, ℝ)) : C(Four X, ℝ) :=
  ⟨fun p => k (p.1.1,p.2.1) * k (p.1.2,p.2.2),by fun_prop⟩

def crossed (k : C(X × X, ℝ)) : C(Four X, ℝ) :=
  ⟨fun p => k (p.1.1,p.2.2) * k (p.1.2,p.2.1),by fun_prop⟩

def overlap (k : C(X × X, ℝ)) (p : X × X) : ℝ :=
  ∫ v, k (p.1,v) * k (p.2,v) ∂μ

def mass2 (k : X × X → ℝ) : ℝ := ∫ z, k z ^ 2 ∂μ.prod μ

theorem product_mass (k : C(X × X, ℝ)) :
    (∫ p, direct k p ^ 2 ∂fourLaw μ) = mass2 μ k ^ 2 := by
  rw [integral_prod _ (Continuous.integrable_of_hasCompactSupport
    (by fun_prop) (HasCompactSupport.of_compactSpace _))]
  let f (x : X) := ∫ v, k (x,v)^2 ∂μ
  have hm : mass2 μ k = ∫ x, f x ∂μ :=
    integral_prod _ (Continuous.integrable_of_hasCompactSupport
      (by fun_prop) (HasCompactSupport.of_compactSpace _))
  rw [hm,sq,← integral_prod_mul f f]
  refine integral_congr_ae (ae_of_all _ fun p => ?_)
  simp only [direct,ContinuousMap.coe_mk,mul_pow]
  exact integral_prod_mul (fun v => k (p.1,v)^2) (fun v => k (p.2,v)^2)

theorem cross_mass (k : C(X × X, ℝ)) :
    (∫ p, crossed k p ^ 2 ∂fourLaw μ) = mass2 μ k ^ 2 := by
  rw [← product_mass μ k]
  rw [integral_prod _ (Continuous.integrable_of_hasCompactSupport
      (by fun_prop) (HasCompactSupport.of_compactSpace _)),
    integral_prod (fun p => direct k p ^ 2) (Continuous.integrable_of_hasCompactSupport
      (by fun_prop) (HasCompactSupport.of_compactSpace _))]
  refine integral_congr_ae (ae_of_all _ fun p => ?_)
  exact integral_prod_swap (fun z => direct k (p,z) ^ 2)

theorem mixed_mass (k : C(X × X, ℝ)) :
    (∫ p, direct k p * crossed k p ∂fourLaw μ) = mass2 μ (overlap μ k) := by
  rw [integral_prod _ (Continuous.integrable_of_hasCompactSupport
    (by fun_prop) (HasCompactSupport.of_compactSpace _))]
  refine integral_congr_ae (ae_of_all _ fun p => ?_)
  dsimp only [overlap]
  rw [sq,← integral_prod_mul]
  refine integral_congr_ae (ae_of_all _ fun z => ?_)
  simp only [direct,crossed,ContinuousMap.coe_mk]
  ring

theorem swap_mass (k : C(X × X, ℝ)) :
    (∫ p, (direct k p - crossed k p)^2 ∂fourLaw μ) =
      2 * (mass2 μ k ^ 2 - mass2 μ (overlap μ k)) := by
  have he (p : Four X) : (direct k p - crossed k p)^2 =
      (direct k p)^2 + (crossed k p)^2 - 2 * (direct k p * crossed k p) := by ring
  have hd : Integrable (fun p => direct k p ^ 2) (fourLaw μ) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hc : Integrable (fun p => crossed k p ^ 2) (fourLaw μ) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  simp_rw [he]
  rw [integral_sub (f := fun p => direct k p ^ 2 + crossed k p ^ 2)
    (g := fun p => 2 * (direct k p * crossed k p)) (hd.add hc) (Continuous.integrable_of_hasCompactSupport
      (by fun_prop) (HasCompactSupport.of_compactSpace _)),
    integral_add hd hc,integral_const_mul,product_mass,cross_mass,mixed_mass]
  ring

#print axioms product_mass
#print axioms cross_mass
#print axioms mixed_mass
#print axioms swap_mass
end
end GapChain.Thermal
