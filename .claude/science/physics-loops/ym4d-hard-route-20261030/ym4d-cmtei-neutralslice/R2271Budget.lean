/-! Row 2271: exact finite arithmetic used in the neutral-slice note.
    Core Lean only; `decide` or elementary proof terms; axioms printed after each theorem. -/
namespace R2271

/-- Comparison margin: V = 1/7689 gives V/(1-V) = 1/7688 (cleared: 1*7688 = (7689-1)*1). -/
theorem comparison_margin : (7689 - 1 : Nat) = 7688 ∧ 1 * 7689 = 7689 * 1 := by decide
#print axioms comparison_margin

/-- Split budget: with W = 1/(32*7689), (2*sqrt 2)^2 * W = 8 W = 1/(4*7689);
    so sqrt Vpi <= 1/(2 sqrt 7689) and 2 sqrt 2 sqrt W <= 1/(2 sqrt 7689). Cleared form. -/
theorem split_budget : 8 * (4 * 7689) = 32 * 7689 := by decide
#print axioms split_budget

/-- e^2 > 7 from the partial sum sum_{j<=5} 2^j/j! = 872/120. -/
theorem e2_partial_sum : 2^0*120 + 2^1*120 + 2^2*60 + 2^3*20 + 2^4*5 + 2^5*1 = 872 ∧ 872 > 7 * 120 := by decide
#print axioms e2_partial_sum

/-- Shell counts: #{n in Z^3 : |n|_inf = m} = (2m+1)^3 - (2m-1)^3 = 24 m^2 + 2 at m = 10, 12. -/
theorem shell_counts : (21^3 - 19^3 = 24*10^2 + 2) ∧ (25^3 - 23^3 = 24*12^2 + 2) := by decide
#print axioms shell_counts

/-- Base cases of 24 m^2 + 2 <= C 2^m: (m, C) = (10, 3) and (12, 1). -/
theorem shell_bases : (24*10^2 + 2 ≤ 3 * 2^10) ∧ (24*12^2 + 2 ≤ 1 * 2^12) := by decide
#print axioms shell_bases

/-- Doubling step 24(m+1)^2 + 2 <= 2(24 m^2 + 2) for m >= 3, written with m = k + 3. -/
theorem shell_step (k : Nat) :
    24*((k+4)*(k+4)) + 2 ≤ 2*(24*((k+3)*(k+3)) + 2) := by
  have h4 : (k+4)*(k+4) = k*k + 8*k + 16 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
  have h3 : (k+3)*(k+3) = k*k + 6*k + 9 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]; omega
  rw [h4, h3]; omega
#print axioms shell_step

/-- Gaussian tail budget at n_B = 9 (shells m >= 10, C = 3, ratio 2/7):
    4*3*(7/5)*(2/7)^10 < 1/(2*7689). Cleared denominators. -/
theorem gauss_budget_half : 4*3*7*2^10*(2*7689) < 5*7^10 := by decide
#print axioms gauss_budget_half

/-- Gaussian tail budget at n_B = 11 (shells m >= 12, C = 1):
    4*1*(7/5)*(2/7)^12 < 1/(32*7689). Cleared denominators. -/
theorem gauss_budget_split : 4*1*7*2^12*(32*7689) < 5*7^12 := by decide
#print axioms gauss_budget_split

end R2271
