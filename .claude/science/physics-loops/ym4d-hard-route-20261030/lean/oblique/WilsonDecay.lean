import WilsonSource
import WilsonInfluence

/-!
An exponential finite Wilson bound, uniform in volume at small |β|.
The value of β here multiplies the plaquette action. This result
does not extend the allowed interval to weak bare coupling.
-/
noncomputable section
open MeasureTheory Finset YangMills.Wilson
namespace ObliqueWilson.Local
open Fold
variable {N : ℕ} {G : GaugeModel} (d : Depth N) (y : Site N)

def price (i : Site N) : ℝ := 4 * 2^(d.r i) / 2^(d.r y)
theorem price_pos (i : Site N) : 0 < price d y i := by unfold price; positivity

theorem price_near (i j : Site N) (h : j ∈ nbr i) :
    price d y j ≤ 4 * price d y i := by
  have a := pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) (reach d i j h)
  rw [pow_add] at a
  unfold price
  rw [← mul_div_assoc]
  exact div_le_div_of_nonneg_right (by linarith only [a]) (by positivity)

theorem price_inside (i : Site N) (h : price d y i < 1) :
    d.r i + 2 < d.r y := by
  by_contra! bad
  have a := pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) bad
  rw [pow_add] at a
  have t := (div_lt_iff₀ (by positivity : (0:ℝ) < 2^(d.r y))).mp h
  linarith only [a,t]

theorem first_cost [NeZero N] : cost (price d y) source ≤ 32000 / 2^(d.r y) := by
  unfold cost source
  simp only [mul_ite,mul_zero,← sum_filter]
  rw [show univ.filter (fun i => i ∈ patch N) = patch N by ext; simp]
  calc
    _ ≤ ∑ _ ∈ patch N, (256:ℝ)/2^(d.r y) := by
      apply sum_le_sum
      intro i hi
      have h := pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) (patch_depth d i hi)
      unfold price
      rw [div_mul_eq_mul_div]
      exact div_le_div_of_nonneg_right (by linarith only [h]) (by positivity)
    _ ≤ _ := by
      rw [sum_const,nsmul_eq_mul,← mul_div_assoc]
      have a : ((patch N).card:ℝ) ≤ 125 := by exact_mod_cast (patch_size (N := N))
      exact div_le_div_of_nonneg_right (by linarith only [a]) (by positivity)

variable [NeZero N] [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)
  (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (symm : SymmTrace G)
  {β : ℝ}

def retains (G : GaugeModel) (β : ℝ) (f : Field G N → ℝ) := Continuous f ∧
  (∫ U, f U * mark G y U ∂law G N β) = pair G β y

include ct tr symm in
theorem rough {f : Field G N → ℝ} {c : Site N → ℝ} (a : retains y G β f)
    (o : Osc f c) : |pair G β y| / 4 ≤ ∑ i, c i := by
  let W : Field G N := fun _ _ => 1
  have : IsProbabilityMeasure (law G N β) := probability G ct β
  have h₁ : Integrable (fun U => f U * mark G y U) (law G N β) :=
    (a.1.mul (mark_cont ct y)).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have h₂ : Integrable (fun U => f W * mark G y U) (law G N β) :=
    (continuous_const.mul (mark_cont ct y)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have e : (∫ U, (f U - f W) * mark G y U ∂law G N β) = pair G β y := by
    simp only [sub_mul]
    rw [integral_sub h₁ h₂,integral_const_mul,zero_mark ct symm β y,mul_zero,sub_zero]
    exact a.2
  have h : Integrable (fun U => |(f U - f W) * mark G y U|) (law G N β) := by
    simp only [sub_mul]
    exact (h₁.sub h₂).abs
  have t : (∫ U, |(f U - f W) * mark G y U| ∂law G N β) ≤
      ∫ _ : Field G N, (∑ i, c i) * 4 ∂law G N β := by
    refine integral_mono h (integrable_const _) ?_
    intro U
    dsimp only
    rw [abs_mul]
    exact mul_le_mul (o.total U W) (mark_max tr y U) (abs_nonneg _)
      (sum_nonneg fun i _ => o.pos i)
  rw [← e,div_le_iff₀ (by norm_num : (0:ℝ) < 4)]
  exact abs_integral_le_integral_abs.trans (by simpa using t)

include ct tr symm in
theorem exponential (small : |β| ≤ 1/64000) : |pair G β y| ≤ 128000 / 2^(d.r y) := by
  have h : |pair G β y| / 4 ≤ cost (price d y) source := by
    apply comparison (retains y G β) _ (price_pos d y) _
      (fun _ _ => rough y ct tr symm) _ (f := mark G 0) ⟨mark_cont ct 0,rfl⟩ (initial tr)
    intro f c a o i inside
    have g (U V : Field G N) : mark G y (put i U V) = mark G y U := by
      have b := price_inside d y i inside
      apply local_mark d
      intro j h _
      exact if_neg (by rintro rfl; omega)
    refine ⟨update i β f,raised (nbr i) i c,⟨update_cont i β ct a.1,?_⟩,
      spread tr small ct a.1 o i, reduction (price_pos d y) o.pos (count_nbr i) i
        (price_near d y i)⟩
    exact (preserve i β ct a.1 (mark_cont ct _) g).trans a.2
  have z := h.trans (first_cost d y)
  rw [div_le_iff₀ (by norm_num : (0:ℝ) < 4)] at z
  exact z.trans_eq (by ring)

theorem su_exponential (r : ℕ) (hr : 2 ≤ r) (small : |β| ≤ 1/64000) :
    |pair (specialUnitary r hr) β y| ≤ 128000 / 2^(d.r y) := by
  have : SecondCountableTopology (specialUnitary r hr).Carrier := by
    exact TopologicalSpace.secondCountableTopology_induced
      (Matrix.specialUnitaryGroup (Fin r) ℂ) (Fin r → Fin r → ℂ) (fun g => g.val)
  exact exponential d y (su_cont _ hr) (su_bound _ hr) (su_symm _ hr) small

#print axioms first_cost
#print axioms rough
#print axioms exponential
#print axioms su_exponential
end ObliqueWilson.Local
