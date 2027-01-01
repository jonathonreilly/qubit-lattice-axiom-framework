import ArmHighPeaks

/-! A fifth-power lower bound excludes every smaller polynomial
degree. This uses the high-energy end of the rotation identity. -/
noncomputable section
open Filter Topology MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation.Reserve
open StressCharge.Wightman
local notation "cut" => StressCharge.band

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E} {D P j : ℕ} {C V : ℝ}

open StressCharge.Wightman.Pulse
variable {a b c : ℝ}

omit [CompleteSpace H] in
theorem min_degree (p : PolynomialBound F D)
    (pk : ∃ c : ℝ, 0 < c ∧ ∃ᶠ v in atTop, c*v^5 < F.N v) : 5 ≤ D := by
  obtain ⟨V,hV,env⟩ := p
  obtain ⟨c,hc,h⟩ := pk
  by_contra! z
  obtain ⟨v,u,hv,m⟩ := (h.and_eventually ((eventually_ge_atTop 1).and
    (eventually_ge_atTop (V*2^D/c)))).exists
  have t : 0 < v := zero_lt_one.trans_le hv
  have q : (1+R 0*v)^D ≤ 2^D*v^4 := by
    have l : 1 + R 0*v ≤ 2*v := by rw [show R 0 = 1 by rfl]; linarith
    have r := R_pos 0
    apply (pow_le_pow_left₀ (by positivity) l D).trans
    rw [mul_pow]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hv (by omega)) (by positivity)
  apply u.not_ge
  apply (env _ t).trans
  apply (mul_le_mul_of_nonneg_left q hV).trans
  rw [← mul_assoc]
  exact (mul_le_mul_of_nonneg_right ((div_le_iff₀ hc).mp m)
    (pow_pos t 4).le).trans_eq (by ring)

variable {hE} {N : VacuumNet T} (S : ShortDistance hE N D)
  (unique : T.UniqueVacuum) (beyond : Beyond T) (symm : S.Symmetric)
  (t : S.Translations) (hc : 0 < C) (rot : S.Turn C)
  {f : ℝ → ℝ} (h : UpperHeat hE (S.op 0) f)

include unique beyond symm t hc rot h in
theorem degree_floor : 5 ≤ D := by
  obtain ⟨F,k,p,i,_,_⟩ := S.averaged unique symm h
  exact min_degree p (peaks hc k t unique beyond rot p i)

#print axioms min_degree
#print axioms degree_floor
end StressCharge.Preparation.Reserve
