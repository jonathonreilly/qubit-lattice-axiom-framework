import WilsonUpdate

/-!
Small coupling of the Boltzmann weight. Rejected proposals contribute
at most 1/400. Changing a distant site leaves acceptance unchanged.
-/
noncomputable section
open Finset YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Local
variable {N : ℕ} [NeZero N] {G : GaugeModel}
  (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
  {β : ℝ} (small : |β| ≤ 1/64000)

include tr small in
theorem accept_range (i : Site N) (U V : Field G N) :
    1-1/400 ≤ accept i β U V ∧ accept i β U V ≤ 1 := by
  have a := mul_le_mul_of_nonneg_left (delta_max tr i U V) (abs_nonneg β)
  rw [← abs_mul,abs_le] at a
  unfold accept
  refine ⟨?_,Real.exp_le_one_iff.mpr (by linarith only [a.2])⟩
  exact le_trans (by linarith only [a.1,small]) (Real.add_one_le_exp _)

private theorem proposed {a b x y u v m n e : ℝ} (ha : 0 ≤ a) (hb : a ≤ 1)
    (h : |a-b| ≤ e) (xy : |x-y| ≤ m) (uv : |u-v| ≤ m) (vy : |v-y| ≤ n) :
    |x + a*(u-x) - (y+b*(v-y))| ≤ m + e*n := by
  have j := mul_le_mul h vy (abs_nonneg _) (le_trans (abs_nonneg _) h)
  rw [← abs_mul] at j
  have t := abs_le.mp xy
  have s := abs_le.mp uv
  rw [abs_le] at j ⊢
  constructor <;> linarith only [j,mul_le_mul_of_nonneg_left t.1 (sub_nonneg.mpr hb),
    mul_le_mul_of_nonneg_left t.2 (sub_nonneg.mpr hb),mul_le_mul_of_nonneg_left s.1 ha,
    mul_le_mul_of_nonneg_left s.2 ha]

variable {f : Field G N → ℝ} {c : Site N → ℝ}
include tr small in
theorem effect (h : Osc f c) (i j : Site N) (U W V : Field G N) (eq : agreeOff j U W) :
    |f U + addMove i β f U V - (f W + addMove i β f W V)| ≤ raised (nbr i) i c j := by
  have a := accept_range tr small i U V
  have b := accept_range tr small i W V
  have hu := h.change i _ _ (put_off i U V)
  have hw := h.change i _ _ (put_off i W V)
  unfold raised addMove
  by_cases same : i = j
  · subst j
    have z : put i U V = put i W V := by
      funext k
      by_cases e : k = i
      · simp [put,e]
      · simp [put,e,eq k e]
    rw [if_pos rfl,if_pos (self_nbr i),zero_add]
    have l := mul_le_mul (show |1-accept i β U V| ≤ 1/400 by
      rw [abs_le]; constructor <;> linarith only [a]) hu (abs_nonneg _) (by norm_num)
    have r := mul_le_mul (show |1-accept i β W V| ≤ 1/400 by
      rw [abs_le]; constructor <;> linarith only [b]) hw (abs_nonneg _) (by norm_num)
    rw [← abs_mul,abs_le,z] at l
    rw [← abs_mul,abs_le] at r
    rw [z,abs_le]
    constructor <;> linarith only [l,r]
  rw [if_neg same]
  have xy := h.change j U W eq
  have uv := h.change j (put i U V) (put i W V) (by
    intro k hk
    simp only [put,eq k hk])
  rw [abs_sub_comm] at hw
  by_cases near : j ∈ nbr i
  · rw [if_pos near]
    have z : |accept i β U V - accept i β W V| ≤ 1/200 := by
      rw [abs_le]; constructor <;> linarith only [a,b]
    have out := proposed (by linarith only [a.1] : 0 ≤ accept i β U V) a.2 z xy uv hw
    linarith only [out]
  · rw [if_neg near,add_zero]
    have z : |accept i β U V - accept i β W V| ≤ 0 := by
      rw [accept,delta_local i j near U W V eq,accept,sub_self,abs_zero]
    simpa only [zero_mul,add_zero] using proposed
      (by linarith only [a.1] : 0 ≤ accept i β U V) a.2 z xy uv hw

variable [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)

private theorem mean_bound {X : Type*} [MeasurableSpace X] (μ : Measure X)
    [IsProbabilityMeasure μ] (x y t : ℝ) {a b : X → ℝ}
    (ha : Integrable a μ) (hb : Integrable b μ)
    (e : ∀ v, |x + a v - (y + b v)| ≤ t) :
    |x + (∫ v, a v ∂μ) - (y + ∫ v, b v ∂μ)| ≤ t := by
  have h₁ : Integrable (fun v => x + a v) μ := (integrable_const x).add ha
  have h₂ : Integrable (fun v => y + b v) μ := (integrable_const y).add hb
  have s : |∫ v, x + a v - (y + b v) ∂μ| ≤ ∫ _ : X, t ∂μ :=
    abs_integral_le_integral_abs.trans
      (integral_mono (h₁.sub h₂).abs (integrable_const t) e)
  rw [integral_sub h₁ h₂,integral_add (integrable_const x) ha,
    integral_add (integrable_const y) hb] at s
  simpa only [integral_const,probReal_univ,one_smul] using s

private theorem sliceInt {X : Type*} [TopologicalSpace X] [CompactSpace X]
    [MeasurableSpace X] [BorelSpace X] (μ : Measure X) [IsFiniteMeasure μ]
    (g : X → X → ℝ) (hg : Continuous (Function.uncurry g)) (x : X) :
    Integrable (g x) μ := by
  have h : Continuous (g x) := hg.comp
    (show Continuous (fun y : X => (x,y)) from continuous_const.prodMk continuous_id)
  exact h.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)

include tr small ct in
theorem spread (hf : Continuous f) (h : Osc f c) (i : Site N) :
    Osc (update i β f) (raised (nbr i) i c) := by
  constructor
  · intro j
    unfold raised
    apply add_nonneg
    · split; exact le_rfl; exact h.pos j
    · split; exact div_nonneg (h.pos i) (by norm_num); exact le_rfl
  intro j U W eq
  have h₁ := sliceInt (Fold.base G N) (addMove i β f) (add_cont i β ct hf)
  exact mean_bound (Fold.base G N) (f U) (f W) (raised (nbr i) i c j)
    (h₁ U) (h₁ W) (fun V => effect tr small h i j U W V eq)

#print axioms accept_range
#print axioms effect
#print axioms spread
end ObliqueWilson.Local
