import RadiusSignal

/-! At least half of the steps, up to the two excluded at
the end, have small full resampling loss. All the tests
refer to projections of the same endpoint observable. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

variable {a b s : ℕ} {C δ : ℝ}

def Many (a b s : ℕ) (C δ : ℝ) (f : Obs G N) : Prop :=
  ∃ I : Finset ℕ, I ⊆ range (s-2) ∧ s ≤ 2*I.card+3 ∧
    ∀ i ∈ I, Quiet β a (b+(i+1)) (2/(C*s)) δ (forecasts β a b f i)

theorem Slow.many (h : Slow β a b s C δ f) (cp : 0 < C) (sp : 4 ≤ s) :
    Many β a b s C δ f := by
  let r := 2/(C*(s:ℝ))
  let W := initial β a b f - δ
  have wp : 0 < W := sub_pos.mpr (h.high β cp.le)
  have p : 0 < s := by omega
  have rp : 0 < r := by unfold r; positivity
  let J := (range (s-2)).filter fun i => r * W ≤ pieceLoss β a b f i
  have sub : J ⊆ range (s-2) := filter_subset _ _
  have m : J ⊆ range s := sub.trans (range_mono (by omega))
  have l : (J.card:ℝ)*(r*W) ≤ lost β a b f := by
    rw [← h.total β]
    have t := sum_le_sum (s:=J) fun i hi => (mem_filter.mp hi).2
    rw [sum_const,nsmul_eq_mul] at t
    exact t.trans (sum_le_sum_of_subset_of_nonneg m fun _ _ _ => Columns.nonneg _ _)
  have few : 2*J.card < s := by
    by_contra! le
    have u : (s:ℝ) ≤ 2*(J.card:ℝ) := by exact_mod_cast le
    have z : 1 ≤ C*((J.card:ℝ)*r) := by
      unfold r
      field_simp
      linarith only [u]
    have e := (le_mul_of_one_le_left wp.le z)
    rw [mul_assoc C,mul_assoc (J.card:ℝ)] at e
    have t := e.trans (mul_le_mul_of_nonneg_left l cp.le)
    unfold W at t
    linarith only [h.small,t]
  refine ⟨range (s-2) \ J,sdiff_subset,?_,?_⟩
  · rw [card_sdiff_of_subset sub,card_range]
    omega
  intro i hi
  obtain ⟨b,d⟩ := mem_sdiff.mp hi
  have u : i < s-2 := mem_range.mp b
  exact h.quiet β cp.le rp.le (by omega) (lt_of_not_ge fun k => d (mem_filter.mpr ⟨b,k⟩))

#print axioms Slow.many
end Spatial
end ObliqueWilson.Time.Staple.Radius
