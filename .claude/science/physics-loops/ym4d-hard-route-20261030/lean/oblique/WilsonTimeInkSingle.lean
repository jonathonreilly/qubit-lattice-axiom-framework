import WilsonTimeInkCritical

/-!
Contrast a single rate chosen at the reference length b.
All estimates in this file are uniform in b and the period.
-/
noncomputable section
open Real Filter Topology
namespace ObliqueWilson.Time.Ink
open Regular

def q := exp (-(1/4))
def envelope (k : ℕ) := 4 * (↑(2^k : ℕ)^(16:ℕ) * q^(2^k))

theorem zero : Tendsto envelope atTop (𝓝 0) := by
  have u := tendsto_pow_const_mul_const_pow_of_lt_one 16 (exp_pos (-(1/4))).le
    (exp_lt_one_iff.mpr (by norm_num))
  have a : Tendsto (fun k : ℕ => (2:ℕ)^k) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by decide)
  have d := (u.comp a).const_mul 4
  rw [mul_zero] at d
  exact d

variable {b N : ℕ} (bp : 1 ≤ b)
include bp

theorem rate_bound : speed b ^ b ≤ q := by
  have e : (0:ℝ) < b := by exact_mod_cast bp
  have p : 0 < speed b := by linarith only [(range bp).1]
  have h : speed b ≤ exp (-(1/(4*(b:ℝ)))) := by
    rw [speed,sub_eq_neg_add]
    exact add_one_le_exp _
  apply (pow_le_pow_left₀ p.le h b).trans_eq
  rw [← exp_nat_mul,q]
  congr 1
  field_simp

theorem unit_scale (k : ℕ) : (scale b k:ℝ)*(1-speed b ^ 2) ≤ (2:ℝ)^k := by
  have p : (0:ℝ) < b := by exact_mod_cast bp
  have v : 1-speed b ^ 2 ≤ 2*(1-speed b) := by nlinarith only [sq_nonneg (1-speed b)]
  apply (mul_le_mul_of_nonneg_left v (by positivity : 0 ≤ (scale b k:ℝ))).trans
  rw [scale,Nat.cast_mul,Nat.cast_pow,Nat.cast_ofNat,speed,sub_sub_cancel]
  field_simp
  norm_num

theorem fast {k : ℕ} (fit : 4*(scale b k+8) ≤ N) :
    256^k * localCost (read (speed b) N) (scale b k) ≤ envelope k * read (speed b) N b := by
  let t := scale b k
  have lt : b ≤ t := above k
  have p : 1 ≤ t := bp.trans lt
  have a := range bp
  have rp : 0 < speed b := by linarith only [a.1]
  have h (n : ℕ) (l : t ≤ n) : speed b ^ n ≤ q^(2^k) := by
    apply (pow_le_pow_of_le_one rp.le a.2.le l).trans
    rw [show t = b*2^k from rfl,pow_mul]
    exact pow_le_pow_left₀ (by positivity) (rate_bound bp) _
  have d := add_le_add (h (2*t-1) (by omega)) (h (N-2*(t+8)-1) (by omega))
  have w := mul_le_mul (pow_le_pow_left₀
    (mul_nonneg (by positivity : 0 ≤ (t:ℝ)) (sub_nonneg.mpr (pow_le_one₀ rp.le a.2.le)))
    (unit_scale bp k) 8) d (by positivity) (by positivity)
  have o := (hold bp).trans (le_add_of_nonneg_right (by positivity : 0 ≤ speed b ^ (N-2*b-1)))
  have e : envelope k = 4*(256^k * ((2:ℝ)^k)^8 * q^(2^k)) := by
    have l : (256:ℝ)^k = ((2:ℝ)^k)^8 := by
      rw [← pow_mul,Nat.mul_comm,pow_mul]
      norm_num
    rw [envelope,Nat.cast_pow,Nat.cast_ofNat,l]
    ring
  have qp : 0 < q := exp_pos _
  have ap : 0 ≤ amplitude (speed b) N := by unfold amplitude; positivity
  change 256^k * localCost _ t ≤ _
  rw [cost_eq _ _ _ p (by omega),read_eq _ _ _ bp (by omega),e]
  linarith only [mul_le_mul_of_nonneg_left w (mul_nonneg
    (by positivity : (0:ℝ) ≤ 256^k) ap),mul_le_mul_of_nonneg_left o
    (show 0 ≤ amplitude (speed b) N * 256^k * ((2:ℝ)^k)^8 * q^(2^k) by positivity)]

#print axioms zero
#print axioms rate_bound
#print axioms unit_scale
#print axioms fast
end ObliqueWilson.Time.Ink
