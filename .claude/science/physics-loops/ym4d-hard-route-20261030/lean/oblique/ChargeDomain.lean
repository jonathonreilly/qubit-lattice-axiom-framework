import ChargeDressed

/-! Regularity from the range of the energy resolvent and from
two-sided energy cutoffs. -/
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

def resolvent (p : RealVec4) : ℂ := ↑(1 / (1+|p 0|) : ℝ)

def InDomain (E : FourBorelSet → BddOp H) (x : H) :=
  ∃ y, x = pvmIntegral E resolvent y

theorem resolvent_norm (p : RealVec4) : ‖resolvent p‖ = 1/(1+|p 0|) := by
  rw [resolvent,Complex.norm_real,Real.norm_of_nonneg (by positivity)]

theorem resolvent_bdd : IsBddMeasurableFun resolvent := by
  refine ⟨by unfold resolvent; fun_prop,1,fun p => ?_⟩
  rw [resolvent_norm]
  exact div_le_self zero_le_one (le_add_of_nonneg_right (abs_nonneg _))

theorem north_control (hs : 0 ≤ s) : Controlled s resolvent north 1 := by
  refine ⟨zero_le_one,resolvent_bdd.1,Set.inter_subset_left,fun z hz p => ?_⟩
  rw [dressed,norm_mul,← resolvent_norm]
  exact mul_le_of_le_one_right (norm_nonneg _) (hyper_upper hs hz.2 p)

include hE in
theorem domain_deriv (hs : 0 ≤ s) (hx : InDomain E x) :
    DifferentiableOn ℂ (fun z => tube E s z x) north := by
  obtain ⟨y,rfl⟩ := hx
  apply (dressed_deriv hE (north_control hs) hs y).congr
  intro z hz
  have k := (pvmIntegralRules_holds hE.isPVM facts calcFacts weakFacts).1
  have e := k _ _ (hyper_bdd hs (show 0 ≤ z.im from hz.2)) resolvent_bdd
  rw [show dressed s resolvent z = fun p => hyper s z p * resolvent p from
    funext fun p => mul_comm _ _,e]
  rfl

def shellMask (b s : ℝ) (p : RealVec4) := mark (low b) p * ↑(kernel s p)

theorem wide_slope (hz : z ∈ wide) (p : RealVec4) : slope z p ≤ 9*|p 0| := by
  have h : ‖z‖ ≤ 9 := hz.2.le
  have g := reciprocal hz
  rw [norm_inv] at g
  obtain ⟨a,b⟩ := abs_le.mp (axis_bound p)
  have k := mul_le_mul_of_nonneg_right h (sub_nonneg.mpr b)
  have l := mul_le_mul_of_nonneg_right g (show 0 ≤ |p 0| + longitudinal p by linarith)
  unfold slope
  linarith

theorem south_control (hs : 0 ≤ s) (hb : 0 ≤ b) :
    Controlled s (shellMask b s) south ((1+b)*Real.exp (9*s*b)) := by
  refine ⟨by positivity,?_,Set.inter_subset_left,fun z hz p => ?_⟩
  · exact (mark_bound _).1.mul (Complex.measurable_ofReal.comp
      (show Measurable (kernel s) by unfold kernel; fun_prop))
  by_cases m : p ∈ (low b).1
  · have u : |p 0| ≤ b := m
    have l : -1 ≤ angle z := by
      have k : |angle z| ≤ 1 := by
        rw [angle,abs_div,abs_of_nonneg (norm_nonneg _)]
        exact div_le_one_of_le₀ (Complex.abs_im_le_norm _) (norm_nonneg _)
      exact (abs_le.mp k).1
    have r : -s * angle z * slope z p ≤ 9*s*b := by
      have t : -s * angle z ≤ s := by nlinarith
      have d := (wide_slope hz.1 p).trans (mul_le_mul_of_nonneg_left u
        (by norm_num : (0:ℝ) ≤ 9))
      exact (mul_le_mul_of_nonneg_right t (slope_pos _ _)).trans
        ((mul_le_mul_of_nonneg_left d hs).trans_eq (by ring))
    rw [dressed,shellMask,mark,Set.indicator_of_mem m,one_mul,norm_mul,Complex.norm_real,
      kernel,Real.norm_of_nonneg (Real.exp_pos _).le,hyper_norm,← Real.exp_add,
      le_div_iff₀ (by positivity),mul_comm (1+b)]
    have t : -s*|p 0| ≤ 0 := mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hs) (abs_nonneg _)
    exact mul_le_mul (Real.exp_le_exp.mpr (by linarith)) (by linarith) (by positivity)
      (by positivity)
  · simp only [dressed,shellMask,mark,Set.indicator_of_notMem m,zero_mul,norm_zero]
    positivity

theorem masked_formula (b s : ℝ) (z : ℂ) :
    mask b s z = dressed s (shellMask b s) z :=
  funext fun _ => (mul_assoc _ _ _).symm

include hE in
theorem masked_deriv (hs : 0 ≤ s) (hb : 0 ≤ b) (y : H) :
    DifferentiableOn ℂ (fun z => masked E b s z y) south := by
  simp_rw [masked,masked_formula]
  exact dressed_deriv hE (south_control hs hb) hs y

#print axioms domain_deriv
#print axioms south_control
#print axioms masked_deriv
end StressCharge.Wightman
