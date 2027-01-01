import RadiusRelativeWilson

/-! The entire normalized positive-time profile collapses in the explicit small-coupling range. This assertion needs neither matching nor a nonzero reference. -/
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

theorem fails {δ : ℝ} (d : 0 < δ) : ∀ᶠ n in atTop, L.β n ≤ 1/64000 →
    0 < unit L n → Averages.raw L n (grid L n 1) < δ * unit L n := by
  have t := (vanishes L).const_mul 5
  rw [mul_zero] at t
  filter_upwards [contraction L,t.eventually (gt_mem_nhds d)] with n a h
  exact fun b p => (a b).trans_lt (mul_lt_mul_of_pos_right h p)

open Averages
variable {φ : ℕ → ℕ} {u : ℝ → ℝ} (inc : StrictMono φ) (lim : realizes L φ u)
include inc lim

theorem outside {t : ℝ} (ht : 1 < t) (v : 0 < u t) :
    ∀ᶠ n in atTop, 1/64000 < L.β (φ n) := by
  have p := all_live L inc lim ht v (by norm_num : (1:ℝ) < 2)
  have h := lim _ (by norm_num : 1 < ((1:ℕ):ℝ)+1) _ (grid_clock L 1)
  norm_num at h
  filter_upwards [h.eventually (lt_mem_nhds (half_lt_self p)),
    inc.tendsto_atTop.eventually (L.fits 1 one_pos),
    inc.tendsto_atTop.eventually (fails L (half_pos p))] with n a b c
  have z : 0 ≤ unit L (φ n) := raw_nn L (le_trans (by decide) b.1) b.2
  rcases z.eq_or_lt with e|e
  · simp [value,← e] at a
    linarith
  rw [value,← div_eq_inv_mul,lt_div_iff₀ e] at a
  exact lt_of_not_ge fun d => (c d e).not_ge a.le

omit inc lim in
theorem collapse {a : ℕ → ℕ} {t : ℝ} (ht : 1 < t) (h : AtTime L a t) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ n in atTop, L.β n ≤ 1/64000 → |value L n (a n)| < ε := by
  by_contra k
  have f : ∃ᶠ n in atTop, L.β n ≤ 1/64000 ∧ ε ≤ |value L n (a n)| := by
    intro z
    apply k
    filter_upwards [z] with n b p
    exact lt_of_not_ge fun v => b ⟨p,v⟩
  obtain ⟨ρ,r,v⟩ := Nat.exists_strictMono_subsequence (frequently_atTop'.mp f)
  obtain ⟨ψ,i,u,l⟩ := along L ρ r
  have p := ge_of_tendsto (l t ht a h).abs (.of_forall fun n => (v (ψ n)).2)
  rw [abs_of_nonneg (range_limit L (r.comp i) l ht).1] at p
  obtain ⟨n,b⟩ := (outside L (r.comp i) l ht (ep.trans_le p)).exists
  exact b.not_ge (v (ψ n)).1

#print axioms fails
#print axioms outside
#print axioms collapse
end Channel
end ObliqueWilson.Time.Staple.Radius
