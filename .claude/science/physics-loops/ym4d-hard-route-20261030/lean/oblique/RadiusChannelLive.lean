import RadiusChannelRate

/-! A single positive limiting reading forces every reading to be positive. A mesh condition for this is a positive lower ratio at one fixed pair of lags. -/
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

open Averages
variable {φ : ℕ → ℕ} {u : ℝ → ℝ} (inc : StrictMono φ) (lim : realizes L φ u)
include inc lim


theorem profile_mid {a b : ℝ} (ha : 1 < a) (ab : a ≤ b) :
    u ((a+b)/2)^2 ≤ u a * u b := by
  have e := (quadratic L (fun _ : Fin 1 => 1) (s:=fun _ => a/2)
    (fun _ => by linarith) inc lim (show (0:ℝ) ≤ 0 from le_rfl) (sub_nonneg.mpr ab)).2
  simpa only [form,Fin.sum_univ_one,one_mul,zero_add,add_zero,add_halves,
    show a+(b-a)/2 = (a+b)/2 by ring,add_sub_cancel] using e

theorem all_live {r : ℝ} (hr : 1 < r) (pr : 0 < u r) {t : ℝ} (ht : 1 < t) :
    0 < u t := by
  let a := (1+r)/2
  have p : 1 < a := by unfold a; linarith
  have d : 0 < r-a := by unfold a; linarith
  have h (k : ℕ) : 0 < u (a+2^k*(r-a)) := by
    induction k with
    | zero => simpa using pr
    | succ k ih =>
      have w := profile_mid L inc lim p
        (le_add_of_nonneg_right (show 0 ≤ (2:ℝ)^(k+1)*(r-a) by positivity))
      rw [show (a+(a+2^(k+1)*(r-a)))/2 = a+2^k*(r-a) by ring] at w
      exact pos_of_mul_pos_right ((pow_pos ih 2).trans_le w) (range_limit L inc lim p).1
  obtain ⟨k,e⟩ := pow_unbounded_of_one_lt ((t-a)/(r-a)) (by norm_num : (1:ℝ) < 2)
  exact (h k).trans_le (decreases L inc lim ht (by linarith only [(div_lt_iff₀ d).mp e]))

def sustained (φ : ℕ → ℕ) := ∃ δ : ℝ, 0 < δ ∧ ∃ᶠ n in atTop,
  0 < unit L (φ n) ∧ δ * unit L (φ n) ≤ Averages.raw L (φ n) (grid L (φ n) 1)

theorem nonzero : sustained L φ ↔ 0 < u 2 := by
  have t := lim _ (by norm_num : 1 < ((1:ℕ):ℝ)+1) _ (grid_clock L 1)
  norm_num at t
  constructor
  · rintro ⟨δ,p,h⟩
    apply p.trans_le
    apply le_of_tendsto_of_tendsto_of_frequently tendsto_const_nhds t
    refine h.mono fun n w => ?_
    rw [value,← div_eq_inv_mul,le_div_iff₀ w.1]
    exact w.2
  intro p
  refine ⟨u 2/2,half_pos p,Eventually.frequently ?_⟩
  filter_upwards [inc.tendsto_atTop.eventually (L.fits 1 one_pos),
    t.eventually (lt_mem_nhds (half_lt_self p))] with n h w
  have z : 0 ≤ unit L (φ n) := raw_nn L (le_trans (by decide) h.1) h.2
  have v : 0 < unit L (φ n) := by
    rcases z.eq_or_lt with e|e
    · simp [value,← e] at w
      linarith
    exact e
  rw [value,← div_eq_inv_mul,lt_div_iff₀ v] at w
  exact ⟨v,w.le⟩

#print axioms profile_mid
#print axioms all_live
#print axioms nonzero
end Channel
end ObliqueWilson.Time.Staple.Radius
