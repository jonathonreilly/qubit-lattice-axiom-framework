import PrepareLift

/-! Control the whole operator by the vacuum heat at short times
and one norm estimate at the localization scale. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open StressCharge.Wightman.Pulse
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E}
  {u V r : ℝ} {D : ℕ} {x w : H} {B : Op H}

variable (N : VacuumNet T)

theorem scale_of_local {s : ℝ} (hs : 0 < s) (hv : 0 ≤ V)
    (a : B ∈ N.ball (1/(2*s))) (b : ‖B‖ ≤ V * weight D 0 s) :
    ScaleBound N D V B := by
  intro u hu
  rcases le_total u s with z|z
  · apply Or.inl
    have e : 1/(2*s) ≤ 1/(2*u) := by gcongr
    simpa only [move_zero] using N.extend _ (1/(2*u)) (by positivity : 0 < 1/(2*s)) 0
      (fun j => by simpa using e) B a
  apply Or.inr
  apply b.trans
  apply mul_le_mul_of_nonneg_left _ hv
  simp only [weight,R,pow_zero,one_mul]
  gcongr

theorem heat_control (hp : 0 ≤ V)
    (b : ∀ v, 1 ≤ v → heat hE (B T.vacuum) (1/v) ≤ V * v^(2*D))
    (v : ℝ) (hv : 0 < v) :
    ‖E (low v) (B T.vacuum)‖ ≤ Real.sqrt (Real.exp 1 * V) * weight D 0 v := by
  have g := weight_pos hv 0 D
  apply (sq_le_sq₀ (norm_nonneg _) (by positivity)).mp
  rw [mul_pow,Real.sq_sqrt (by positivity),weight,R,pow_zero,one_mul,
    ← pow_mul,Nat.mul_comm D 2,mul_assoc]
  refine (cut_heat hE _ hv).trans (mul_le_mul_of_nonneg_left ?_ (Real.exp_pos _).le)
  have t : 1/(1+v) ≤ 1/v := by gcongr; linarith
  exact (cooler hE _ (by positivity) t).trans (b _ (by linarith))

/-- The radius and the heat are measured in the continuum net.
A derivation of such data from a regulator remains necessary. -/
structure ShortDistance (hE : T.IsEnergyMomentumMeasure E) (N : VacuumNet T) (D : ℕ) where
  op : Fin 3 → ℕ → Op H
  herm : ∀ i n, Herm (op i n)
  scale : ℕ → ℝ
  pos : ∀ n, 0 < scale n
  grows : Tendsto scale atTop atTop
  localized : ∀ i n, op i n ∈ N.ball (1/(2*scale n))
  C : ℝ
  nonneg : 0 ≤ C
  price : ∀ i n, ‖op i n‖ ≤ C * weight D 0 (scale n)
  two : ∀ i n v, 1 ≤ v → heat hE (op i n T.vacuum) (1/v) ≤ C * v^(2*D)

variable {N} (S : ShortDistance hE N D)

theorem ShortDistance.family (unique : T.UniqueVacuum) :
    ∃ P : LocalFamily N E D, P.op = S.op := by
  obtain ⟨C,hC,a⟩ := lift_vacuum hE N unique D
  let V := max S.C (Real.sqrt (Real.exp 1 * S.C))
  have z : S.C ≤ V := le_max_left _ _
  have hz := S.nonneg.trans z
  refine ⟨⟨S.op,S.herm,?_,C*V,mul_nonneg hC.le hz,?_⟩,rfl⟩
  · intro i r hr
    filter_upwards [S.grows.eventually (eventually_ge_atTop (1/r))] with n hn
    have h := S.pos n
    have g : 1/(2*S.scale n) ≤ r := by
      rw [div_le_iff₀ (by positivity)]
      linarith [(div_le_iff₀ hr).mp hn]
    simpa only [move_zero] using N.extend _ r (by positivity : 0 < 1/(2*S.scale n)) 0
      (fun j => by simpa using g) _ (S.localized i n)
  intro i n
  apply a V hz _ (S.herm i n)
  · apply scale_of_local N (S.pos n) hz (S.localized i n)
    exact (S.price i n).trans (mul_le_mul_of_nonneg_right z (weight_pos (S.pos n) _ _).le)
  intro v hv
  exact (heat_control hE (B:=S.op i n) S.nonneg (S.two i n) v hv).trans
    (mul_le_mul_of_nonneg_right (le_max_right _ _) (weight_pos hv _ _).le)

#print axioms scale_of_local
#print axioms heat_control
#print axioms ShortDistance.family
end StressCharge.Preparation
