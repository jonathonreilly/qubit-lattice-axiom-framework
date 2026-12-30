import WilsonTimePrice
import WilsonTimeTest

/-!
Compare a mean square with its value after independent Haar
replacement of the links starting on one time plane.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time
open Fold Wave

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  (tr : ∀ x, |G.normalizedRealTrace x| ≤ 1)

include ct tr in
theorem replace_lower (t : ZMod N) (ht : t ≠ 0) (f : Obs G N) (B : ℝ)
    (h : ∀ V : Field G N, B ≤ ∫ U, (f (sew (distance t ht) off U V))^2 ∂law G N β) :
    share N β * B ≤ ∫ U, (f U)^2 ∂law G N β := by
  let ν := base G N
  let Z := ∫ U, weight β U ∂ν
  let D := distance t ht
  let J := fun p : Field G N × Field G N => weight β p.1 * f p.1 ^ 2
  let I := fun p : Field G N × Field G N => weight β p.1 * f (sew D off p.1 p.2) ^ 2
  have cJ : Continuous J :=
    ((weight_cont ct β).comp continuous_fst).mul ((f.continuous.comp continuous_fst).pow 2)
  have cI : Continuous I :=
    ((weight_cont ct β).comp continuous_fst).mul ((f.continuous.comp (sew_cont D off)).pow 2)
  have iI : Integrable I (ν.prod ν) := cI.integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)
  have iJ : Integrable (fun p => J (exchange D off p)) (ν.prod ν) :=
    (cJ.comp ((sew_cont D off).prodMk ((sew_cont D off).comp continuous_swap))).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have Z0 : 0 ≤ Z := integral_nonneg fun _ => (Real.exp_pos _).le
  have low : B ≤ (∫ p, I p ∂ν.prod ν) / Z := by
    rw [integral_prod_symm I iI,← integral_div]
    have m := integral_mono (μ := ν) (integrable_const B)
      (iI.integral_prod_right.div_const Z) (show (fun _ => B) ≤
        fun V => (∫ U, I (U,V) ∂ν) / Z from fun V => by
          have hv := h V
          rw [law_int ct] at hv
          exact hv)
    simpa using m
  have cmp : share N β * (∫ p, I p ∂ν.prod ν) ≤ ∫ p, J p ∂ν.prod ν := by
    rw [← exchange_int D off J,← integral_const_mul]
    apply integral_mono (iI.const_mul _) iJ
    intro p
    change share N β * (weight β p.1 * f (sew D off p.1 p.2) ^ 2) ≤
      weight β (sew D off p.1 p.2) * f (sew D off p.1 p.2) ^ 2
    rw [← mul_assoc]
    exact mul_le_mul_of_nonneg_right (pay tr t ht β _ _) (sq_nonneg _)
  rw [law_int ct]
  apply (mul_le_mul_of_nonneg_left low (share_range N β).1.le).trans
  rw [← mul_div_assoc]
  apply div_le_div_of_nonneg_right _ Z0
  apply cmp.trans_eq
  simpa [J] using integral_fun_fst (μ := ν) (ν := ν) (fun U => weight β U * f U^2)

#print axioms replace_lower
end ObliqueWilson.Time
