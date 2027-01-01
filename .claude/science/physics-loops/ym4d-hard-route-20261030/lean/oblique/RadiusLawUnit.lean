import RadiusLawSplit

/-! Normalize by the first reading. A vanishing first reading forces the entire kernel to vanish. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

def family : Set (ℝ → ℝ) := {f | Good f ∧ f 0 = 1}

theorem form_smul (f : ℝ → ℝ) (a : ℝ) {ι : Type} [Fintype ι] (c s : ι → ℝ) (t : ℝ) :
    form c (a • f) s t = a * form c f s t := by
  simp only [form,Pi.smul_apply,smul_eq_mul,mul_sum]
  exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => mul_left_comm _ _ _

variable {f : ℝ → ℝ} (p : Good f)
include p

theorem first (x : ℝ) : f x ≤ f 0 := by
  rcases lt_or_ge x 0 with h|h
  · rw [p.neg _ h]
    exact (p.range _).1
  exact mono p le_rfl h

theorem vanish (h : f 0 = 0) (x : ℝ) : f x = 0 :=
  le_antisymm ((first p _).trans h.le) (p.range _).1

theorem divide (h : 0 < f 0) : (f 0)⁻¹ • f ∈ family := by
  refine ⟨?_,inv_mul_cancel₀ h.ne'⟩
  constructor
  · intro x
    rw [Pi.smul_apply,smul_eq_mul,← div_eq_inv_mul]
    exact ⟨div_nonneg (p.range _).1 h.le,(div_le_one h).mpr (first p _)⟩
  · intro x a
    rw [Pi.smul_apply,p.neg _ a,smul_zero]
  intro ι inst c s hs t ht
  rw [form_smul]
  exact mul_nonneg (inv_nonneg.mpr h.le) (p.gram _ c s hs t ht)

#print axioms form_smul
#print axioms first
#print axioms vanish
#print axioms divide
end ObliqueWilson.Time.Staple.Radius.Channel.Law
