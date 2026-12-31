import WilsonPlaneArray
import WilsonSandwich
import WilsonTimeCold

/-!
Replace links in a region by any member of a positive-measure patch.
The cost of the patch and of its boundary gives a pointwise conditional
estimate. The action outside the region cancels.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.SlabEnergy
open Fold Wave Information

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem local_price {z w p c S L x b : ℝ} (zp : 0 < z) (pp : 0 < p)
    (bp : 0 < b) (lp : 0 ≤ L) (e : w = Real.exp (-b*S))
    (a : p * Real.exp (-b*(S+c-x)) ≤ z) :
    w*(L*x) ≤ L*(c-Real.log p/b)*w + (L/b)*(z-w) := by
  have wp : 0 < w := by rw [e]; exact Real.exp_pos _
  have d := Real.log_le_log (mul_pos pp (Real.exp_pos _)) a
  rw [Real.log_mul pp.ne' (Real.exp_pos _).ne',Real.log_exp] at d
  have h := Real.log_le_sub_one_of_pos (div_pos zp wp)
  rw [Real.log_div zp.ne' wp.ne',show Real.log w = -b*S by rw [e,Real.log_exp],
    le_sub_iff_add_le,le_div_iff₀ wp] at h
  field_simp
  linarith only [mul_le_mul_of_nonneg_right d (mul_nonneg lp wp.le),
    mul_le_mul_of_nonneg_left h lp]

theorem fill (R : Region N) (g : Obs G N) (bp : 0 < β)
    (P : Set (Field G N)) (pm : MeasurableSet P) (p : 0 < (base G N).real P)
    {c L : ℝ} (lp : 0 < L)
    (bound : ∀ U V, V ∈ P → g U ≤ L * (action G U + c - action G (R.join U V)))
    (U : Field G N) :
    R.given ct β g U ≤ L*(c-Real.log ((base G N).real P)/β) := by
  let ν := base G N
  let z := R.density ct β U
  let w := fun V => weight β (R.join U V)
  let f := fun V => g (R.join U V)
  let b := L*(c-Real.log (ν.real P)/β)
  have cw : Continuous (R.join (G:=G) U) :=
    (sew_cont R.d R.k).comp (continuous_const.prodMk continuous_id)
  have iw : Integrable w ν := integrable ν ((weight_cont ct β).comp cw)
  have ia : Integrable (fun V => w V*f V) ν :=
    integrable ν (((weight_cont ct β).mul g.continuous).comp cw)
  have iz : (∫ V, w V ∂ν) = z := rfl
  have d (W : Field G N) : w W * f W ≤ b*w W + (L/β)*(z-w W) := by
    let y := action G (R.join U W)+c-f W/L
    have a : P.indicator (fun _ => Real.exp (-β*y)) ≤ w := by
      intro V
      by_cases hv : V ∈ P
      · rw [Set.indicator_of_mem hv]
        apply Real.exp_monotone
        apply mul_le_mul_of_nonpos_left _ (neg_nonpos.mpr bp.le)
        have h := (div_le_iff₀' lp).mpr (bound (R.join U W) V hv)
        have j : R.join (R.join U W) V = R.join U V := by
          funext x
          simp only [Region.join,sew]
          split <;> rfl
        rw [j] at h
        exact le_sub_comm.mp h
      rw [Set.indicator_of_notMem hv]
      exact (Real.exp_pos _).le
    have r := integral_mono ((integrable_const _).indicator pm) iw a
    rw [integral_indicator_const _ pm,smul_eq_mul] at r
    have e := local_price (R.pos ct β U) p bp lp.le
      (show w W = Real.exp (-β*action G (R.join U W)) from rfl) (x:=f W/L) (c:=c) r
    rwa [mul_div_cancel₀ _ lp.ne'] at e
  have j := (integrable_const (μ:=ν) z).sub' iw
  have t := integral_mono ia ((iw.const_mul b).add (j.const_mul (L/β))) d
  change (∫ V, w V * f V ∂ν) / z ≤ b
  apply (div_le_iff₀ (R.pos ct β U)).mpr
  change (∫ V, w V * f V ∂ν) ≤ ∫ V, b*w V + L/β*(z-w V) ∂ν at t
  rw [integral_add (iw.const_mul b) (j.const_mul _),integral_const_mul,
    integral_const_mul,integral_sub (integrable_const _) iw,integral_const,probReal_univ,
    one_smul,iz,sub_self,mul_zero,add_zero] at t
  exact t

#print axioms local_price
#print axioms fill
end ObliqueWilson.Time.SlabEnergy
