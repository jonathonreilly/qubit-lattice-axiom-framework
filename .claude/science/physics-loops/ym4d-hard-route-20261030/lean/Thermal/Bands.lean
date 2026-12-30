import Thermal.Window
import ShortSteps.Passage

/-! Count the bands of derivative orders that cannot be uniformly suppressed. -/

namespace GapChain.Thermal
open Set Finset
open scoped ContDiff
noncomputable section

def Hit (f : ℝ → ℝ) (k : ℕ) (a : ℝ) : Prop :=
  1/2000 < a ∧ f a = level k ∧ ∀ x, 0 < x → x < a → f x < level k

def Spike (f : ℝ → ℝ) (B R : ℝ) (k : ℕ) : Prop :=
  ∃ y, 0 < y ∧ y ≤ B ∧ f y ≤ level k ∧
    ((k : ℝ) / (128*R))^k < iteratedDeriv k f y

theorem hit_before {f : ℝ → ℝ} {k : ℕ} {a b : ℝ} (ha : Hit f k a)
    (hb : 0 < b) (hv : level k ≤ f b) : a ≤ b :=
  le_of_not_gt fun h => (ha.2.2 b hb h).not_ge hv

theorem hit_le {f : ℝ → ℝ} {k : ℕ} {a b : ℝ} (ha : Hit f k a)
    (hb : 0 < b) (hle : b ≤ a) : f b ≤ level k := by
  rcases hle.eq_or_lt with rfl | h
  · exact ha.2.1.le
  · exact (ha.2.2 b hb h).le

theorem hit_strict {f : ℝ → ℝ} {i j : ℕ} {a b : ℝ}
    (ha : Hit f j a) (hb : Hit f i b) (h : i < j) : a < b := by
  by_contra! he
  have hh := hit_le ha (by linarith [hb.1]) he
  rw [hb.2.1] at hh
  exact (level_anti h).not_ge hh

