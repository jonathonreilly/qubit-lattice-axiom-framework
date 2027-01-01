import ChargeDamp

/-! The iterated filters are contractions. Their difference from the
identity costs at most one half on a low enough energy subspace. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

variable {a b t c : ℝ} {x y : H} {g : RealVec4 → ℂ}

include hE in
theorem kernel_bound (hg : IsBddMeasurableFun g) (hc : 0 ≤ c)
    (h : ∀ᵐ p ∂diagPos hE.isPVM x, ‖g p‖ ≤ c) :
    ‖pvmIntegral E g x‖ ≤ c * ‖x‖ := by
  have := isFiniteMeasure_diagPos hE.isPVM facts x
  apply (sq_le_sq₀ (norm_nonneg _) (by positivity)).mp
  rw [norm_pvmIntegral_apply_sq hE.isPVM facts calcFacts weakFacts hg,
    mul_pow,← mass hE]
  refine (le_abs_self _).trans ?_
  rw [← Real.norm_eq_abs]
  apply norm_integral_le_of_norm_le_const
  filter_upwards [h] with p hp
  rw [Real.norm_of_nonneg (sq_nonneg _)]
  exact pow_le_pow_left₀ (norm_nonneg _) hp _

include hE in
theorem contract_test (ht : 0 < t) (j : ℕ) (x : H) :
    ‖pvmIntegral E (test t j) x‖ ≤ ‖x‖ := by
  simpa only [one_mul] using kernel_bound hE (x := x) (test_bound ht j) zero_le_one
    (Eventually.of_forall (test_one ht j))

include hE in
theorem retained (ht : 0 < t) (h : t*b ≤ 1/2) (j : ℕ) (hx : E (low b) x = x) :
    ‖x - pvmIntegral E (test t j) x‖ ≤ 1/2 * ‖x‖ := by
  have one : IsBddMeasurableFun (fun _ => 1) :=
    ⟨measurable_const,1,fun _ => by simp⟩
  have g : IsBddMeasurableFun (fun p => 1 - test t j p) := by
    refine ⟨measurable_const.sub (test_meas _ _),2,fun p => (norm_sub_le _ _).trans ?_⟩
    rw [norm_one]
    linarith [test_one ht j p]
  have m : ∀ᵐ p ∂diagPos hE.isPVM x, ‖1 - test t j p‖ ≤ 1/2 := by
    filter_upwards [on_support hE hx] with p hp
    rw [test,← Complex.ofReal_one,← Complex.ofReal_sub,Complex.norm_real,
      Real.norm_of_nonneg (sub_nonneg.mpr (test_range ht j p).2)]
    linarith [test_low ht h j hp]
  have l := kernel_bound hE g (by norm_num : (0:ℝ) ≤ 1/2) m
  have a := pvmIntegral_linear_comb hE.isPVM facts calcFacts weakFacts 1 (-1) one (test_bound ht j)
  rw [(pvmIntegralRules_holds hE.isPVM facts calcFacts weakFacts).2.2.2] at a
  simp only [neg_one_mul,mul_one,← sub_eq_add_neg,one_smul,neg_smul] at a
  rw [a,_root_.sub_apply,ComplexHilbert.idOp,ContinuousLinearMap.id_apply] at l
  exact l

include hE in
theorem keeps_low (ht : 0 < t) (j : ℕ) (hx : E (low b) x = x) :
    E (low b) (pvmIntegral E (test t j) x) = pvmIntegral E (test t j) x := by
  have k := (pvmIntegralRules_holds hE.isPVM facts calcFacts weakFacts).1
  have r := k _ _ (test_bound ht j) (mark_bound (low b))
  have s := k _ _ (mark_bound (low b)) (test_bound ht j)
  simp only [mul_comm (test t j _)] at r
  have z := r.symm.trans s
  unfold mark at z
  rw [pvmIntegral_indicator_one hE.isPVM facts weakFacts (low b)] at z
  have v := congrArg (fun A : BddOp H => A x) z
  change pvmIntegral E (test t j) (E (low b) x) = _ at v
  rw [hx] at v
  exact v.symm

#print axioms kernel_bound
#print axioms contract_test
#print axioms retained
#print axioms keeps_low
end StressCharge.Wightman
