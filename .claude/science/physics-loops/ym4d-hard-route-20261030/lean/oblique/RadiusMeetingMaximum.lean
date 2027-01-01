import RadiusRelativeZero

/-! A bounded subsequence at escaping times controls a continuous midpoint convex function on the whole half-line. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

theorem between_ends {F : ℝ → ℝ} (cont : ∀ r, 0 ≤ r → ContinuousAt F r)
    (chord : ∀ a b, 0 ≤ a → 0 ≤ b → 2 * F ((a+b)/2) ≤ F a + F b)
    {x y : ℝ} (h : 0 ≤ x) (l : x ≤ y) : F x ≤ max (F 0) (F y) := by
  have b : ContinuousOn F (Set.Icc 0 y) := fun r p => (cont r p.1).continuousWithinAt
  obtain ⟨s,⟨p,q⟩,k⟩ := isCompact_Icc.exists_isMaxOn ⟨x,h,l⟩ b
  apply (k (show x ∈ Set.Icc 0 y from ⟨h,l⟩)).trans
  rcases le_total (2*s) y with t|t
  · have u : F (2*s) ≤ F s := k (show 2*s ∈ Set.Icc 0 y from ⟨by positivity,t⟩)
    have w := chord 0 (2*s) le_rfl (by positivity)
    rw [show (0+2*s)/2=s by ring] at w
    exact le_max_of_le_left (by linarith only [u,w])
  have d : 0 ≤ 2*s-y := by linarith
  have u : F (2*s-y) ≤ F s := k (show 2*s-y ∈ Set.Icc 0 y from ⟨d,by linarith⟩)
  have w := chord (2*s-y) y d (h.trans l)
  rw [show (2*s-y+y)/2=s by ring] at w
  exact le_max_of_le_right (by linarith only [u,w])

theorem sparse_ceiling {F : ℝ → ℝ} (cont : ∀ r, 0 ≤ r → ContinuousAt F r)
    (chord : ∀ a b, 0 ≤ a → 0 ≤ b → 2 * F ((a+b)/2) ≤ F a + F b)
    {C : ℝ} (hits : ∃ᶠ r in atTop, F r ≤ C)
    {a b : ℝ} (p : 0 ≤ a) (q : a ≤ b) : F b ≤ F a := by
  apply no_growth F (max (F 0) C) _ chord p q
  intro r h
  obtain ⟨s,k,l⟩ := frequently_atTop.mp hits r
  exact (between_ends cont chord h k).trans (max_le_max le_rfl l)

#print axioms between_ends
#print axioms sparse_ceiling
end Channel
end ObliqueWilson.Time.Staple.Radius
