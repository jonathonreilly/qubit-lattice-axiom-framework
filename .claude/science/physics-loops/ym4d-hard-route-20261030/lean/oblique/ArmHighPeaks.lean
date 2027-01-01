import ArmQuadratic

/-! A nontrivial translation response forces the operator norm
to reach a fixed fraction of v⁵ at arbitrarily high energies. -/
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

variable (hC : 0 < C) (turn : Turns T F D C)

include hC in
theorem coefficient_pos : 0 < coefficient C := by unfold coefficient; positivity

include hE hC turn in
theorem zero_tail (ha : 0 < a) (hc : 0 < c) (small : coefficient C*c ≤ 1/2)
    (high : ∀ v, a ≤ v → F.N v ≤ c*v^5) : F.N a = 0 := by
  have dec (n : ℕ) : ∀ v, a ≤ v → F.N v ≤ (c/R n)*v^5 := by
    induction n with
    | zero => simpa [R] using high
    | succ n ih =>
      intro v hv
      have t := ha.trans_le hv
      refine (quadratic hE t (fun u h => ih u (hv.trans h)) hC.le turn).trans ?_
      have m := mul_le_mul_of_nonneg_left (div_le_self hc.le (R_ge_one n))
        (coefficient_pos hC).le
      apply mul_le_mul_of_nonneg_right _ (by positivity)
      rw [sq,← mul_assoc]
      exact (mul_le_mul_of_nonneg_right (m.trans small)
        (div_pos hc (R_pos n)).le).trans_eq (by rw [R_succ]; ring)
  apply le_antisymm _ (norm_nonneg _)
  by_contra! u
  obtain ⟨n,w⟩ := pow_unbounded_of_one_lt (c*a^5/F.N a) (by norm_num : (1:ℝ)<2)
  change _ < R n at w
  have d := dec n a le_rfl
  rw [div_mul_eq_mul_div,le_div_iff₀ (R_pos n)] at d
  change 0 < F.N a at u
  rw [div_lt_iff₀ u,mul_comm (R n)] at w
  exact w.not_ge d

variable {hE} {N : VacuumNet T} {S : ShortDistance hE N D}
  (k : S.Averaged F) (x : S.Translations) (unique : T.UniqueVacuum) (beyond : Beyond T)
  (rot : S.Turn C)

include k x unique beyond hC rot in
theorem peaks (p : PolynomialBound F D) (i : Isotropic T F) :
    ∃ c : ℝ, 0 < c ∧ ∃ᶠ v in atTop, c*v^5 < F.N v := by
  have g := coefficient_pos hC
  let c := 1/2/coefficient C
  have h : 0 < c := by unfold c; positivity
  refine ⟨c,h,?_⟩
  by_contra z
  have t : ∀ᶠ v in atTop, F.N v ≤ c*v^5 := by simpa [Filter.Frequently] using z
  let A := sampledAxis k x (thermal hE p i) unique beyond
  obtain ⟨e,he,u⟩ := A.excited
  obtain ⟨a₀,w⟩ := eventually_atTop.1 t
  obtain ⟨a,la,hv⟩ := ((eventually_ge_atTop a₀).and (eventually_gt_atTop (2*e))).exists
  have ha : 0 < a := by linarith
  have d := zero_tail hE hC (k.turns rot) ha h
    (by unfold c; rw [mul_div_cancel₀ _ g.ne']) (fun v hv => w v (la.trans hv))
  exact (show e < a/2 by linarith).not_ge (A.threshold a ha d e he u)

#print axioms zero_tail
#print axioms peaks
end StressCharge.Preparation.Reserve
