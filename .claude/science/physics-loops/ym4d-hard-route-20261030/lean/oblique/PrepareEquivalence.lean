import PrepareSignal

/-! The mixed vacuum test is also necessary for operator norm
convergence of all compressions under the same local bounds.
Any one fixed positive time may be used. -/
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

variable {N : VacuumNet T} (S : ShortDistance hE N D) {t : ℝ}

theorem heat_sub (ht : 0 < t) (x y : H) :
    heat hE (x-y) t ≤ 2 * (heat hE x t + heat hE y t) := by
  let U := pvmIntegral E (hyper (t/2) Complex.I)
  have e (v : H) : heat hE v t = ‖U v‖ ^ 2 := by
    have b := hyper_bdd (show 0 ≤ t/2 by positivity) (show 0 ≤ Complex.I.im by simp)
    unfold U
    rw [norm_pvmIntegral_apply_sq hE.isPVM facts calcFacts weakFacts b,heat]
    apply integral_congr_ae
    filter_upwards with p
    rw [(at_i _ _).1,Complex.norm_real,kernel,kernel,Real.norm_of_nonneg (Real.exp_pos _).le,
      sq,← Real.exp_add]
    ring_nf
  rw [e,e,e,map_sub]
  have a := pow_le_pow_left₀ (norm_nonneg _) (norm_sub_le (U x) (U y)) 2
  linarith only [a,sq_nonneg (‖U x‖ - ‖U y‖)]

variable {hE}
theorem ShortDistance.mixed_of_converges (k : S.Converges F) (ht : 0 < t) :
    S.Mixed t := by
  intro i ε he
  obtain ⟨M,b⟩ := S.common (half_pos ht) i
  have e := half_pos he
  have z : Tendsto (fun v => Real.exp (-(t/2)*v) * (4*M)) atTop (𝓝 0) := by
    have h : Tendsto (fun v : ℝ => -(t/2*v)) atTop atBot :=
      tendsto_neg_atTop_atBot.comp (tendsto_id.const_mul_atTop (half_pos ht))
    simpa only [Function.comp_def,neg_mul,zero_mul] using
      (Real.tendsto_exp_atBot.comp h).mul_const (4*M)
  obtain ⟨v,hv,r⟩ := ((eventually_gt_atTop (0:ℝ)).and (z.eventually (gt_mem_nhds e))).exists
  have a := at_vector (k i v hv) T.vacuum
  simp only [truncate_apply,vacuum_low hE hv] at a
  obtain ⟨K,h⟩ := Metric.cauchySeq_iff.mp a.cauchySeq (Real.sqrt (ε/2)) (by positivity)
  refine ⟨K,fun n hn m hm => ?_⟩
  let x := S.op i n T.vacuum
  let y := S.op i m T.vacuum
  have q : heat hE (x-y) (t/2) ≤ 4*M := by
    apply (heat_sub hE (half_pos ht) x y).trans
    unfold x y
    linarith only [b n,b m]
  have l := h n hn m hm
  rw [dist_eq_norm,← map_sub] at l
  have j := pow_lt_pow_left₀ l (norm_nonneg _) (by decide : 2 ≠ 0)
  rw [Real.sq_sqrt e.le] at j
  apply (tail_heat hE ht (x-y) v).trans_lt
  exact (add_lt_add ((trivial_heat hE ht _).trans_lt j)
    ((mul_le_mul_of_nonneg_left q (Real.exp_pos _).le).trans_lt r)).trans_eq (add_halves ε)

theorem ShortDistance.equivalence (unique : T.UniqueVacuum) (ht : 0 < t) :
    S.Mixed t ↔ ∃ F : Corners E, S.Converges F := by
  constructor
  · intro h
    obtain ⟨F,k,_⟩ := S.limit unique ht h
    exact ⟨F,k⟩
  rintro ⟨F,k⟩
  exact S.mixed_of_converges k ht

#print axioms heat_sub
#print axioms ShortDistance.mixed_of_converges
#print axioms ShortDistance.equivalence
end StressCharge.Preparation
