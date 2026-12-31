import Thermal.WilsonCount
import Thermal.Extremum

/-! One finite list of counting inequalities on the side t+1.
The surplus factor 2 gives a strictly positive rate even at r=0. -/

namespace GapChain.Thermal
open Filter Wilson.Assembly
noncomputable section

def allowance (β : ℝ) (t : ℕ) (r : ℝ) :=
  Real.exp (-r*t) / (2097152 * (↑⌈288*β+2⌉₊:ℝ) * (t:ℝ)^6)

def Pass {β : ℝ} (hβ : 0 < β) (t : ℕ) (r : ℝ) :=
  Grid hβ t (allowance β t r)

theorem budget_tail {t : ℕ} (ht : 800 ≤ t) {r : ℝ} (hr : r ≤ (t:ℝ)^2/2) :
    8 * (t:ℝ)^3 * Real.exp (-(t:ℝ)^3) ≤ Real.exp (-r*t) / 131072 := by
  have ht' : (800:ℝ) ≤ t := by exact_mod_cast ht
  have hp := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 800) ht' 3
  have hs : (t:ℝ)^3/4 ≤ Real.exp ((t:ℝ)^3/4) := by
    linarith [Real.add_one_le_exp ((t:ℝ)^3/4)]
  have hsq := pow_le_pow_left₀ (by positivity) hs 2
  rw [← Real.exp_nat_mul] at hsq
  push_cast at hsq
  have hx : 131072 * (8 * (t:ℝ)^3) ≤ Real.exp (2*((t:ℝ)^3/4)) :=
    le_trans (by
      have hv := mul_le_mul_of_nonneg_right hp (pow_nonneg (Nat.cast_nonneg (α := ℝ) t) 3)
      linarith only [hv, pow_nonneg (Nat.cast_nonneg (α := ℝ) t) 3]) hsq
  rw [le_div_iff₀' (by norm_num), ← mul_assoc]
  refine (mul_le_mul_of_nonneg_right hx (Real.exp_pos _).le).trans ?_
  rw [← Real.exp_add,Real.exp_le_exp]
  linarith only [mul_le_mul_of_nonneg_right hr (Nat.cast_nonneg (α := ℝ) t)]

theorem pass_seed {β : ℝ} {hβ : 0 < β} {t : ℕ} (ht : 800 ≤ t)
    {r : ℝ} (hr : 0 ≤ r) (hu : r ≤ (t:ℝ)^2/2) (hp : Pass hβ t r) :
    20164 * (torusData β hβ).seed t ≤ Real.exp (-r*t) / 2 := by
  have ht' : (0:ℝ) < t := by exact_mod_cast (show 0 < t by omega)
  have hb : (0:ℝ) < ↑⌈288*β+2⌉₊ :=
    lt_of_lt_of_le (by positivity) (Nat.le_ceil _)
  have he : 8 * (t:ℝ)^3 * (↑⌈288*β+2⌉₊ * (t:ℝ)^3 * allowance β t r) =
      Real.exp (-r*t) / 262144 := by
    unfold allowance
    field_simp
    ring
  have hg : logTrace ((torusData β hβ).spectrum (cube (2*t))) t ≤
      Real.exp (-r*t) / 80656 := by
    refine (grid_cross (by omega : 6 ≤ t) hp).trans ?_
    rw [mul_add,he]
    linarith [budget_tail ht hu,Real.exp_pos (-r*t)]
  have hx := Real.exp_le_one_iff.mpr
    (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hr) ht'.le)
  have hs := trace_small hg (by linarith)
  change 20164 * ((torusData β hβ).spectrum (cube (2*t))).thermal t ≤ _
  linarith

theorem pass_rate {β : ℝ} {hβ : 0 < β} {t : ℕ} (ht : 800 ≤ t)
    {r : ℝ} (hr : 0 ≤ r) (hu : r ≤ (t:ℝ)^2/2) (hp : Pass hβ t r) :
    HasSeedRate (torusData β hβ) (r + Real.log 2 / t) := by
  have ht' : (0:ℝ) < t := by exact_mod_cast (show 0 < t by omega)
  refine ⟨t,ht,(pass_seed ht hr hu hp).trans_eq ?_⟩
  rw [neg_mul (r + _), add_mul, div_mul_cancel₀ _ ht'.ne', neg_add, ← neg_mul,
    Real.exp_add,Real.exp_neg (Real.log _),Real.exp_log (by norm_num : (0:ℝ) < 2),div_eq_mul_inv]

theorem pass_best {β : ℝ} {hβ : 0 < β} (hb : BddAbove (rates (torusData β hβ)))
    {t : ℕ} (ht : 800 ≤ t) {r : ℝ} (hr : 0 ≤ r) (hu : r ≤ (t:ℝ)^2/2)
    (hp : Pass hβ t r) : r < best (torusData β hβ) := by
  have ht' : (0:ℝ) < t := by exact_mod_cast (show 0 < t by omega)
  have hlt : r < r + Real.log 2 / t :=
    lt_add_of_pos_right _ (div_pos (Real.log_pos (by norm_num)) ht')
  exact hlt.trans_le (le_csSup hb (show _ ∈ rates (torusData β hβ) from
    Or.inr ⟨hr.trans_lt hlt,pass_rate ht hr hu hp⟩))

#print axioms budget_tail
#print axioms pass_seed
#print axioms pass_rate
#print axioms pass_best
end
end GapChain.Thermal
