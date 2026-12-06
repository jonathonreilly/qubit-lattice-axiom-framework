/-
Row 2205 (cmte-junction-fable). Exact finite arithmetic used by the note.
Plain `decide` only: no native_decide, no sorry.

Mathematics outside Lean (stated in the note, proved by hand):
  I_nu(2) = sum_{k>=0} 1/(k! (k+nu)!)   and, since consecutive terms fall by at least 1/2,
  sum_{k>=11} 1/(k!(k+nu)!) <= 2/(11! (11+nu)!).
Lean checks the finite arithmetic: with L = 10! 13! and N_nu = L * (partial sum to k = 10),
  N_nu <= L I_nu(2) <= N_nu + 3,
and the decimal enclosures and test inequalities that follow.
-/
namespace R2205

def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1) * fact n

def L : Nat := fact 10 * fact 13

/-- L * sum_{k<n} 1/(k!(k+nu)!) -/
def num (nu : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => num nu k + L / (fact k * fact (k + nu))

def N1 : Nat := num 1 11
def N2 : Nat := num 2 11
def N3 : Nat := num 3 11

set_option maxRecDepth 100000

-- every term of the partial sums is an exact integer multiple of 1/L
theorem div1 : ∀ k, k < 11 → L % (fact k * fact (k + 1)) = 0 := by decide
#print axioms div1
theorem div2 : ∀ k, k < 11 → L % (fact k * fact (k + 2)) = 0 := by decide
#print axioms div2
theorem div3 : ∀ k, k < 11 → L % (fact k * fact (k + 3)) = 0 := by decide
#print axioms div3

-- tails: 2 L / (11! (11+nu)!) <= 3
theorem tail1 : 2 * L ≤ 3 * (fact 11 * fact 12) := by decide
#print axioms tail1
theorem tail2 : 2 * L ≤ 3 * (fact 11 * fact 13) := by decide
#print axioms tail2
theorem tail3 : 2 * L ≤ 3 * (fact 11 * fact 14) := by decide
#print axioms tail3

-- r = I_2(2)/I_1(2) lies in (433127/10^6, 433128/10^6): N2/(N1+3) and (N2+3)/N1
theorem r_lo : 433127 * (N1 + 3) < 1000000 * N2 := by decide
#print axioms r_lo
theorem r_hi : 1000000 * (N2 + 3) < 433128 * N1 := by decide
#print axioms r_hi
-- r1 = I_3(2)/I_1(2) lies in (133745/10^6, 133746/10^6)
theorem r1_lo : 133745 * (N1 + 3) < 1000000 * N3 := by decide
#print axioms r1_lo
theorem r1_hi : 1000000 * (N3 + 3) < 133746 * N1 := by decide
#print axioms r1_hi

-- sigma = 11837/10^4 satisfies sigma^2 <= kappa_lo = 1 + 3 * 133745/10^6
theorem sigma_sq : 11837 ^ 2 * 10 ^ 6 ≤ 10 ^ 8 * (10 ^ 6 + 3 * 133745) := by decide
#print axioms sigma_sq
-- tube-tree test value at beta = 2 with the exact junction factor kappa = 1 + 3 r1 exceeds 1:
-- r_lo^4 (3 + 12 kappa_lo + 12 sigma) > 1
theorem theta_exceeds_one : 10 ^ 30 < 433127 ^ 4 * (3 * 10 ^ 6 + 12 * (10 ^ 6 + 3 * 133745) + 12 * 1183700) := by decide
#print axioms theta_exceeds_one
-- with the extra singlet dropped (kappa = 1) the same value is below 1: 27 r_hi^4 < 1
theorem theta_single_channel_below_one : 27 * 433128 ^ 4 < 10 ^ 24 := by decide
#print axioms theta_single_channel_below_one
-- count identity (sqrt 3 + sqrt 12)^2 = 3 + 12 + 2*6 = 27
theorem count27 : 3 + 12 + 2 * 6 = 27 ∧ 6 * 6 = 3 * 12 := by decide
#print axioms count27
-- Turan-type: r1 < r^2 at beta = 2;   connected joined-tube amplitude positive: 1 + 3 r1 > 4 r^2
theorem turan : 133746 * 10 ^ 6 < 433127 ^ 2 := by decide
#print axioms turan
theorem joined_connected_pos : 4 * 433128 ^ 2 < 10 ^ 6 * (10 ^ 6 + 3 * 133745) := by decide
#print axioms joined_connected_pos
-- leading signed/absolute ratio in the extra-singlet channel, (1-r1)/(1+r1), lies in (0.7640, 0.7641)
theorem extra_ratio : 7640 * (10 ^ 6 + 133746) < 10 ^ 4 * (10 ^ 6 - 133746) ∧
    10 ^ 4 * (10 ^ 6 - 133745) < 7641 * (10 ^ 6 + 133745) := by decide
#print axioms extra_ratio

-- Four fundamental lines on one link. Gram matrix of the two non-crossing pairings G = [[4,-2],[-2,4]],
-- 6 * Weingarten = [[2,1],[1,2]].
theorem gram_weingarten :
    (4 * 2 + (-2) * 1 : Int) = 6 ∧ (4 * 1 + (-2) * 2 : Int) = 0 ∧
    ((-2) * 2 + 4 * 1 : Int) = 0 ∧ ((-2) * 1 + 4 * 2 : Int) = 6 := by decide
#print axioms gram_weingarten
-- signed 6<a|P|a> = 2*16 + 2*4 + 1*(4*(-2) + (-2)*4) = 24 ; absolute form 56 ; ratio 3/7
theorem strand_aa : (2 * 16 + 2 * 4 + 1 * (4 * (-2) + (-2) * 4) : Int) = 6 * 4 ∧
    (2 * 16 + 2 * 4 + 1 * (4 * 2 + 2 * 4) : Int) = 56 ∧ (7 * (6 * 4) : Int) = 3 * 56 := by decide
#print axioms strand_aa
-- signed 6<a|P|b> = 2*(4*(-2)) + 2*((-2)*4) + 1*(4*4 + (-2)*(-2)) = -12 ; absolute form 52 ; ratio 3/13
theorem strand_ab : (2 * (4 * (-2)) + 2 * ((-2) * 4) + 1 * (4 * 4 + (-2) * (-2)) : Int) = -(6 * 2) ∧
    (2 * (4 * 2) + 2 * (2 * 4) + 1 * (4 * 4 + 2 * 2) : Int) = 52 ∧ (13 * (6 * 2) : Int) = 3 * 52 := by decide
#print axioms strand_ab
-- absolute-form junction operator 6 |Wg| |G| = [[10,8],[8,10]] has eigenvalues 18 and 2 (that is 3 and 1/3)
theorem abs_operator : (2 * 4 + 1 * 2 : Int) = 10 ∧ (2 * 2 + 1 * 4 : Int) = 8 ∧
    ((10 - 18) * (10 - 18) - 8 * 8 : Int) = 0 ∧ ((10 - 2) * (10 - 2) - 8 * 8 : Int) = 0 := by decide
#print axioms abs_operator

end R2205
