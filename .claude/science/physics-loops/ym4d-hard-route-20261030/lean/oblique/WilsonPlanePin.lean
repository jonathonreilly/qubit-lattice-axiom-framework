import WilsonPlaneRing

/-! Pointwise bounds on the marked diagonal and on the mass of the pin. -/
noncomputable section
open Matrix
namespace ObliqueWilson.Time.Rare

def size (k : ℕ) (x : State) := if x.1 then r k else 1

variable {k n i : ℕ} (h : 0 < k)
include h

theorem pin_floor (p : 0 < n) (x : State) : size k x ^ 2 / 4 ≤ pin k n x := by
  obtain ⟨u,v⟩ := r_range h
  have a := (fast_range h).1
  have b := (slow_range h).1
  have c : 1+r k ^ 2 ≤ 2 := by nlinarith
  rcases x with ⟨i,s⟩
  rw [pin_eq k p]
  have d : 0 ≤ B (r k) (slow k ^ n) i i := by cases i <;> simp [B] <;> positivity
  suffices size k (i,s) ^ 2 / 2 ≤ A (r k) (fast k ^ n) i i by linarith
  cases i <;> simp [size,A]
  · rw [le_div_iff₀ (by positivity)]
    linarith [show 0 < r k ^ 2 * fast k ^ n by positivity]
  rw [le_div_iff₀ (by positivity)]
  linarith [mul_le_mul_of_nonneg_left c (sq_nonneg (r k)),pow_pos a n]

theorem small_joint (l : 0 < i) (b : i < n) (x : State) :
    |joint k n i x| ≤ 2*r k^3 * size k x := by
  obtain ⟨u,v⟩ := r_range h
  obtain ⟨fp,fu⟩ := fast_range h
  obtain ⟨sp,su⟩ := slow_range h
  have c : 1 ≤ (1+r k^2)*(1+r k^4) := one_le_mul_of_one_le_of_one_le
    (by simp; positivity) (by simp; positivity)
  have e (t : ℕ) := pow_le_one₀ fp.le fu (n:=t)
  have f (t : ℕ) := pow_le_one₀ sp.le su (n:=t)
  have j (t : ℕ) : 0 ≤ 1-fast k ^ t := sub_nonneg.mpr (e t)
  have w (t : ℕ) : r k^2+fast k^t ≤ 2 := by nlinarith [e t]
  rcases x with ⟨z,a⟩
  have s : |sign a| = 1 := by cases a <;> simp [sign]
  cases z
  · let y := (1-fast k^i)*slow k^(n-i)+slow k^i*(1-fast k^(n-i))
    have yp : 0 ≤ y := add_nonneg (mul_nonneg (j _) (by positivity))
      (mul_nonneg (by positivity) (j _))
    have yu : y ≤ 1*1+1*1 := by
      unfold y
      have := j i
      have := j (n-i)
      gcongr <;> first | exact f _ | linarith [pow_pos fp i,pow_pos fp (n-i)]
    rw [joint_common l b,abs_div,abs_mul,abs_div,abs_mul,s,one_mul,
      abs_of_nonneg yp,abs_of_pos (show 0 < r k^3 by positivity),
      abs_of_pos (show 0 < (1+r k^2)*(1+r k^4) by positivity),abs_of_pos (by norm_num : (0:ℝ)<2)]
    change r k^3 / _ * y / 2 ≤ 2*r k^3 * 1
    calc
      _ ≤ r k^3 * 2 / 2 := by gcongr; exact div_le_self (by positivity) c; linarith
      _ ≤ _ := by linarith [pow_pos u 3]
  have yp : 0 ≤ response k n i := by unfold response; positivity
  have yu : response k n i ≤ 2*1+1*2 := by
    unfold response
    gcongr <;> first | exact f _ | exact w _
  rw [joint_rare l b,abs_div,abs_mul,abs_mul,s,one_mul,abs_of_nonneg yp,
    abs_of_pos (show 0 < amp k by unfold amp; positivity),abs_of_pos (by norm_num : (0:ℝ)<2)]
  calc
    _ ≤ r k^4 * 4 / 2 := by gcongr; exact div_le_self (by positivity) c; linarith
    _ = 2*r k^3 * r k := by ring

#print axioms pin_floor
#print axioms small_joint
end ObliqueWilson.Time.Rare
