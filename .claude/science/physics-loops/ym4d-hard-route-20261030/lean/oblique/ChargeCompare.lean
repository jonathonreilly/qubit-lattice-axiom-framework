import ChargeSelect

/-! A version of AP.1 only for the individual time averages.
This comparison is an additional local hypothesis. No preparation
of point corners or uniformity across fields is built into it. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman.Pulse

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E} {A : Layer E}
  {u V : ℝ} {x : H} {j D : ℕ}

def LocalEstimate (T : HermitianScalarTheory H) (F : Corners E) (D : ℕ) (C : ℝ) :=
  ∀ u, 0 < u → ∀ (i : Fin 3) (x w z : H), InBand E u x →
    Output T (component F i) D u x w →
    Output T (component F i) D u T.vacuum z →
    SlowAt T w (chosenK D * u * ‖w‖) → ‖w‖ ≤ C * ‖z‖

variable {C M : ℝ} (p : PolynomialBound F D) (hC : 0 ≤ C)
  (loc : LocalEstimate T F D C)

include hE p hC loc in
theorem compare (j : ℕ) (hM : 0 ≤ M)
    (m : ∀ i v, 0 < v → ‖F.field v i T.vacuum‖ ≤ M * weight D j v) :
    strength F D j ≤ 8 * C * cost D * M := by
  have a := cost_pos D
  by_cases h : 0 < strength F D j
  · obtain ⟨u,i,x,w,hu,hx,o,l,r⟩ := select_output hE p h
    obtain ⟨z,f,b⟩ := vacuum_output (A := component F i) hE hu hM (m i)
    apply le_of_mul_le_mul_right _ (weight_pos hu j D)
    exact r.trans ((mul_le_mul_of_nonneg_left ((loc u hu i x w z hx o f l).trans
      (mul_le_mul_of_nonneg_left b hC)) (by norm_num : (0:ℝ) ≤ 8)).trans_eq (by ring))
  · exact (not_lt.mp h).trans (by positivity)

include hE p hC loc in
theorem prepared : Prepared T F D ((8 * C * cost D)^2) := by
  intro j M hM m v hv
  have b : ∀ i v, 0 < v → ‖F.field v i T.vacuum‖ ≤ Real.sqrt M * weight D j v := by
    intro i a ha
    have := weight_pos ha j D
    apply (sq_le_sq₀ (norm_nonneg _) (by positivity)).mp
    rw [mul_pow,Real.sq_sqrt hM,weight,← pow_mul,mul_comm D 2]
    exact m i a ha
  have q : F.N v ≤ 8 * C * cost D * Real.sqrt M * weight D j v :=
    ((all_scales p j).2 v hv).trans (mul_le_mul_of_nonneg_right
      (compare hE p hC loc j (Real.sqrt_nonneg M) b) (weight_pos hv j D).le)
  apply (pow_le_pow_left₀ (norm_nonneg _) q 2).trans_eq
  rw [mul_pow,mul_pow (8*C*cost D),Real.sq_sqrt hM,weight,← pow_mul,mul_comm D 2]

#print axioms compare
#print axioms prepared
end StressCharge.Wightman.Pulse
