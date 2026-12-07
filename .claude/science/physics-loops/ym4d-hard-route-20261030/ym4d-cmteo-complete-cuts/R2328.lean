/-
Row 2328 (complete-cut inequality (C)): exact finite computations used by the note.
Plain `decide` over Nat with denominators cleared; no native_decide, no sorry.

(1) Gaussian counterexample.  UV M s n = (M^n * U_n(1 + s/(2M)), M^n * V_n) where U_n is the
    Chebyshev polynomial of the second kind and V_n = U_n - U_{n-1}, via the subtraction-free
    recursion U_{n+1} = U_n + V_{n+1}, V_{n+1} = V_n + (s/M) U_n.
    gaussLower L states 50*L*M^(k-1) >= M^(k-1) U_{k-1}(1 + sig/(2M)), M = 49 L^2, k = L/2,
    sig = 1936 + 49*144 (that is (44/7)^2 + 12^2 cleared by 49).  By the note this gives
    log CR >= L^2/400 for the pins +-(1/4) cos(2 pi n_1/L) of the massive field with m r = 12.
(2) rho_* = tanh(log(65/64)/4) lies in (3875/10^6, 3877/10^6].
(3) Variant consumer constants.
-/
namespace Row2328

def UV (M s : Nat) : Nat → Nat × Nat
  | 0 => (1, 1)
  | n+1 =>
    match UV M s n with
    | (u, v) => (M * u + (M * v + s * u), M * v + s * u)

def sig : Nat := 1936 + 49 * 144

def gaussLower (L : Nat) : Bool :=
  let M := 49 * L * L
  let k := L / 2
  Nat.ble (UV M sig (k - 1)).1 (50 * L * M ^ (k - 1))

theorem gauss_L8   : gaussLower 8   = true := by decide
theorem gauss_L16  : gaussLower 16  = true := by decide
theorem gauss_L32  : gaussLower 32  = true := by decide
theorem gauss_L64  : gaussLower 64  = true := by decide
theorem gauss_L128 : gaussLower 128 = true := by decide

-- (2) ((1+rho)/(1-rho))^2 <= 65/64 at rho = 3875/10^6, and > 65/64 at rho = 3877/10^6
theorem rhoStar_lower : 64 * (1000000 + 3875) ^ 2 ≤ 65 * (1000000 - 3875) ^ 2 := by decide
theorem rhoStar_upper : 64 * (1000000 + 3877) ^ 2 > 65 * (1000000 - 3877) ^ 2 := by decide

-- (3) delta_1 = 1 - (1023/1024)^2 (128/129) <= 1/100
theorem delta1 : 100 * (1024 ^ 2 * 129 - 1023 ^ 2 * 128) ≤ 1024 ^ 2 * 129 := by decide
-- delta_2 = (129/128)(8192/8191) - 1 <= 1/100
theorem delta2 : 100 * (129 * 8192 - 128 * 8191) ≤ 128 * 8191 := by decide
-- (d^2 + 2 eta_per)/(1 - 2 eta_per) <= 1/4096 at d = 1/100, eta_per = 1/32768
theorem variantBudget : (32768 + 2 * 10000) * 4096 ≤ 10000 * (32768 - 2) := by decide
-- (C) consumer: 15 * 2/4096 <= 1/100  (sum_j 2^(3-j) * 2 theta, theta <= 1/4096)
theorem foldBudget : 100 * (15 * 2) ≤ 4096 := by decide

end Row2328

#print axioms Row2328.gauss_L8
#print axioms Row2328.gauss_L16
#print axioms Row2328.gauss_L32
#print axioms Row2328.gauss_L64
#print axioms Row2328.gauss_L128
#print axioms Row2328.rhoStar_lower
#print axioms Row2328.rhoStar_upper
#print axioms Row2328.delta1
#print axioms Row2328.delta2
#print axioms Row2328.variantBudget
#print axioms Row2328.foldBudget
