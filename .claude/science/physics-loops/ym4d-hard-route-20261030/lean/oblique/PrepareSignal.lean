import PrepareLimit

/-! The heat read from the limiting field equals the limit of the
uncut vacuum readings. The order of the two limits is justified
by a tail estimate uniform in the approximation index. -/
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

variable {hE}
variable {N : VacuumNet T} (S : ShortDistance hE N D) {t : ℝ}

theorem ShortDistance.common (ht : 0 < t) (i : Fin 3) :
    ∃ M : ℝ, ∀ n, heat hE (S.op i n T.vacuum) t ≤ M := by
  have a : 1 ≤ 1+1/t := le_add_of_nonneg_right (by positivity)
  have e : 1/(1+1/t) ≤ t := by
    rw [div_le_iff₀ (by positivity),mul_add,mul_one,mul_one_div_cancel ht.ne']
    linarith
  exact ⟨_,fun n => (cooler hE _ (by positivity) e).trans (S.two i n _ a)⟩

theorem ShortDistance.heat_at_cut (k : S.Converges F) (i : Fin 3)
    (ht : 0 < t) (v : ℝ) (hv : 0 < v) :
    Tendsto (fun n => heat hE (E (low v) (S.op i n T.vacuum)) t) atTop
      (𝓝 (readHeat hE F i t v)) := by
  have h := at_vector (k i v hv) T.vacuum
  simp only [truncate_apply,vacuum_low hE hv] at h
  exact ((continuous_heat hE ht).tendsto _).comp h

theorem ShortDistance.signal (k : S.Converges F) (p : PolynomialBound F D) (ht : 0 < t) :
    Tendsto (fun n => heat hE (S.op 0 n T.vacuum) t) atTop (𝓝 (Pulse.value hE F t)) := by
  obtain ⟨M,b⟩ := S.common (half_pos ht) 0
  have z : Tendsto (fun v => Real.exp (-(t/2)*v) * M) atTop (𝓝 0) := by
    have e : Tendsto (fun v : ℝ => -(t/2*v)) atTop atBot :=
      tendsto_neg_atTop_atBot.comp (tendsto_id.const_mul_atTop (half_pos ht))
    simpa only [Function.comp_def,neg_mul,zero_mul] using
      (Real.tendsto_exp_atBot.comp e).mul_const M
  apply Metric.tendsto_nhds.mpr
  intro ε he
  have h : 0 < ε/3 := by positivity
  obtain ⟨v,hv,g,l⟩ := ((eventually_gt_atTop (0:ℝ)).and
    ((z.eventually (gt_mem_nhds h)).and (Metric.tendsto_nhds.mp
      (heat_limit hE p ht) (ε/3) h))).exists
  filter_upwards [Metric.tendsto_nhds.mp (S.heat_at_cut k 0 ht v hv) (ε/3) h] with n hn
  have a := (tail_heat hE ht (S.op 0 n T.vacuum) v).trans
    (add_le_add (le_refl _) (mul_le_mul_of_nonneg_left (b n) (Real.exp_pos _).le))
  have c := (heat_diff hE ht (S.op 0 n T.vacuum) v).1
  rw [Real.dist_eq,abs_lt] at l hn ⊢
  constructor <;> linarith only [a,c,g,l.1,l.2,hn.1,hn.2,he]

#print axioms ShortDistance.common
#print axioms ShortDistance.heat_at_cut
#print axioms ShortDistance.signal
end StressCharge.Preparation
