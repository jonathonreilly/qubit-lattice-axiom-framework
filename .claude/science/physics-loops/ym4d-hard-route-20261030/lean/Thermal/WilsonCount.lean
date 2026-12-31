import Thermal.Aspect
import Thermal.Counting

/-! The cutoff in the counting test is finite at every coupling and size.
Only the very short trace uses the Wilson action. -/

namespace GapChain.Thermal
open Filter Wilson Wilson.Assembly
noncomputable section

theorem top_lower {β : ℝ} (hβ : 0 < β) {L : ℕ} (hL : 3 ≤ L) :
    -6 * β * (L:ℝ)^3 ≤ Real.log ((torusData β hβ).spectrum (cube L)).top := by
  have hv : (cube L).Valid := ⟨hL,hL,hL⟩
  apply ge_of_tendsto ((torusData β hβ).spectrum (cube L)).log_weight_limit
  filter_upwards [eventually_ge_atTop 3] with a ha
  rw [torusData_weight _ _ _ hv ha, le_div_iff₀ (by
    exact_mod_cast (show 0 < a by omega) : (0:ℝ) < a)]
  have h := log_lower β (cube L) hv .x a L ha hL
  change -6*β*((L:ℝ)*L)*a*L ≤ Real.log (Z β a (cube L)) at h
  exact le_trans (by ring_nf; exact le_rfl) h

theorem third_trace {β : ℝ} (hβ : 0 < β) {L : ℕ} (hL : 3 ≤ L) :
    1 + ((torusData β hβ).spectrum (cube L)).thermal 3 ≤
      Real.exp (18*β*(L:ℝ)^3) := by
  let B := (torusData β hβ).spectrum (cube L)
  have hz : Real.log (B.weight 3) ≤ 0 := by
    unfold B
    rw [torusData_weight _ _ _ ⟨hL,hL,hL⟩ le_rfl]
    exact Real.log_nonpos (Z_bounds β hβ _ _).1.le (Z_bounds β hβ _ _).2
  rw [B.log_weight] at hz
  push_cast at hz
  have ht : -6 * β * (L:ℝ)^3 ≤ Real.log B.top := top_lower hβ hL
  apply (Real.log_le_iff_le_exp (by linarith [B.thermal_nonneg 3] :
    0 < 1 + B.thermal 3)).mp
  linarith

def gridSize (β : ℝ) (t : ℕ) := ⌈288*β+2⌉₊ * t^3

def Grid {β : ℝ} (hβ : 0 < β) (t : ℕ) (w : ℝ) :=
  CountAt ((torusData β hβ).spectrum (cube (t+1))) t (gridSize β t) w

theorem grid_trace {β : ℝ} {hβ : 0 < β} {t : ℕ} (ht : 6 ≤ t) {w : ℝ}
    (h : Grid hβ t w) :
    ((torusData β hβ).spectrum (cube (t+1))).thermal t ≤
      Real.exp (-(t:ℝ)^3) + ↑⌈288*β+2⌉₊ * (t:ℝ)^3*w := by
  have he : 18*β*((↑(t+1:ℕ):ℝ))^3 ≤ 144*β*(t:ℝ)^3 := by
    have hu : (↑(t+1:ℕ):ℝ) ≤ 2*t := by exact_mod_cast (show t+1 ≤ 2*t by omega)
    refine le_trans (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) hu 3)
      (by positivity)) ?_
    exact le_of_eq (by ring)
  refine (trace_of_count ht h).trans (add_le_add ?_ (le_of_eq (by unfold gridSize; push_cast; ring)))
  have hh := third_trace hβ (show 3 ≤ t+1 by omega)
  refine (mul_le_mul_of_nonneg_left (le_trans (le_add_of_nonneg_left zero_le_one) hh)
    (Real.exp_pos _).le).trans ?_
  rw [← Real.exp_add, Real.exp_le_exp]
  unfold gridSize
  push_cast at he ⊢
  linarith only [he, mul_le_mul_of_nonneg_right (Nat.le_ceil (288*β+2))
    (pow_nonneg (Nat.cast_nonneg (α := ℝ) t) 3)]

theorem grid_cross {β : ℝ} {hβ : 0 < β} {t : ℕ} (ht : 6 ≤ t) {w : ℝ}
    (h : Grid hβ t w) :
    logTrace ((torusData β hβ).spectrum (cube (2*t))) t ≤
      8 * (t:ℝ)^3 * (Real.exp (-(t:ℝ)^3) + ↑⌈288*β+2⌉₊ * (t:ℝ)^3*w) :=
  (to_seed _ (by omega : 3 ≤ t)).trans
    (mul_le_mul_of_nonneg_left (grid_trace ht h) (by positivity))

#print axioms top_lower
#print axioms third_trace
#print axioms grid_trace
#print axioms grid_cross
end
end GapChain.Thermal
