import RadiusLawHankel

/-! Separate a translate and its positive complement. The extension by zero off the half-line keeps the ambient space linear. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

def roll (h : ℝ) (f : ℝ → ℝ) (x : ℝ) := if 0 ≤ x then f (x+h) else 0

variable {f : ℝ → ℝ} (p : Good f) {h : ℝ} (a : 0 ≤ h)

theorem roll_at {x : ℝ} (hx : 0 ≤ x) : roll h f x = f (x+h) := if_pos hx

theorem roll_form {ι : Type} [Fintype ι] (c : ι → ℝ) {s : ι → ℝ}
    (hs : ∀ i, 0 ≤ s i) {t : ℝ} (ht : 0 ≤ t) :
    form c (roll h f) s t = form c f s (t+h) := by
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  rw [roll_at (add_nonneg (add_nonneg (hs i) (hs j)) ht),add_assoc (s i+s j)]

include p a
theorem translate : Good (roll h f) := by
  constructor
  · intro x
    by_cases z : 0 ≤ x
    · rw [roll_at z]
      exact p.range _
    simp [roll,z]
  · exact fun _ q => if_neg q.not_ge
  intro ι inst c s hs t ht
  rw [roll_form c hs ht]
  exact p.gram _ c s hs _ (add_nonneg ht a)

theorem complement : Good (f - roll h f) := by
  have r := translate p a
  constructor
  · intro x
    rw [Pi.sub_apply]
    refine ⟨sub_nonneg.mpr ?_,(sub_le_self _ (r.range x).1).trans (p.range x).2⟩
    rcases lt_or_ge x 0 with b|b
    · rw [r.neg _ b,p.neg _ b]
    rw [roll_at b]
    exact mono p b (le_add_of_nonneg_right a)
  · intro x b
    rw [Pi.sub_apply,p.neg _ b,r.neg _ b,sub_zero]
  intro ι inst c s hs t ht
  have v := down p c hs ht (le_add_of_nonneg_right a)
  rw [← roll_form c hs ht] at v
  simpa only [form,Pi.sub_apply,mul_sub,sum_sub_distrib] using sub_nonneg.mpr v

#print axioms roll_at
#print axioms roll_form
#print axioms translate
#print axioms complement
end ObliqueWilson.Time.Staple.Radius.Channel.Law
