import ChargeLimits

/-! Differentiate on a set with bounded measurable difference
quotients. The limit is taken in Hilbert norm for every fixed input. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

variable {f g : RealVec4 → ℂ} {u z : ℂ} {s b C : ℝ} {S : Set ℂ}

def quotient (F : ℂ → RealVec4 → ℂ) (z u : ℂ) (p : RealVec4) :=
  _root_.slope (fun w => F w p) z u

theorem quotient_def (F : ℂ → RealVec4 → ℂ) (z u : ℂ) :
    quotient F z u = fun p => (u-z)⁻¹ * F u p + (-(u-z)⁻¹) * F z p := by
  ext1 p
  rw [quotient,slope_def_module,smul_eq_mul]
  ring

include hE in
theorem spectral_deriv {F : ℂ → RealVec4 → ℂ} (x : H) (hz : z ∈ S)
    (a : ∀ u ∈ S, IsBddMeasurableFun (F u)) (hg : IsBddMeasurableFun g)
    (d : ∀ p, HasDerivAt (fun w => F w p) (g p) z)
    (q : ∀ u ∈ S, u ≠ z → ∀ p, ‖quotient F z u p‖ ≤ C) :
    HasDerivWithinAt (fun w => pvmIntegral E (F w) x) (pvmIntegral E g x) S z := by
  rw [hasDerivWithinAt_iff_tendsto_slope]
  have h : ∀ᶠ u in 𝓝[S \ {z}] z, Measurable (quotient F z u) ∧
      ∀ p, ‖quotient F z u p‖ ≤ C := by
    filter_upwards [self_mem_nhdsWithin] with u hu
    refine ⟨?_,q u hu.1 hu.2⟩
    rw [quotient_def]
    exact (measurable_const.mul (a u hu.1).1).add (measurable_const.mul (a z hz).1)
  have e := spectral_limit hE x hg h
    (fun p => hasDerivWithinAt_iff_tendsto_slope.mp ((d p).hasDerivWithinAt (s := S)))
  refine e.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with u hu
  rw [quotient_def,pvmIntegral_linear_comb hE.isPVM facts calcFacts weakFacts _ _
    (a u hu.1) (a z hz),neg_smul,← sub_eq_add_neg,_root_.sub_apply,
    _root_.smul_apply,_root_.smul_apply,slope_def_module,smul_sub]

#print axioms quotient_def
#print axioms spectral_deriv
end StressCharge.Wightman