-- The same contact interval works for all orders in [m,2m].
theorem band_spikes {f : ℝ → ℝ} (hf : ContDiff ℝ ∞ f) (hp : ∀ x, 0 < x → 0 ≤ f x)
    {m : ℕ} (hm : 0 < m) {a b B R : ℝ}
    (ha : Hit f (4*m) a) (hb : Hit f m b) (hl : b ≤ B) (hd : b-a < a) (hr : b-a ≤ R)
    {k : ℕ} (hk : m ≤ k) (hk' : k ≤ 2*m) : Spike f B R k := by
  have hab := hit_strict ha hb (by omega)
  have hlv := (level_anti.antitone hk).trans hb.2.1.ge
  obtain ⟨t,hat,ht,ht'⟩ := ShortSteps.first_hit hf.continuous hab.le
    (ha.2.1.trans_lt (level_anti (by omega : k < 4*m))) hlv
  have htb : t ≤ b := le_of_not_gt fun h => (ht' b hab.le h).not_ge hlv
  have hs : ∀ y ∈ Icc (a - (t-a)) a, |f y| ≤ level (2*k) := by
    rintro y ⟨hy,hya⟩
    have hy' : 0 < y := by linarith
    rw [abs_of_nonneg (hp y hy')]
    exact (hit_le ha hy' hya).trans (level_anti.antitone (by omega))
  obtain ⟨y,⟨hy,hyt⟩,hv⟩ := peak hf hat (by linarith : t-a ≤ R) (hm.trans_le hk) hs ht.ge
  have hy' : 0 < y := by linarith
  refine ⟨y,hy',hyt.trans (htb.trans hl),?_,hv⟩
  rcases le_or_gt y a with hya | hay
  · exact (hit_le ha hy' hya).trans (level_anti.antitone (by omega))
  rcases hyt.eq_or_lt with rfl | hylt
  · exact ht.le
  · exact (ht' y hay.le hylt).le

def band (f : ℝ → ℝ) (B : ℝ) (m : ℕ) : Prop :=
  ∀ k : ℕ, m ≤ k → k ≤ 2*m → Spike f B 4 k

def missing (f : ℝ → ℝ) (B : ℝ) (p q : ℕ) : ℕ := by
  classical
  exact ((range q).filter fun i => ¬ band f B (4^(p+i))).card

-- Pay for wide intervals in length. Below 8, also charge the logarithm
-- to account for intervals too near zero to reflect around their left end.
def cost (x : ℝ) : ℝ := x + 8 * Real.log (min x 8)

theorem cost_step {a b : ℝ} (ha : 0 < a) (hab : a < b) :
    b-a ≤ cost b - cost a ∧ (a ≤ b-a → 4 ≤ cost b - cost a) := by
  have hlog := Real.log_le_log (lt_min ha (by norm_num)) (min_le_min_right 8 hab.le)
  unfold cost
  refine ⟨by linarith, fun h => ?_⟩
  by_cases hbig : 4 ≤ b-a
  · linarith
  rw [min_eq_left (by linarith : b ≤ 8), min_eq_left (by linarith : a ≤ 8)]
  have hm := Real.log_le_log (by positivity : 0 < 2*a) (by linarith : 2*a ≤ b)
  rw [Real.log_mul (by norm_num) ha.ne'] at hm
  linarith [Real.one_sub_inv_le_log_of_pos (by norm_num : (0:ℝ) < 2)]

theorem cost_total {a b B : ℝ} (ha : 1/2000 < a) (hb : 0 < b) (hl : b ≤ B) :
    cost b - cost a < B + 112 := by
  have h₁ := Real.log_le_log (lt_min hb (by norm_num)) (min_le_right b 8)
  have h₂ := Real.log_le_log (by norm_num : (0:ℝ) < 1/2000)
    (le_min ha.le (by norm_num : (1:ℝ)/2000 ≤ 8))
  have h₃ := Real.log_le_log (by norm_num : (0:ℝ) < 8/(1/2000))
    (by norm_num : (8 : ℝ)/(1/2000) ≤ 2^14)
  rw [Real.log_div (by norm_num) (by norm_num), Real.log_pow] at h₃
  push_cast at h₃
  unfold cost
  linarith [Real.log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 2)]

theorem count_missing {f : ℝ → ℝ} (hf : ContDiff ℝ ∞ f) (hp : ∀ x, 0 < x → 0 ≤ f x)
    {B : ℝ} {p q : ℕ} {t : ℕ → ℝ}
    (h : ∀ i, i ≤ q → Hit f (4^(p+i)) (t i) ∧ t i ≤ B) :
    4 * (missing f B p q : ℝ) < B + 112 := by
  classical
  have hsum : ∑ i ∈ range q, (if ¬ band f B (4^(p+i)) then (4:ℝ) else 0) ≤
      ∑ i ∈ range q, (cost (t i) - cost (t (i+1))) := by
    refine sum_le_sum fun i hi => ?_
    have hi' := mem_range.mp hi
    obtain ⟨hb,hl⟩ := h i hi'.le
    have ha := (h (i+1) hi').1
    rw [← Nat.add_assoc, pow_succ, mul_comm] at ha
    have hm : 0 < (4:ℕ)^(p+i) := by positivity
    have ht := hit_strict ha hb (by omega)
    have hc := cost_step (by linarith [ha.1] : 0 < t (i+1)) ht
    by_cases hn : ¬ band f B (4^(p+i))
    · rw [if_pos hn]
      by_contra! hu
      exact hn fun _ hk hk' => band_spikes hf hp hm ha hb hl
        (lt_of_not_ge fun he => hu.not_ge (hc.2 he)) (hc.1.trans hu.le) hk hk'
    · rw [if_neg hn]
      linarith [hc.1]
  rw [← sum_filter, sum_const, nsmul_eq_mul, mul_comm, sum_range_sub' (fun i => cost (t i))] at hsum
  obtain ⟨hb,hl⟩ := h 0 (by omega)
  exact hsum.trans_lt (cost_total (h q le_rfl).1.1 (by linarith [hb.1]) hl)

#print axioms hit_before
#print axioms hit_le
#print axioms hit_strict
#print axioms band_spikes
#print axioms cost_step
#print axioms cost_total
#print axioms count_missing
end
end GapChain.Thermal
