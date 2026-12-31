import Thermal.RankRate

/-! Passing from side 2s to arbitrary larger volumes costs at most
their volume. In the presence of decay this puts the entire counting
function below one exponential with logarithmic slope. -/

namespace GapChain.Thermal
open Filter ShortSteps
noncomputable section

theorem volume_bound {T : TorusData} {s L : ℕ} (hs : 3 ≤ s) (hL : 2*s ≤ L) :
    logTrace (T.spectrum (cube L)) s ≤ (L:ℝ)^3 * T.seed s := by
  have hh := log_cube T hs (by omega : s < 2*s) hL
  push_cast at hh
  rw [show 2*(s:ℝ)-s = s by ring] at hh
  have hu : (1:ℝ) ≤ s := by exact_mod_cast (show 1 ≤ s by omega)
  exact hh.trans (mul_le_mul (pow_le_pow_left₀ (by positivity)
    (div_le_self (Nat.cast_nonneg _) hu) 3) (logTrace_bound ..).2
      (logTrace_bound ..).1 (by positivity))

theorem volume_rank {T : TorusData} {r : ℝ} {s L : ℕ} (hs : 3 ≤ s)
    (hL : 2*s ≤ L) (hx : (L:ℝ)^3 ≤ Real.exp (r*s))
    (he : 71*T.seed s ≤ Real.exp (-r*s)) :
    RankBound (T.spectrum (cube L)) s := by
  have hh := mul_le_mul hx he (by linarith [seed_nonneg T s]) (Real.exp_pos _).le
  rw [← Real.exp_add,show r*s + -r*s = 0 by ring,Real.exp_zero] at hh
  have hv := volume_bound (T := T) hs hL
  have hu := trace_small hv (by linarith)
  exact rank_of_half hs (by linarith)

def logTime (r : ℝ) (L : ℕ) : ℕ := ⌈3*Real.log L/r⌉₊

theorem log_time {r : ℝ} (hr : 0 < r) {L s : ℕ} (hL : 0 < L) :
    logTime r L ≤ s ↔ (L:ℝ)^3 ≤ Real.exp (r*s) := by
  have hp : (0:ℝ) < L := by exact_mod_cast hL
  rw [logTime,Nat.ceil_le,div_le_iff₀ hr,← Real.log_le_iff_le_exp (by positivity),
    Real.log_pow,mul_comm (s:ℝ)]
  norm_num

theorem log_rank {T : TorusData} {r : ℝ} (hr : 0 < r) (hf : HasSeedRate T r) :
    ∀ᶠ n : ℕ in atTop, RankBound (T.spectrum (cube (2*n))) (logTime r (2*n)) := by
  obtain ⟨N,hN⟩ := eventually_atTop.mp ((eventually_ge_atTop 3).and (propagate_rate hr hf))
  obtain ⟨M,hM⟩ := exists_nat_gt (Real.exp (r*N))
  filter_upwards [eventually_ge_atTop N,eventually_ge_atTop M] with n hn hm
  obtain ⟨hn',_,he⟩ := hN n hn
  let s := logTime r (2*n)
  have hx : (↑(2*n:ℕ):ℝ)^3 ≤ Real.exp (r*s) :=
    (log_time hr (show 0 < 2*n by omega)).mp le_rfl
  have hs : N ≤ s := by
    by_contra! h
    have ho := (log_time hr (show 0 < 2*n by omega)).mp (show s ≤ N from h.le)
    have hp : (1:ℝ) ≤ ↑(2*n:ℕ) := by exact_mod_cast (show 1 ≤ 2*n by omega)
    have hu : (M:ℝ) ≤ ↑(2*n:ℕ) := by exact_mod_cast (show M ≤ 2*n by omega)
    exact hM.not_ge (hu.trans ((le_self_pow₀ hp (by decide : 3 ≠ 0)).trans ho))
  obtain ⟨hs',_,hh⟩ := hN s hs
  rcases le_total s n with h|h
  · exact volume_rank hs' (by omega) hx hh
  · have hu := Real.exp_le_one_iff.mpr
      (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hr.le) (Nat.cast_nonneg (α := ℝ) n))
    apply rank_of_half hs'
    refine ((T.spectrum (cube (2*n))).thermal_antitone hn' h).trans ?_
    change T.seed n ≤ _
    linarith

#print axioms volume_bound
#print axioms volume_rank
#print axioms log_time
#print axioms log_rank
end
end GapChain.Thermal
