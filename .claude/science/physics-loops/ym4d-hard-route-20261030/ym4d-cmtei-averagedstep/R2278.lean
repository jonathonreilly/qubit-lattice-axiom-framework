/-! Row 2278: exact arithmetic used for the explicit aspect A = 40 in Theorem V.
  Elementary instance: beta = 3/20, alpha <= 29/50.  GHS instance: beta = 1/5, alpha = 3/5.
  P29 n : 2*n^2*29^k <= 33*50^k  (k = n/2-1), i.e. n^2 alpha^k <= 33/2.
  P3  n : 2*n^2*3^k  <= 36*5^k,                i.e. n^2 alpha^k <= 18. -/
namespace R2278

-- alpha_e(3/20)^2 <= (0.9)^2 * (1/4 + 3/4 * 81/400) <= (29/50)^2, cleared denominators
theorem alpha_elem_bound : 81 * 401875 * 10000 ≤ 3364 * 100 * 1000000 := by decide

theorem ratio29 (n : Nat) (h : 7 ≤ n) : 29 * ((n+2)*(n+2)) ≤ 50 * (n*n) := by
  have e : (n+2)*(n+2) = n*n + 4*n + 4 := by
    simp only [Nat.add_mul, Nat.mul_add]; omega
  have h2 : 7*n ≤ n*n := Nat.mul_le_mul_right n h
  rw [e]; omega

theorem ratio3 (n : Nat) (h : 7 ≤ n) : 3 * ((n+2)*(n+2)) ≤ 5 * (n*n) := by
  have e : (n+2)*(n+2) = n*n + 4*n + 4 := by
    simp only [Nat.add_mul, Nat.mul_add]; omega
  have h2 : 7*n ≤ n*n := Nat.mul_le_mul_right n h
  rw [e]; omega

theorem small29 : ∀ n, n < 11 → 3 ≤ n → 2*(n*n)*29^(n/2-1) ≤ 33*50^(n/2-1) := by decide
theorem small3 : ∀ n, n < 11 → 3 ≤ n → 2*(n*n)*3^(n/2-1) ≤ 36*5^(n/2-1) := by decide

theorem step29 (n : Nat) (h : 7 ≤ n) (ih : 2*(n*n)*29^(n/2-1) ≤ 33*50^(n/2-1)) :
    2*((n+2)*(n+2))*29^((n+2)/2-1) ≤ 33*50^((n+2)/2-1) := by
  have hk : (n+2)/2-1 = (n/2-1)+1 := by omega
  rw [hk, Nat.pow_succ, Nat.pow_succ]
  generalize 29^(n/2-1) = a at *
  generalize 50^(n/2-1) = b at *
  calc 2*((n+2)*(n+2))*(a*29) = (29*((n+2)*(n+2))) * (2*a) := by ac_rfl
    _ ≤ (50*(n*n))*(2*a) := Nat.mul_le_mul_right _ (ratio29 n h)
    _ = 50*(2*(n*n)*a) := by ac_rfl
    _ ≤ 50*(33*b) := Nat.mul_le_mul_left _ ih
    _ = 33*(b*50) := by ac_rfl

theorem step3 (n : Nat) (h : 7 ≤ n) (ih : 2*(n*n)*3^(n/2-1) ≤ 36*5^(n/2-1)) :
    2*((n+2)*(n+2))*3^((n+2)/2-1) ≤ 36*5^((n+2)/2-1) := by
  have hk : (n+2)/2-1 = (n/2-1)+1 := by omega
  rw [hk, Nat.pow_succ, Nat.pow_succ]
  generalize 3^(n/2-1) = a at *
  generalize 5^(n/2-1) = b at *
  calc 2*((n+2)*(n+2))*(a*3) = (3*((n+2)*(n+2))) * (2*a) := by ac_rfl
    _ ≤ (5*(n*n))*(2*a) := Nat.mul_le_mul_right _ (ratio3 n h)
    _ = 5*(2*(n*n)*a) := by ac_rfl
    _ ≤ 5*(36*b) := Nat.mul_le_mul_left _ ih
    _ = 36*(b*5) := by ac_rfl

theorem all29 (n : Nat) (h : 3 ≤ n) : 2*(n*n)*29^(n/2-1) ≤ 33*50^(n/2-1) := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    if hn : n < 11 then exact small29 n hn h
    else
      have s := step29 (n-2) (by omega) (ih (n-2) (by omega) (by omega))
      have e : n - 2 + 2 = n := by omega
      rw [e] at s; exact s

theorem all3 (n : Nat) (h : 3 ≤ n) : 2*(n*n)*3^(n/2-1) ≤ 36*5^(n/2-1) := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    if hn : n < 11 then exact small3 n hn h
    else
      have s := step3 (n-2) (by omega) (ih (n-2) (by omega) (by omega))
      have e : n - 2 + 2 = n := by omega
      rw [e] at s; exact s

-- B1 <= 2 beta^2 (M) / (1 - alpha) < 4 = A s eps0 for A = 40, s = 2, eps0 = 1/20
-- elementary: 2*(9/400)*(33/2)/(21/50) < 4  <=>  9*33*50 < 4*400*21
theorem final_elem : 9*33*50 < 4*400*21 := by decide
-- GHS: 2*(1/25)*18/(2/5) < 4  <=>  2*18*5 < 4*25*2
theorem final_ghs : 2*18*5 < 4*25*2 := by decide

end R2278

#print axioms R2278.alpha_elem_bound
#print axioms R2278.ratio29
#print axioms R2278.ratio3
#print axioms R2278.small29
#print axioms R2278.small3
#print axioms R2278.all29
#print axioms R2278.all3
#print axioms R2278.final_elem
#print axioms R2278.final_ghs
