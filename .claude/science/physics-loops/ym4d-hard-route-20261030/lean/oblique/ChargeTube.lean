import ChargeHyperbola

/-! Spectral translations used on each half of the annulus. The first
order contains a low-energy bra with an extra heat factor to cancel
its growth at −i. The other order uses the vacuum spectral support. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

open StressCharge.Annulus
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

variable {x y : H} {z : ℂ} {s b a M t : ℝ}

def tube (E : FourBorelSet → BddOp H) (s : ℝ) (z : ℂ) :=
  pvmIntegral E (hyper s z)

def mask (b s : ℝ) (z : ℂ) (p : RealVec4) :=
  mark (low b) p * (↑(kernel s p) * hyper s z p)

def masked (E : FourBorelSet → BddOp H) (b s : ℝ) (z : ℂ) :=
  pvmIntegral E (mask b s z)

theorem hyper_meas (s : ℝ) (z : ℂ) : Measurable (hyper s z) := by
  unfold hyper longitudinal
  fun_prop

theorem mask_meas (b s : ℝ) (z : ℂ) : Measurable (mask b s z) :=
  (mark_bound _).1.mul (Complex.measurable_ofReal.comp
    (show Measurable (kernel s) by unfold kernel; fun_prop) |>.mul (hyper_meas s z))

theorem hyper_upper (hs : 0 ≤ s) (hz : 0 ≤ z.im) (p : RealVec4) :
    ‖hyper s z p‖ ≤ 1 := by
  rw [hyper_norm,Real.exp_le_one_iff]
  have k : 0 ≤ angle z := div_nonneg hz (norm_nonneg _)
  exact mul_nonpos_of_nonpos_of_nonneg
    (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hs) k) (slope_pos _ _)

theorem hyper_bdd (hs : 0 ≤ s) (hz : 0 ≤ z.im) :
    IsBddMeasurableFun (hyper s z) := ⟨hyper_meas _ _,1,hyper_upper hs hz⟩

include hE in
theorem tube_norm (hs : 0 ≤ s) (hz : 0 ≤ z.im) (x : H) :
    ‖tube E s z x‖ ≤ ‖x‖ := by
  simpa only [tube,one_mul] using kernel_bound hE (x := x) (hyper_bdd hs hz) zero_le_one
    (Eventually.of_forall (hyper_upper hs hz))

include hE in
theorem tube_high (ht : 0 < t) (hM : t * M = 512) (n : ℕ)
    (hz : 0 ≤ z.im) (hz' : Edge z) (hx : E (low M) x = 0) :
    ‖tube E (n*t) z x‖ ≤ Real.exp (-64*n*angle z) * ‖x‖ := by
  apply kernel_bound hE (hyper_bdd (by positivity) hz) (Real.exp_pos _).le
  filter_upwards [(project_iff hE _ _).mp hx] with p hp
  rw [hyper_norm,Real.exp_le_exp]
  have k : 0 ≤ angle z := div_nonneg hz (norm_nonneg _)
  have d : M/8 ≤ slope z p :=
    (div_le_div_of_nonneg_right (le_of_not_ge hp) (by norm_num)).trans (edge_slope hz' _).1
  exact (mul_le_mul_of_nonpos_left d
    (mul_nonpos_of_nonpos_of_nonneg (by simp; positivity) k)).trans_eq
      (by linear_combination -(n:ℝ) * angle z / 8 * hM)

theorem mask_bound (ht : 0 < t) (h : t*b ≤ 1/2) (n : ℕ)
    (hz : z.im ≤ 0) (hz' : Edge z) (p : RealVec4) :
    ‖mask b (n*t) z p‖ ≤ Real.exp (-4*n*angle z) := by
  by_cases m : p ∈ (low b).1
  · rw [mask,mark,Set.indicator_of_mem m,one_mul,norm_mul,Complex.norm_real,kernel,
      Real.norm_of_nonneg (Real.exp_pos _).le,hyper_norm,← Real.exp_add,Real.exp_le_exp]
    have k : angle z ≤ 0 := div_nonpos_of_nonpos_of_nonneg hz (norm_nonneg _)
    have d : t*slope z p ≤ 4 := by
      have u : slope z p ≤ 8*b :=
        (edge_slope hz' _).2.trans (mul_le_mul_of_nonneg_left m (by norm_num))
      linarith [mul_le_mul_of_nonneg_left u ht.le]
    have r := mul_le_mul_of_nonneg_left d
      (show 0 ≤ -(n:ℝ)*angle z from mul_nonneg_of_nonpos_of_nonpos (by simp) k)
    linarith [show 0 ≤ (n:ℝ)*t*|p 0| by positivity]
  · simp only [mask,mark,Set.indicator_of_notMem m,zero_mul,norm_zero]
    exact (Real.exp_pos _).le

include hE in
theorem masked_norm (ht : 0 < t) (h : t*b ≤ 1/2) (n : ℕ)
    (hz : z.im ≤ 0) (hz' : Edge z) (x : H) :
    ‖masked E b (n*t) z x‖ ≤ Real.exp (-4*n*angle z) * ‖x‖ :=
  kernel_bound hE ⟨mask_meas _ _ _,_,mask_bound ht h n hz hz'⟩ (Real.exp_pos _).le
    (Eventually.of_forall (mask_bound ht h n hz hz'))

#print axioms tube_norm
#print axioms tube_high
#print axioms mask_bound
#print axioms masked_norm
end StressCharge.Wightman
