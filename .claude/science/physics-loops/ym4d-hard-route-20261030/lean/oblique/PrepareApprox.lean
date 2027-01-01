import PrepareError
import PrepareSpan

/-! Lift uniform scalar approximation on the half-line to vector
approximation valid for all the rescaled rays at once. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

def remainder (d : RealVec4) (t : ℝ) (a : Short → ℂ) (s : Finset Short) (p : RealVec4) :=
  minkowskiPhase (t • d) p - ∑ i ∈ s, a i * minkowskiPhase (i.val • d) p

include hE in
theorem remainder_calc (d : RealVec4) (t : ℝ) (a : Short → ℂ) (s : Finset Short) (x : H) :
    IsBddMeasurableFun (remainder d t a s) ∧
    pvmIntegral E (remainder d t a s) x =
      ray T d t x - ∑ i ∈ s, a i • ray T d i.val x := by
  classical
  have e (r : ℝ) : pvmIntegral E (minkowskiPhase (r • d)) = ray T d r :=
    (eq_of_hasWeakIntegrals (hE.translation_eq (r • d))
      (hasWeakIntegrals_pvmIntegral hE.isPVM facts calcFacts weakFacts
        (phase_bound (r • d)))).symm
  induction s using Finset.induction_on with
  | empty =>
    have z : remainder d t a ∅ = minkowskiPhase (t • d) := by funext p; simp [remainder]
    rw [z,e,Finset.sum_empty,sub_zero]
    exact ⟨phase_bound _,rfl⟩
  | @insert i s hi ih =>
    have k : remainder d t a (insert i s) = fun p =>
        1 * remainder d t a s p + (-a i) * minkowskiPhase (i.val • d) p := by
      funext p
      simp only [remainder,Finset.sum_insert hi,one_mul,neg_mul]
      abel
    have b := phase_bound (i.val • d)
    rw [k]
    refine ⟨?_,?_⟩
    · obtain ⟨m,M,h⟩ := ih.1
      refine ⟨(measurable_const.mul m).add (measurable_const.mul b.1), M+‖a i‖,fun p => ?_⟩
      refine (norm_add_le _ _).trans ?_
      rw [one_mul,norm_mul,norm_neg,phase_real,Complex.norm_exp_ofReal_mul_I,mul_one]
      exact add_le_add_left (h p) _
    · rw [pvmIntegral_linear_comb hE.isPVM facts calcFacts weakFacts _ _ ih.1 b,e,
        one_smul,neg_smul,_root_.add_apply,ih.2,Finset.sum_insert hi]
      simp only [_root_.neg_apply,_root_.smul_apply]
      abel

def GoodRay (u : ℝ) (d : RealVec4) : Prop :=
  ∀ p ∈ closedFutureCone, 0 ≤ freq d p ∧ u * freq d p ≤ 2 * p 0

include hE in
theorem ray_approx (K t : ℝ) {δ : ℝ} (hd : 0 < δ) :
    ∃ (s : Finset Short) (a : Short → ℂ), ∀ (u : ℝ), 0 < u → ∀ (d : RealVec4), GoodRay u d →
    ∀ v : H, ‖v‖ = 1 → Pulse.SlowAt T v (K*u) →
      ‖ray T d t v - ∑ i ∈ s, a i • ray T d i.val v‖ ≤ δ := by
  let ε := δ / Real.sqrt (2 + 8*K^2)
  have r : 0 < Real.sqrt (2 + 8*K^2) := by positivity
  have he : 0 < ε := div_pos hd r
  obtain ⟨s,a,h⟩ := approximate t he
  refine ⟨s,a,fun u hu d b v hv slow => ?_⟩
  obtain ⟨m,e⟩ := remainder_calc hE d t a s v
  rw [← e]
  refine (multiplier_error hE hv hu slow he m ?_).trans_eq (div_mul_cancel₀ _ r.ne')
  intro p hp
  obtain ⟨w,l⟩ := b p hp
  have q (y : ℝ) : minkowskiPhase (y • d) p = osc y (freq d p) := by
    rw [phase_ray,osc,Complex.ofReal_mul,mul_assoc]
  simp only [remainder,q]
  refine (mul_le_mul_of_nonneg_left (h _ w) hu.le).trans ?_
  linarith [mul_le_mul_of_nonneg_left l he.le]

#print axioms remainder_calc
#print axioms ray_approx
end StressCharge.Preparation
