import Thermal.Propagation

/-! Exchange time with one side at a time. The gap b−t in the
denominator can be a single lattice spacing. -/

namespace GapChain.Thermal
open Filter
noncomputable section

def logTrace (B : BoxSpectrum) (t : ℕ) := Real.log (1 + B.thermal t)

theorem logTrace_bound (B : BoxSpectrum) (t : ℕ) :
    0 ≤ logTrace B t ∧ logTrace B t ≤ B.thermal t := by
  have h := B.thermal_nonneg t
  exact ⟨Real.log_nonneg (by linarith),by
    unfold logTrace
    linarith [Real.log_le_sub_one_of_pos (by linarith : 0 < 1 + B.thermal t)]⟩

theorem trace_small {B : BoxSpectrum} {t : ℕ} {x : ℝ}
    (hx : logTrace B t ≤ x) (hu : x ≤ 1/2) : B.thermal t ≤ 2*x := by
  have hx' := (logTrace_bound B t).1.trans hx
  have hf := (Real.log_le_iff_le_exp (by linarith [B.thermal_nonneg t] :
    0 < 1 + B.thermal t)).mp hx
  have hv := (Real.exp_bound_div_one_sub_of_interval hx' (by linarith)).trans
    (show 1 / (1-x) ≤ 1 + 2*x by
      rw [div_le_iff₀ (by linarith)]
      nlinarith)
  linarith

theorem log_side (T : TorusData) (R : Box) (hR : R.Valid) (i : Axis)
    {t b L : ℕ} (ht : 3 ≤ t) (hb : t < b) (hL : b ≤ L) :
    logTrace (T.spectrum (R.replace i L)) t ≤
      L / ((b:ℝ) - t) * logTrace (T.spectrum (R.replace i b)) t := by
  have eq (x : ℕ) (hx : 3 ≤ x) :
      logTrace (T.spectrum (R.replace i x)) t = (T.pair R hR i).g t x := by
    unfold logTrace
    rw [← T.pair_thermal R hR i hx, PairWeight.thermal, add_comm 1, sub_add_cancel, Real.log_exp]
  rw [eq L (by omega),eq b (by omega)]
  exact (T.pair R hR i).interpolate_log ht hb hL

theorem log_cube (T : TorusData) {t b L : ℕ}
    (ht : 3 ≤ t) (hb : t < b) (hL : b ≤ L) :
    logTrace (T.spectrum (cube L)) t ≤
      (L / ((b:ℝ) - t))^3 * logTrace (T.spectrum (cube b)) t := by
  let R : Box := ⟨L,b,b⟩
  let S : Box := ⟨L,L,b⟩
  let f := (L:ℝ) / (b-t:ℝ)
  have hp : 0 ≤ f := div_nonneg (Nat.cast_nonneg _) (sub_nonneg.mpr (by exact_mod_cast hb.le))
  have h₁ : logTrace (T.spectrum R) t ≤ f * logTrace (T.spectrum (cube b)) t :=
    log_side T (cube b) ⟨by dsimp [cube]; omega,by dsimp [cube]; omega,by dsimp [cube]; omega⟩ .x ht hb hL
  have h₂ : logTrace (T.spectrum S) t ≤ f * logTrace (T.spectrum R) t :=
    log_side T R ⟨by dsimp [R]; omega,by dsimp [R]; omega,by dsimp [R]; omega⟩ .y ht hb hL
  have h₃ : logTrace (T.spectrum (cube L)) t ≤ f * logTrace (T.spectrum S) t :=
    log_side T S ⟨by dsimp [S]; omega,by dsimp [S]; omega,by dsimp [S]; omega⟩ .z ht hb hL
  exact (h₃.trans (mul_le_mul_of_nonneg_left
    (h₂.trans (mul_le_mul_of_nonneg_left h₁ hp)) hp)).trans_eq (by unfold f; ring)

theorem to_seed (T : TorusData) {t : ℕ} (ht : 3 ≤ t) :
    logTrace (T.spectrum (cube (2*t))) t ≤
      8 * (t:ℝ)^3 * (T.spectrum (cube (t+1))).thermal t := by
  refine (log_cube T ht (b := t+1) (L := 2*t) (by omega) (by omega)).trans ?_
  push_cast
  rw [add_sub_cancel_left, div_one, mul_pow]
  norm_num
  exact mul_le_mul_of_nonneg_left (logTrace_bound ..).2 (by positivity)

#print axioms logTrace_bound
#print axioms trace_small
#print axioms log_side
#print axioms log_cube
#print axioms to_seed
end
end GapChain.Thermal
