import WilsonSliceContrastLoss

/-!
Even periods arbitrarily large compared with the separation
cannot force a vanishing loss relative to the earlier signal
for all reversible transfers with positive entries.
-/
noncomputable section
open Matrix
namespace ObliqueWilson.Time.Contrast
open Filter Topology

variable {r : ℝ} (p : 0 < r) (h : r < 1/2)
include p h

theorem opposite {H b : ℕ} (pb : 0 < b) (bh : b < H) :
    keep r H b 0 = signal r H b := by
  have t := formula p h pb bh (s:=0) (by omega)
  have z := denom (pow_pos p H) (small p h (by omega : 0 < H))
  simpa [retained,← mul_assoc,show 1-4*r^H*r^H=1-4*(r^H)^2 by ring,z.ne'] using t

theorem obstruction {δ : ℝ} (d : δ < 1) :
    ∀ᶠ a : ℕ in atTop, ∀ H : ℕ, 2*a < H →
      0 < signal r H a ∧ signal r H a = signal r H (2*a) ∧
      δ * signal r H a < loss r H (2*a) a := by
  have t : Tendsto (fun a : ℕ => (r^2)^a) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (sq_nonneg _) (pow_lt_one₀ p.le (by linarith) (by decide))
  filter_upwards [eventually_ge_atTop 1,t.eventually (gt_mem_nhds (sub_pos.mpr d))]
    with a pa smallPower
  intro H ha
  have y : 0 < signal r H a := by
    rw [signal_eq r pa (by omega),norm_eq r (by omega)]
    positivity
  have e : signal r H a = signal r H (2*a) := by
    rw [signal_eq r pa (by omega),signal_eq r (by omega : 0 < 2*a) ha]
  refine ⟨y,e,?_⟩
  have k : δ < 1-r^(2*a) := by rw [pow_mul]; linarith only [smallPower]
  refine (mul_lt_mul_of_pos_right k y).trans ?_
  rw [e]
  exact loss_floor p h (by omega) ha (by omega) pa

theorem vanishes :
    Tendsto (fun H : ℕ => 2*r^(2*H) / norm r H) atTop (𝓝 0) := by
  have t : Tendsto (fun H : ℕ => (r^2)^H) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (sq_nonneg _) (pow_lt_one₀ p.le (by linarith) (by decide))
  have a := ((t.const_mul 2).div ((t.const_mul 2).const_add 1) (by norm_num))
  simp only [mul_zero,add_zero,zero_div] at a
  apply a.congr'
  filter_upwards [eventually_ge_atTop 1] with H hH
  simp only [Pi.div_apply,norm_eq r hH,pow_mul]

#print axioms opposite
#print axioms obstruction
#print axioms vanishes
end ObliqueWilson.Time.Contrast
