import ChargeRetain

/-! A Laplace support test for arbitrary complex matrix elements on a
dense set. The large-time estimates need no uniformity on that set. -/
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
theorem inner_project {u : H} (hu : E (low b) u = u) (x : H) :
    ⟪x,u⟫_ℂ = ⟪E (low b) x,u⟫_ℂ := by
  have a := isAdjointOp_adjointOp (E (low b)) x u
  rw [(hE.isPVM.isProj _).adjoint_self,hu] at a
  exact a.symm

include hE in
theorem low_reading (ht : 0 < t) (h : t*b ≤ 1/2) (j : ℕ) (x : H) :
    ‖E (low b) x‖ ^ 2 / 2 ≤ ‖⟪x,pvmIntegral E (test t j) (E (low b) x)⟫_ℂ‖ := by
  let z := E (low b) x
  let w := pvmIntegral E (test t j) z
  have hz : E (low b) z = z := nested hE le_rfl x
  have hw : E (low b) w = w := keeps_low hE ht j hz
  have p := (norm_inner_le_norm z (z-w) (𝕜 := ℂ)).trans
    (mul_le_mul_of_nonneg_left (retained hE ht h j hz) (norm_nonneg z))
  have d := norm_le_norm_sub_add ⟪z,z⟫_ℂ ⟪z,w⟫_ℂ
  rw [← inner_sub_right,inner_self_eq_norm_sq_to_K,norm_pow,RCLike.norm_ofReal,
    abs_of_nonneg (norm_nonneg _)] at d
  change ‖z‖^2 / 2 ≤ ‖⟪x,w⟫_ℂ‖
  rw [inner_project hE hw]
  change ‖z‖^2 / 2 ≤ ‖⟪z,w⟫_ℂ‖
  linarith

include hE in
theorem approximate (ht : 0 < t) (h : t*b ≤ 1/2) (p : Rapid E t x y) :
    ‖E (low b) x‖ ^ 2 / 2 ≤ ‖x‖ * ‖E (low b) x - y‖ := by
  let z := E (low b) x
  let A := fun j => pvmIntegral E (test t j)
  have u := (damp_limit hE ht p).norm.const_add (‖x‖ * ‖z-y‖)
  rw [norm_zero,add_zero] at u
  apply ge_of_tendsto u
  refine Eventually.of_forall fun j => (low_reading hE ht h j x).trans ?_
  have d := norm_le_norm_sub_add ⟪x,A j z⟫_ℂ ⟪x,A j y⟫_ℂ
  rw [← inner_sub_right,← map_sub] at d
  exact d.trans (add_le_add ((norm_inner_le_norm _ _).trans
    (mul_le_mul_of_nonneg_left (contract_test hE ht j _) (norm_nonneg x))) le_rfl)

include hE in
theorem laplace_zero (ht : 0 < t) (h : t*b ≤ 1/2) (d : Dense {y | Rapid E t x y}) :
    E (low b) x = 0 := by
  let z := E (low b) x
  have s : IsClosed {y : H | ‖z‖^2 / 2 ≤ ‖x‖ * ‖z-y‖} :=
    isClosed_le continuous_const (by fun_prop)
  have inc : {y | Rapid E t x y} ⊆ {y : H | ‖z‖^2 / 2 ≤ ‖x‖ * ‖z-y‖} :=
    fun _ p => approximate hE ht h p
  have q : ‖z‖^2 / 2 ≤ ‖x‖ * ‖z-z‖ := closure_minimal inc s (d z)
  rw [sub_self,norm_zero,mul_zero] at q
  exact norm_eq_zero.mp (sq_eq_zero_iff.mp (le_antisymm (by linarith) (sq_nonneg ‖z‖)))

#print axioms inner_project
#print axioms low_reading
#print axioms approximate
#print axioms laplace_zero
end StressCharge.Wightman
