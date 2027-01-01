import ArmTailVacuum

/-! The vacuum is forced to see the fifth power at arbitrarily
high cutoffs. No rate in the cutoff selection is asserted. -/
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

variable {hE} {N : VacuumNet T} (S : ShortDistance hE N D)
  (unique : T.UniqueVacuum) (beyond : Beyond T) (symm : S.Symmetric)
  (t : S.Translations) (hc : 0 < C) (rot : S.Turn C)
  {f : ℝ → ℝ} (h : UpperHeat hE (S.op 0) f)

include unique beyond symm t hc rot h in
theorem vacuum_peaks :
    ∃ (F : Corners E) (Q : Thermal hE F), (∀ t, 0 < t → t^2 * Q.Q t ≤ f t) ∧
      ∃ d : ℝ, 0 < d ∧ ∃ᶠ v in atTop, ∃ i, d*v^5 < ‖F.field v i T.vacuum‖ := by
  obtain ⟨F,k,p,i,l,y⟩ := S.averaged unique symm h
  obtain ⟨K,hK,g⟩ := estimate hE unique l
  have pk := peaks hc k t unique beyond rot p i
  have hd := min_degree p pk
  obtain ⟨c,hc,w⟩ := pk
  have := cost_pos D
  let d := c / (8*K*cost D*2^D)
  have e : 0 < d := by unfold d; positivity
  refine ⟨F,thermal hE p i,y,d,e,?_⟩
  by_contra a
  have q : ∀ᶠ v in atTop, ∀ i, ‖F.field v i T.vacuum‖ ≤ d*v^5 := by
    simpa [Filter.Frequently] using a
  obtain ⟨a₀,s⟩ := eventually_atTop.1 q
  obtain ⟨u,z,r,m⟩ := (w.and_eventually
    ((eventually_ge_atTop 1).and (eventually_ge_atTop a₀))).exists
  apply z.not_ge
  apply (fifth hE p hK g r hd e.le (fun i v hv => s v (m.trans hv) i)).trans
  unfold d
  rw [mul_div_cancel₀ _ (by positivity)]

include unique beyond symm t hc rot h in
theorem high_heat :
    ∃ c : ℝ, 0 < c ∧ ∃ᶠ v in atTop, c*v^8 < f (1/v) := by
  obtain ⟨F,Q,g,d,z,w⟩ := vacuum_peaks S unique beyond symm t hc rot h
  refine ⟨d^2 / Real.exp 1,by positivity,?_⟩
  refine (w.and_eventually (eventually_gt_atTop 0)).mono fun v y => ?_
  obtain ⟨⟨i,l⟩,hv⟩ := y
  have a := (sq_lt_sq₀ (by positivity) (norm_nonneg _)).mpr l
  have m := a.trans_le (Q.vacuum i hv)
  apply lt_of_lt_of_le _ (g (1/v) (by positivity))
  rw [mul_comm (Real.exp 1)] at m
  rw [div_mul_eq_mul_div,div_lt_iff₀ (Real.exp_pos 1)]
  field_simp
  rw [mul_pow,← pow_mul] at m
  exact m

#print axioms vacuum_peaks
#print axioms high_heat
end StressCharge.Preparation.Reserve
