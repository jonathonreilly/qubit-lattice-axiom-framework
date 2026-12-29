import Flag

/-! An estimate in the joint experiment with one refill. F is the
reading on the original slice, W is the refilled reading, U and V are
the adjacent readings. a is the indicator of likelihood acceptance.
The input for the signed rejection term is a two-step matrix element. -/

open MeasureTheory
namespace Separation
noncomputable section

theorem rejection {a : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1) (F U V : ℝ) :
    (1-a)*F^2 ≤ (F-U)^2 + (F-V)^2 + 2*((1-a)*(U*V)) := by
  linarith [mul_nonneg (sub_nonneg.mpr ha') (sq_nonneg (F-U-V)),
    mul_nonneg ha (sq_nonneg (F-U)), mul_nonneg ha (sq_nonneg (F-V))]

theorem acceptError {a : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1) (F U W : ℝ) :
    a*(W-F)^2 ≤ 2*(F-U)^2 + 2*(a*(W-U)^2) := by
  linarith [mul_nonneg ha (sq_nonneg (W+F-2*U)),
    mul_nonneg (sub_nonneg.mpr ha') (sq_nonneg (F-U))]

theorem coupled {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω)
    {a F U V W : Ω → ℝ} {K inc B pass fail : ℝ}
    (a0 : ∀ x, 0 ≤ a x) (a1 : ∀ x, a x ≤ 1) (hk : 0 < K)
    (iu : Integrable (fun x => (F x-U x)^2) μ)
    (iv : Integrable (fun x => (F x-V x)^2) μ)
    (iw : Integrable (fun x => a x * (W x-U x)^2) μ)
    (ic : Integrable (fun x => (1-a x) * (U x * V x)) μ)
    (ip : Integrable (fun x => a x * (W x-F x)^2) μ)
    (ib : Integrable (fun x => (1-a x) * (F x)^2) μ)
    (hu : (∫ x, (F x-U x)^2 ∂μ) ≤ inc)
    (hv : (∫ x, (F x-V x)^2 ∂μ) ≤ inc)
    (change : (∫ x, a x * (W x-U x)^2 ∂μ) ≤ K*inc)
    (cross : K * (∫ x, (1-a x) * (U x * V x) ∂μ) ≤ B)
    (hg : pass ≤ 4 * ∫ x, a x * (W x-F x)^2 ∂μ)
    (hb : fail / 4 ≤ ∫ x, (1-a x) * (F x)^2 ∂μ) :
    pass + fail ≤ (16+8*K)*inc + 8*B/K := by
  refine maskBudget hk hg ?_ ?_ cross
  · have t : (∫ x, a x * (W x-F x)^2 ∂μ) ≤
        ∫ x, 2*(F x-U x)^2 + 2*(a x*(W x-U x)^2) ∂μ :=
      integral_mono ip ((iu.const_mul _).add (iw.const_mul _))
        fun x => acceptError (a0 x) (a1 x) _ _ _
    rw [integral_add (iu.const_mul _) (iw.const_mul _), integral_const_mul,
      integral_const_mul] at t
    linarith
  · have t : (∫ x, (1-a x) * (F x)^2 ∂μ) ≤
        ∫ x, (F x-U x)^2 + (F x-V x)^2 + 2*((1-a x)*(U x*V x)) ∂μ :=
      integral_mono ib ((iu.add iv).add (ic.const_mul _))
        fun x => rejection (a0 x) (a1 x) _ _ _
    have i : Integrable (fun x => (F x-U x)^2 + (F x-V x)^2) μ := iu.add iv
    rw [integral_add i (ic.const_mul _), integral_add iu iv, integral_const_mul] at t
    linarith

#print axioms rejection
#print axioms coupled
end
end Separation
