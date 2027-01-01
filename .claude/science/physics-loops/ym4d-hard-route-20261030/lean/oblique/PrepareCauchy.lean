import PrepareDifference

/-! The norm Cauchy property at all cutoffs is equivalent to the
vector Cauchy property on just the vacuum, for the local families
with the common polynomial estimate. -/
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

variable {N : VacuumNet T} (S : LocalFamily N E D)

def LocalFamily.OnVacuum : Prop :=
  ∀ i s, 0 < s → CauchySeq (fun n => E (low s) (S.op i n T.vacuum))

def LocalFamily.InNorm : Prop :=
  ∀ i v, 0 < v → CauchySeq (fun n => truncate E (S.op i n) v)

include hE in
theorem LocalFamily.cauchy (unique : T.UniqueVacuum) (vac : S.OnVacuum) : S.InNorm := by
  obtain ⟨C,c,p⟩ := pair_estimate hE S unique
  intro i v hv
  apply Metric.cauchySeq_iff.mpr
  intro ε he
  have w := weight_pos hv 0 (D+1)
  let V := ε/(2*C*weight (D+1) 0 v)
  have hp : 0 < V := by unfold V; positivity
  let s := 1 + 2*S.majorant / V
  have a := S.nonneg
  have hs : 0 < s := by unfold s; positivity
  have pay : 2*S.majorant ≤ V*s := by
    unfold s
    rw [mul_add,mul_div_cancel₀ _ hp.ne']
    linarith
  obtain ⟨M,l⟩ := eventually_atTop.1 (S.localize i (1/(2*s)) (by positivity))
  obtain ⟨K,k⟩ := Metric.cauchySeq_iff.mp (vac i s hs) V hp
  refine ⟨max M K,fun m hm n hn => ?_⟩
  have t := k m (by omega) n (by omega)
  rw [dist_eq_norm,← map_sub,← _root_.sub_apply] at t
  rw [dist_eq_norm,← truncate_sub]
  apply (p s V hs hp.le pay i m n (l _ (by omega)) (l _ (by omega)) t.le v hv).trans_lt
  have e : C * V * weight (D+1) 0 v = ε/2 := by unfold V; field_simp
  rw [e]
  linarith

omit [CompleteSpace H] in
theorem at_vector {A : ℕ → Op H} (t : Tendsto A atTop (𝓝 B)) (x : H) :
    Tendsto (fun n => A n x) atTop (𝓝 (B x)) :=
  ((ContinuousLinearMap.apply ℂ H x).continuous.tendsto _).comp t

include hE in
theorem LocalFamily.cauchy_iff (unique : T.UniqueVacuum) : S.InNorm ↔ S.OnVacuum := by
  refine ⟨fun h i v hv => ?_,S.cauchy hE unique⟩
  obtain ⟨B,a⟩ := cauchySeq_tendsto_of_complete (h i v hv)
  simpa only [truncate_apply,vacuum_low hE hv] using
    (at_vector a T.vacuum).cauchySeq

omit [CompleteSpace H] in
theorem matrix_of_norm {A : ℕ → Op H} (t : Tendsto A atTop (𝓝 B)) : MatrixLimit A B :=
  fun x y => (tendsto_const_nhds (x:=y)).inner (𝕜:=ℂ)
    (at_vector t x)

include hE in
theorem LocalFamily.full (unique : T.UniqueVacuum) (vac : S.OnVacuum) :
    ∃ F : Corners E, (∀ i v, 0 < v → Tendsto
      (fun n => truncate E (S.op i n) v) atTop (𝓝 (F.field v i))) ∧
      PolynomialBound F D ∧ LocalColumns T F D := by
  have b := S.cauchy hE unique vac
  obtain ⟨F,l⟩ := real_cuts hE S.op (fun i m => by
    obtain ⟨B,h⟩ := cauchySeq_tendsto_of_complete (b i (m+1) (by positivity))
    exact ⟨B,matrix_of_norm h⟩)
  let P := S.approx (φ:=id) strictMono_id (F:=F) (fun i v _ => l i v)
  refine ⟨F,fun i v hv => ?_,P.polynomial,P.columns hE⟩
  obtain ⟨B,h⟩ := cauchySeq_tendsto_of_complete (b i v hv)
  rw [(l i v).unique (matrix_of_norm h)]
  exact h

#print axioms LocalFamily.cauchy
#print axioms LocalFamily.cauchy_iff
#print axioms LocalFamily.full
end StressCharge.Preparation
