import ChargePhase
import ChargeTube

/-! One power of inverse energy suffices for a strong derivative. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

open StressCharge.Annulus
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

variable {f g : RealVec4 → ℂ} {u z : ℂ} {s b C : ℝ} {S : Set ℂ}

def dressed (s : ℝ) (g : RealVec4 → ℂ) (z : ℂ) (p : RealVec4) :=
  g p * hyper s z p

structure Controlled (s : ℝ) (g : RealVec4 → ℂ) (S : Set ℂ) (C : ℝ) : Prop where
  positive : 0 ≤ C
  meas : Measurable g
  domain : S ⊆ wide
  bound : ∀ z ∈ S, ∀ p, ‖dressed s g z p‖ ≤ C / (1+|p 0|)

variable (d : Controlled s g S C)

include d in
theorem dressed_bound (hz : z ∈ S) (p : RealVec4) :
    ‖dressed s g z p‖ ≤ C :=
  (d.bound z hz p).trans (div_le_self d.positive (le_add_of_nonneg_right (abs_nonneg _)))

include d in
theorem dressed_bdd (hz : z ∈ S) : IsBddMeasurableFun (dressed s g z) :=
  ⟨d.meas.mul (hyper_meas _ _),C,dressed_bound d hz⟩

theorem cost_cancel (hs : 0 ≤ s) (p : RealVec4) (hc : 0 ≤ C) :
    C / (1+|p 0|) * (82*s*|p 0|) ≤ C * (82*s) := by
  rw [div_mul_eq_mul_div,div_le_iff₀ (by positivity)]
  nlinarith only [show 0 ≤ C * s by positivity]

include d in
theorem derivative_bdd (hs : 0 ≤ s) (hz : z ∈ S) :
    IsBddMeasurableFun (fun p => dressed s g z p * secant s z z p) := by
  refine ⟨(dressed_bdd d hz).1.mul ?_,C*(82*s),fun p => ?_⟩
  · unfold secant longitudinal
    fun_prop
  · rw [norm_mul]
    have := d.positive
    exact (mul_le_mul (d.bound z hz p) (secant_bound hs (d.domain hz) (d.domain hz) p)
      (norm_nonneg _) (by positivity)).trans (cost_cancel hs p d.positive)

include d in
theorem quotient_bound (hs : 0 ≤ s) (hz : z ∈ S) (hu : u ∈ S) (e : u ≠ z) (p : RealVec4) :
    ‖quotient (dressed s g) z u p‖ ≤ 2*(C*(82*s)) := by
  have r := d.positive
  have a : ‖dressed s g u p - dressed s g z p‖ ≤
      2*(C / (1+|p 0|))*‖exponent s u p - exponent s z p‖ :=
    exp_difference _ _ _ (by positivity) (d.bound u hu p) (d.bound z hz p)
  rw [exponent_diff s (d.domain hz) (d.domain hu),norm_mul] at a
  rw [quotient,slope_def_field,norm_div,div_le_iff₀ (norm_sub_pos_iff.mpr e)]
  have h := (mul_le_mul_of_nonneg_left (secant_bound hs (d.domain hz) (d.domain hu) p)
    (show 0 ≤ C/(1+|p 0|) by positivity)).trans (cost_cancel hs p r)
  exact a.trans (le_trans (le_of_eq (by ring))
    ((mul_le_mul_of_nonneg_left h (show 0 ≤ 2*‖u-z‖ by positivity)).trans_eq (by ring)))

include hE d in
theorem dressed_deriv (hs : 0 ≤ s) (x : H) :
    DifferentiableOn ℂ (fun w => pvmIntegral E (dressed s g w) x) S := by
  intro z hz
  apply HasDerivWithinAt.differentiableWithinAt
  apply spectral_deriv hE x hz (fun _ hw => dressed_bdd d hw)
    (derivative_bdd d hs hz) _ (fun _ hw e => quotient_bound d hs hz hw e)
  intro p
  have t := (exponent_deriv s (d.domain hz) p).cexp.const_mul (g p)
  rw [← mul_assoc] at t
  exact t

#print axioms derivative_bdd
#print axioms quotient_bound
#print axioms dressed_deriv
end StressCharge.Wightman
