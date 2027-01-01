import ArmTailSelect

/-! Compare the weighted operator norm at a to the vacuum
columns on [a,∞). The comparison constant is independent of a. -/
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

variable (ha : 0 < a) (p : PolynomialBound F D) (hc : 0 < C)
  (loc : LocalEstimate T F D C)

include hE ha p hc loc in
theorem high_comparison (hV : 0 ≤ V)
    (vac : ∀ i v, a ≤ v → ‖F.field v i T.vacuum‖ ≤ V * weight D 0 v) :
    F.N a ≤ 8 * C * cost D * V * weight D 0 a := by
  have d := weight_pos ha 0 D
  have m := cost_pos D
  by_cases live : 0 < F.N a
  · obtain ⟨u,i,x,w,t,hx,o,s,h⟩ := tail_output hE ha p live
    have hu := ha.trans_le t
    obtain ⟨W,e⟩ := all_components p i
    obtain ⟨z,f,b⟩ := vacuum_high hE hu hV (j:=0) e (fun v hv => vac i v (t.trans hv))
    have q := (loc u hu i x w z hx o f s).trans (mul_le_mul_of_nonneg_left b hc.le)
    apply le_of_mul_le_mul_right _ (weight_pos hu 0 D)
    refine h.trans ?_
    exact (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left q
      (by norm_num : (0:ℝ) ≤ 8)) d.le).trans_eq (by ring)
  exact (not_lt.mp live).trans (by positivity)

theorem scale_power (ha : 1 ≤ a) (hd : 5 ≤ D) :
    weight D 0 a ≤ 2^D * (a^5 * a^(D-5)) := by
  rw [← pow_add,Nat.add_sub_of_le hd,← mul_pow,weight,show R 0 = 1 by rfl]
  exact pow_le_pow_left₀ (by linarith) (by linarith) D

include hE p hc loc in
theorem fifth (ha : 1 ≤ a) (hd : 5 ≤ D) (hV : 0 ≤ V)
    (vac : ∀ i v, a ≤ v → ‖F.field v i T.vacuum‖ ≤ V * v^5) :
    F.N a ≤ (8*C*cost D*2^D) * V * a^5 := by
  have t := zero_lt_one.trans_le ha
  have r := pow_pos t (D-5)
  have f (i : Fin 3) (v : ℝ) (hv : a ≤ v) :
      ‖F.field v i T.vacuum‖ ≤ V / a^(D-5) * weight D 0 v := by
    have u := t.trans_le hv
    refine (vac i v hv).trans ?_
    rw [div_mul_eq_mul_div,le_div_iff₀ r,mul_assoc]
    apply mul_le_mul_of_nonneg_left _ hV
    refine (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ t.le hv (D-5))
      (pow_pos u 5).le).trans ?_
    rw [← pow_add,Nat.add_sub_of_le hd,weight,show R 0 = 1 by rfl,one_mul]
    exact pow_le_pow_left₀ u.le (le_add_of_nonneg_left zero_le_one) _
  apply (high_comparison hE t p hc loc (div_nonneg hV r.le) f).trans
  have := cost_pos D
  exact (mul_le_mul_of_nonneg_left (scale_power ha hd) (by positivity)).trans_eq
    (by field_simp)

#print axioms high_comparison
#print axioms scale_power
#print axioms fifth
end StressCharge.Preparation.Reserve
