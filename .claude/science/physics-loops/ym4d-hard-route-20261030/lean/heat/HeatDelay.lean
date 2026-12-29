import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/-!
# A spatially averaged detector and a dyadic heat bound

The analytic inputs are explicit in `SphereDisk`. The proof starts with
an arbitrary decreasing sequence of nonnegative logarithmic excesses.
Entry zero is the undamped norm, entry n + 1 uses time 2^n.
-/

noncomputable section
namespace HeatDelay

/-- Recent differences, with a discount larger than 1/√2. -/
def memory (z : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | n + 1 => (3 / 4) * memory z n + (z n - z (n+1))

def total (z : ℕ → ℝ) (n : ℕ) : ℝ := z n + memory z n

variable {z : ℕ → ℝ} {B : ℝ} {start : ℕ}

theorem memory_nonneg (hz : Antitone z) (n : ℕ) : 0 ≤ memory z n := by
  induction n with
  | zero => exact le_rfl
  | succ n ih =>
    rw [memory]
    exact add_nonneg (by positivity) (sub_nonneg.mpr (hz (Nat.le_succ n)))

theorem drop_le (hz : Antitone z) (n : ℕ) :
    z n - z (n+1) ≤ memory z (n+1) := by
  rw [memory]
  exact le_add_of_nonneg_left (mul_nonneg (by norm_num) (memory_nonneg hz n))

theorem change (z : ℕ → ℝ) (n : ℕ) :
    total z n - total z (n+1) = memory z n / 4 := by
  unfold total
  rw [memory]
  ring

theorem total_antitone (hz : Antitone z) : Antitone (total z) := by
  apply antitone_nat_of_succ_le
  intro n
  linarith only [change z n, memory_nonneg hz n]

/-- For all allowed radius ratios u, a translate has detector expectation
a bounded by the mean energy estimate. Low detector response gives the
analytic disk estimate on that translate. ρ is the minimum radius ratio. -/
def SphereDisk (z : ℕ → ℝ) (B : ℝ) (start : ℕ) : Prop :=
  ∀ n ≥ start, ∃ ρ : ℝ, ρ * (2 * B * Real.sqrt (1 + z 0)) ≤ 1 ∧
    ∀ u : ℝ, 0 < u → ρ ≤ u → u ≤ 1 →
      ∃ a : ℝ, a ^ 2 ≤ (B * u) ^ 2 * (1 + (z n - z (n+1))) ∧
        (a ≤ 1/2 → u * z (n+1) ≤ B * (1 + memory z (n+1)))

theorem optimize (hz : Antitone z) (hp : ∀ n, 0 ≤ z n) (hB : 1 ≤ B)
    (h : SphereDisk z B start) (n : ℕ) (hn : start ≤ n) :
    let D := memory z (n+1)
    z (n+1) ≤ 2 * B^2 * (1+D) * Real.sqrt (1+D) := by
  intro D
  have hd : 0 ≤ D := memory_nonneg hz _
  have hd0 : D ≤ z 0 := by
    have ht := total_antitone hz (Nat.zero_le (n+1))
    change z (n+1) + D ≤ z 0 + 0 at ht
    linarith only [ht, hp (n+1)]
  let x := Real.sqrt (1+D)
  have hx : 1 ≤ x := Real.le_sqrt_of_sq_le (by linarith)
  have hsq : x^2 = 1 + D := Real.sq_sqrt (by linarith)
  let b := 2 * B * x
  have hb : 1 ≤ b := one_le_mul_of_one_le_of_one_le (by linarith) hx
  have hb' : 0 < b := by linarith
  obtain ⟨ρ, hρ, htest⟩ := h n hn
  have hmin : ρ ≤ 1/b := by
    apply (le_div_iff₀ hb').mpr
    by_cases lo : 0 ≤ ρ
    · exact (mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_left (Real.sqrt_le_sqrt (add_le_add_right hd0 1))
          (by linarith : 0 ≤ 2*B)) lo).trans hρ
    · exact (mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge lo) hb'.le).trans zero_le_one
  obtain ⟨a, ha, hc⟩ := htest (1/b) (by positivity) hmin
    ((div_le_iff₀ hb').mpr (by linarith))
  have ha' : a^2 ≤ (1/2 : ℝ)^2 := by
    calc
      _ ≤ (B * (1/b))^2 * (1+D) :=
        ha.trans (mul_le_mul_of_nonneg_left (by linarith only [drop_le hz n]) (sq_nonneg _))
      _ = (1/2 : ℝ)^2 := by
        rw [← hsq]
        have hx' : 0 < x := by linarith
        have hB' : 0 < B := by linarith
        dsimp [b]
        field_simp
  have hsmall := hc (le_of_pow_le_pow_left₀ (by decide) (by norm_num) ha')
  calc
    _ = b * (1/b * z (n+1)) := by field_simp
    _ ≤ b * (B * (1+D)) := mul_le_mul_of_nonneg_left hsmall hb'.le
    _ = _ := by unfold b x; ring

/-- A numerical bound on the cost of one large step. -/
theorem large_step (hz : Antitone z) (hp : ∀ n, 0 ≤ z n) (hB : 1 ≤ B)
    (h : SphereDisk z B start) (n : ℕ) (hn : start ≤ n)
    (high : 8 * B^2 < z (n+1)) :
    (total z (n+1))^2 ≤ (4608 * B^4) * (total z (n+1) - total z (n+2))^3 := by
  let D := memory z (n+1)
  let x := Real.sqrt (1+D)
  have hd : 0 ≤ D := memory_nonneg hz _
  have hx : 1 ≤ x := Real.le_sqrt_of_sq_le (by linarith)
  have hsq : x^2 = 1 + D := Real.sq_sqrt (by linarith)
  have hu : z (n+1) ≤ 2 * B^2 * (1+D) * x := optimize hz hp hB h n hn
  have hlarge : 1 < D := by
    by_contra! small
    have hxl : x ≤ 2 := by nlinarith
    have pair := mul_le_mul (show 1+D ≤ 2 by linarith) hxl
      (by linarith : 0 ≤ x) (by norm_num)
    nlinarith only [hu, high, mul_le_mul_of_nonneg_left pair (sq_nonneg B)]
  have factor : 1 ≤ B^2 * x := one_le_mul_of_one_le_of_one_le (one_le_pow₀ hB) hx
  have hbnd : total z (n+1) ≤ 3 * B^2 * (1+D) * x := by
    change z (n+1) + D ≤ _
    nlinarith only [hu, mul_le_mul_of_nonneg_right factor (show 0 ≤ 1+D by linarith)]
  rw [change z (n+1)]
  calc
    _ ≤ (3 * B^2 * (1+D) * x)^2 :=
      pow_le_pow_left₀ (add_nonneg (hp _) hd) hbnd 2
    _ = 9 * B^4 * (1+D)^3 := by rw [mul_pow _ x, hsq]; ring
    _ ≤ 9 * B^4 * (2*D)^3 := mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (by linarith) (by linarith) 3) (by positivity)
    _ = _ := by unfold D; ring

/-- Backwards comparison with a cubic, including a step of arbitrary size. -/
private theorem cubic_step {p t k : ℝ} (hk : 1 ≤ k) (h : k^3 ≤ 343*t)
    (hle : t ≤ p) (hs : p^2 ≤ (p-t)^3) :
    (k+1)^3 ≤ 343*p := by
  have hk0 : 0 ≤ k := by linarith
  have hp : k^3 ≤ 343*p := by linarith
  have haux : (k^2)^3 ≤ (49*(p-t))^3 := by
    calc
      _ = (k^3)^2 := by ring
      _ ≤ (343*p)^2 := pow_le_pow_left₀ (by positivity) hp 2
      _ = 343^2 * p^2 := by ring
      _ ≤ 343^2 * (p-t)^3 := mul_le_mul_of_nonneg_left hs (by norm_num)
      _ = _ := by ring
  have hdrop : k^2 ≤ 49*(p-t) :=
    le_of_pow_le_pow_left₀ (by decide) (by linarith) haux
  nlinarith only [hk, h, hdrop, sq_nonneg (k-1)]

/-- A high reading after m steps requires a cubic initial excess.
This also allows an arbitrarily long prefix before the radius is usable. -/
theorem cost (hz : Antitone z) (hp : ∀ n, 0 ≤ z n) (hB : 1 ≤ B)
    (h : SphereDisk z B start) (m : ℕ)
    (high : 8 * B^2 < z (start + m + 1)) :
    ((m : ℝ) + 1)^3 ≤ 343 * (4608 * B^4) * z 0 := by
  let K := 4608 * B^4
  have hK : 1 ≤ K := by
    have : 1 ≤ B^4 := one_le_pow₀ hB
    dsimp [K]
    linarith
  have hK0 : 0 ≤ K := by linarith
  have aux (k n : ℕ) (hn : start ≤ n) (he : n + k = start + m) :
      ((k : ℝ) + 1)^3 ≤ 343 * (K * total z (n+1)) := by
    induction k generalizing n with
    | zero =>
      have hh : 8 * B^2 < z (n+1) := by simpa [← he] using high
      have h1 : 1 ≤ total z (n+1) := by
        unfold total
        linarith only [memory_nonneg hz (n+1), hh, show 1 ≤ B^2 from one_le_pow₀ hB]
      have h2 := one_le_mul_of_one_le_of_one_le hK h1
      norm_num
      linarith
    | succ k ih =>
      have h1 := ih (n+1) (Nat.le.step hn) (by omega)
      have hh : 8 * B^2 < z (n+1) :=
        high.trans_le (hz (by omega))
      have h2 := large_step hz hp hB h n hn hh
      rw [Nat.cast_add_one]
      apply cubic_step (by linarith [Nat.cast_nonneg (α := ℝ) k]) h1
      · exact mul_le_mul_of_nonneg_left (total_antitone hz (Nat.le_succ _)) hK0
      · rw [← mul_sub, mul_pow K _ 2, mul_pow K _ 3]
        calc
          _ ≤ K^2 * (K * (total z (n+1) - total z (n+2))^3) :=
            mul_le_mul_of_nonneg_left h2 (sq_nonneg K)
          _ = _ := by ring
  have hfinal := aux m start le_rfl rfl
  have ht : total z (start+1) ≤ z 0 := by
    simpa [total, memory] using total_antitone hz (Nat.zero_le (start+1))
  rw [mul_assoc]
  exact hfinal.trans (mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_left ht hK0) (by norm_num))

/-- The delay in doublings is bounded by a cube root. -/
theorem delay (hz : Antitone z) (hp : ∀ n, 0 ≤ z n) (hB : 1 ≤ B)
    (h : SphereDisk z B start) (m : ℕ)
    (hwait : 343 * (4608 * B^4) * z 0 < ((m : ℝ) + 1)^3) :
    ∀ n ≥ start + m + 1, z n ≤ 8 * B^2 := by
  intro n hn
  by_contra! hgt
  exact hwait.not_ge (cost hz hp hB h m (hgt.trans_le (hz hn)))

#print axioms HeatDelay.optimize
#print axioms HeatDelay.large_step
#print axioms HeatDelay.cost
#print axioms HeatDelay.delay

end HeatDelay
