import WilsonTimeRank

/-!
Explicit dependence on β and rank, with all separations allowed.
The necessary condition on normalization uses a single nonzero
matched transverse pair.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Real Filter Topology
namespace ObliqueWilson.Time.Pressure
open Fold

variable {r N : ℕ} [NeZero N] (hr : 2 ≤ r) {β : ℝ} (bp : 0 < β)

def allowance (r : ℕ) (β : ℝ) :=
  768*(r:ℝ)*(1+3*r) + 128*(r:ℝ)^2 * log (2*β+3)

include bp
theorem su_estimate (y : Site N) :
    β * |pair (specialUnitary r hr) β y| ≤ allowance r β := by
  let m := ⌈β⌉₊
  have a : β ≤ (m : ℝ) := Nat.le_ceil β
  have mp : 0 < m := Nat.ceil_pos.mpr bp
  have ml : (m:ℝ) < β+1 := Nat.ceil_lt_add_one bp.le
  have := Grid.second hr
  let d := Grid.delta r m
  have dp : 0 < d := Grid.delta_pos hr mp
  have e := estimate (su_cont r hr) (su_bound r hr) bp (Grid.four hr d)
    (by positivity) (Grid.opened _ _) (Grid.contains dp) y
  have x : β * (256*((1+3*r)*d)) ≤ 768*(r:ℝ)*(1+3*r) := by
    refine (mul_le_mul_of_nonneg_right a (by positivity : (0:ℝ) ≤ 256*((1+3*r)*d))).trans_eq ?_
    unfold d Grid.delta
    field_simp
    ring
  have g := Grid.price hr mp
  have q : log (2*m+1) ≤ log (2*β+3) :=
    Real.log_le_log (by positivity) (by linarith only [ml])
  apply (mul_le_mul_of_nonneg_left e bp.le).trans
  rw [mul_sub,mul_div_cancel₀ _ bp.ne',allowance]
  unfold d at *
  linarith only [x,g,mul_le_mul_of_nonneg_left q (sq_nonneg (r:ℝ))]

omit bp [NeZero N] in
theorem necessary {ι : Type*} {l : Filter ι}
    (u : ι → Cutoff) (y : ∀ i, Site (periodN (u i))) (w : ι → ℝ)
    (cold : ∀ᶠ i in l, 0 < (u i).beta) {z : ℝ} (zp : 0 < z)
    (h : Tendsto (fun i => w i^2 * pair (specialUnitary r hr) (u i).beta (y i)) l (𝓝 z)) :
    ∀ᶠ i in l, (u i).beta * (z/2) < w i^2 * allowance r (u i).beta := by
  filter_upwards [h.eventually (lt_mem_nhds (half_lt_self zp)),cold] with i b p
  have e := mul_le_mul_of_nonneg_left (le_abs_self (pair (specialUnitary r hr) (u i).beta (y i)))
    (sq_nonneg (w i))
  have t := mul_le_mul_of_nonneg_left (su_estimate hr p (y i)) (sq_nonneg (w i))
  rw [mul_left_comm] at t
  exact lt_of_lt_of_le (mul_lt_mul_of_pos_left (lt_of_lt_of_le b e) p) t

#print axioms su_estimate
#print axioms necessary
end ObliqueWilson.Time.Pressure
