import RadiusRejection

/-! Oscillations under a Wilson update, with the rejection factor retained. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace ReturnPath
open Local

def refresh (i : Site N) (c : Site N → ℝ) (j : Site N) :=
  (if i = j then 0 else c j) + if j ∈ nbr i then 320*|β| * c i else 0

variable {c : Site N → ℝ}

theorem one_move (o : Osc f c) (i j : Site N) (U W V : Field G N) (eq : agreeOff j U W) :
    |f U + addMove i β f U V - (f W + addMove i β f W V)| ≤ refresh β i c j := by
  have h := o.change j (put i U V) (put i W V) (by intro k hk; simp only [put,eq k hk])
  unfold refresh
  by_cases near : j ∈ nbr i
  · rw [if_pos near]
    have a := abs_le.mp (err β o i U V)
    have b := abs_le.mp (err β o i W V)
    by_cases same : i = j
    · subst j
      have z : put i U V = put i W V := by
        funext k
        by_cases e : k = i
        · simp [put,e]
        simp [put,e,eq k e]
      rw [z] at a
      rw [if_pos rfl,abs_le]
      constructor <;> linarith only [a,b]
    rw [if_neg same,abs_le]
    constructor <;> linarith only [a,b,abs_le.mp h]
  have ne : i ≠ j := by rintro rfl; exact near (self_nbr _)
  have e : accept i β U V = accept i β W V := by
    rw [accept,delta_local i j near U W V eq,accept]
  have t := abs_le.mp (o.change j U W eq)
  have s := abs_le.mp h
  have p := (reject β i W V).1
  have q : 0 ≤ accept i β W V := (Real.exp_pos _).le
  rw [if_neg ne,if_neg near,addMove,addMove,e,abs_le]
  constructor <;> linarith only [mul_le_mul_of_nonneg_left t.1 p,
    mul_le_mul_of_nonneg_left t.2 p,mul_le_mul_of_nonneg_left s.1 q,
    mul_le_mul_of_nonneg_left s.2 q]

private theorem mean_control {X : Type*} [MeasurableSpace X] (μ : Measure X)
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

private theorem sectionInt {X : Type*} [TopologicalSpace X] [CompactSpace X]
    [MeasurableSpace X] [BorelSpace X] (μ : Measure X) [IsFiniteMeasure μ]
    (g : X → X → ℝ) (hg : Continuous (Function.uncurry g)) (x : X) :
    Integrable (g x) μ := by
  have h : Continuous (g x) := hg.comp
    (show Continuous (fun y : X => (x,y)) from continuous_const.prodMk continuous_id)
  exact h.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)

theorem after_move (o : Osc f c) (i : Site N) : Osc (update i β f) (refresh β i c) := by
  constructor
  · intro j
    unfold refresh
    apply add_nonneg
    · split; exact le_rfl; exact o.pos j
    split; exact mul_nonneg (by positivity) (o.pos i); exact le_rfl
  intro j U W eq
  have a := sectionInt (Fold.base G N) (addMove i β f) (add_cont i β ct f.continuous)
  exact mean_control (Fold.base G N) (f U) (f W) (refresh β i c j)
    (a U) (a W) (fun V => one_move β o i j U W V eq)

#print axioms one_move
#print axioms after_move
end ReturnPath
end ObliqueWilson.Time.Staple.Radius
