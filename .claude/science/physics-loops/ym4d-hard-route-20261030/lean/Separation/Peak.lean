import Mathlib

/-! Sum the odd partial readings. This is half the Fejér square of
length 2n. Its lower bound uses only a single interval near zero. -/

open Real Finset
namespace Separation
noncomputable section

def wave (x : ℝ) (i : ℕ) := cos (i*x)
def arc (k : ℕ) (x : ℝ) := ∑ i ∈ range k, (wave x i + wave x (i+1))
def peak (n : ℕ) (x : ℝ) := ∑ j ∈ range n, arc (2*j+1) x

theorem recurrence (x : ℝ) (i : ℕ) :
    wave x (i+2) + wave x i = 2*cos x*wave x (i+1) := by
  have a := Real.cos_add (((i:ℝ)+1)*x) x
  have b := Real.cos_sub (((i:ℝ)+1)*x) x
  rw [show ((i:ℝ)+1)*x+x = ((i:ℝ)+2)*x by ring] at a
  rw [show ((i:ℝ)+1)*x-x = (i:ℝ)*x by ring] at b
  simp only [wave, Nat.cast_add, Nat.cast_one, Nat.cast_ofNat]
  linarith

theorem arcIdentity (x : ℝ) (k : ℕ) :
    2*(1-cos x)*arc (k+1) x = wave x k - wave x (k+2) := by
  induction k with
  | zero =>
    rw [arc, sum_range_one]
    have h := recurrence x 0
    have h0 : wave x 0 = 1 := by simp [wave]
    have h1 : wave x 1 = cos x := by simp [wave]
    simp only [zero_add, h0, h1] at h ⊢
    linarith
  | succ k ih =>
    rw [show arc (k+1+1) x = arc (k+1) x + (wave x (k+1)+wave x (k+2)) by
      unfold arc; rw [sum_range_succ]]
    linarith [recurrence x k, recurrence x (k+1)]

theorem peakIdentity (x : ℝ) (n : ℕ) :
    2*(1-cos x)*peak n x = 1 - wave x (2*n) := by
  induction n with
  | zero => simp [peak, wave]
  | succ n ih =>
    unfold peak at *
    rw [sum_range_succ, mul_add, ih, arcIdentity, Nat.mul_succ]
    ring

theorem peak_nonneg (x : ℝ) (n : ℕ) : 0 ≤ peak n x := by
  rcases (cos_le_one x).eq_or_lt with e|lt
  · have a : ∀ i, wave x i = 1 := by
      intro i
      induction i with
      | zero => simp [wave]
      | succ i ih =>
        have s : sin x = 0 := by nlinarith [sin_sq_add_cos_sq x]
        unfold wave at *
        rw [Nat.cast_succ, add_mul, one_mul, Real.cos_add, ih, s, e]
        ring
    exact sum_nonneg fun j _ => sum_nonneg fun i _ => by rw [a, a]; norm_num
  · apply nonneg_of_mul_nonneg_right _ (by linarith : 0 < 2*(1-cos x))
    rw [peakIdentity]
    exact sub_nonneg.mpr (cos_le_one _)

theorem half_cos {x : ℝ} (h : |x| ≤ 1) : 1/2 ≤ cos x := by
  have a : |sin (x/2)| ≤ |x/2| := Real.abs_sin_le_abs
  rw [abs_div, abs_of_pos (by norm_num : (0:ℝ) < 2)] at a
  have b : |sin (x/2)| ≤ 1/2 := by linarith
  have e := Real.cos_add (x/2) (x/2)
  rw [show x/2+x/2 = x by ring] at e
  rw [abs_le] at b
  nlinarith [Real.sin_sq_add_cos_sq (x/2)]

theorem peak_lower (n : ℕ) (hn : 0 < n) (x : ℝ)
    (hx : |x| ≤ 1/(2*n)) : (n:ℝ)^2 ≤ peak n x := by
  have c (i : ℕ) (hi : i ≤ 2*n) : 1/2 ≤ wave x i := by
    apply half_cos
    rw [abs_mul, Nat.abs_cast]
    exact (mul_le_mul (by exact_mod_cast hi : (i:ℝ) ≤ 2*n) hx
      (abs_nonneg _) (by positivity)).trans (by field_simp; exact le_rfl)
  have count : (∑ j ∈ range n, ((2:ℝ)*j+1)) = (n:ℝ)^2 := by
    clear hx hn c
    induction n with
    | zero => simp
    | succ n ih => rw [sum_range_succ, ih, Nat.cast_succ]; ring
  rw [← count]
  refine sum_le_sum fun j hj => ?_
  have jn := mem_range.mp hj
  calc
    _ = ∑ _i ∈ range (2*j+1), (1:ℝ) := by simp
    _ ≤ arc (2*j+1) x := by
      refine sum_le_sum fun i hi => ?_
      have ij := mem_range.mp hi
      linarith [c i (by omega), c (i+1) (by omega)]

#print axioms peakIdentity
#print axioms peak_nonneg
#print axioms peak_lower
end
end Separation
