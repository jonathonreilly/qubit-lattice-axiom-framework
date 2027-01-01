import PrepareLocalJet
import PrepareExhaust

/-! A shrinking family of bounded local observables. At fixed energy
we ask only for convergence of matrix elements. There is no assumption
on the speed of convergence or on the uncompressed norms as n grows. -/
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

open ContinuousLinearMap

structure Approximation (N : VacuumNet T) (F : Corners E) (D : ℕ) where
  op : Fin 3 → ℕ → Op H
  herm : ∀ i n, Herm (op i n)
  localize : ∀ i r, 0 < r → ∀ᶠ n in atTop, op i n ∈ N.ball r
  majorant : ℝ
  nonneg : 0 ≤ majorant
  bound : ∀ i n v, 0 < v → ‖truncate E (op i n) v‖ ≤ majorant * weight D 0 v
  converges : ∀ i v, 0 < v → MatrixLimit (fun n => truncate E (op i n) v) (F.field v i)

variable {N : VacuumNet T} (P : Approximation N F D)

theorem WeakLimit.map {f : ℕ → H} (k : WeakLimit f w) (A : Op H) : WeakLimit (fun n => A (f n)) (A w) := by
  intro y
  simp only [← adjoint_inner_left]
  exact k _

omit [CompleteSpace H] in
theorem WeakLimit.reversed {f : ℕ → H} (k : WeakLimit f w) (y : H) :
    Tendsto (fun n => ⟪f n,y⟫_ℂ) atTop (𝓝 ⟪w,y⟫_ℂ) := by
  have e (x y : H) : star ⟪x,y⟫_ℂ = ⟪y,x⟫_ℂ := inner_conj_symm _ _
  simpa only [Function.comp_def,e] using
    (continuous_star.tendsto _).comp (k y)

include P in
theorem Approximation.polynomial : PolynomialBound F D := by
  refine ⟨P.majorant,P.nonneg,fun v hv => ?_⟩
  apply (pi_norm_le_iff_of_nonneg (mul_nonneg P.nonneg (weight_pos hv _ _).le)).mpr
  intro i
  refine inner_bound _ (mul_nonneg P.nonneg (weight_pos hv _ _).le) ?_
  intro x y
  apply le_of_tendsto (P.converges i v hv y x).norm
  filter_upwards with n
  exact (norm_inner_le_norm x _).trans ((mul_le_mul_of_nonneg_left
    (((truncate E (P.op i n) v).le_opNorm y).trans
      (mul_le_mul_of_nonneg_right (P.bound i n v hv) (norm_nonneg _)))
        (norm_nonneg x)).trans_eq (by ring))

def Approximation.pulse (i : Fin 3) (u : ℝ) (n : ℕ) :=
  jet T (spanTime D u) (P.op i n) (count D) 0

include hE in
theorem Approximation.pulse_limit (i : Fin 3) (hu : 0 < u)
    (hx : InBand E u x) (out : Output T (component F i) D u x w) :
    WeakLimit (fun n => P.pulse i u n x) w :=
  weak_output hE (A:=P.op i) (P.bound i) (P.converges i) hu P.nonneg hx out

include hE P in
theorem Approximation.columns : LocalColumns T F D := by
  intro u hu i x w z hx o t
  refine ⟨N.room hu,fun a ha C c => ?_⟩
  have f := P.pulse_limit hE i hu hx o
  have g := P.pulse_limit hE i hu ⟨vacuum_low hE hu,T.norm_vacuum.le⟩ t
  apply tendsto_nhds_unique_of_eventuallyEq
    (((f.map (act T a)).map C).reversed T.vacuum) ((g.map (act T a)) (C (act T a x)))
  filter_upwards [P.localize i (1/(2*u)) (by positivity)] with n hn
  have m : Herm (P.pulse i u n) := jet_herm T (span_pos hu D) (P.herm i n) (count D)
  have k := congrArg (fun Q : Op H => Q (act T a x)) (pulse_inside N hu hn D a ha C c).eq
  change move T a (P.pulse i u n) (C (act T a x)) =
    C (move T a (P.pulse i u n) (act T a x)) at k
  rw [move_apply,move_apply,← act_add,neg_add_cancel,act_zero] at k
  change ⟪C (act T a (P.pulse i u n x)),T.vacuum⟫_ℂ =
    ⟪C (act T a x),act T a (P.pulse i u n T.vacuum)⟫_ℂ
  rw [← k,act_dual,act_vac,m,act_dual T (-a),neg_neg]

#print axioms WeakLimit.map
#print axioms WeakLimit.reversed
#print axioms Approximation.polynomial
#print axioms Approximation.pulse_limit
#print axioms Approximation.columns
end StressCharge.Preparation
