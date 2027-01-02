-- Row 2315: finite arithmetic used by the integer-aspect sheet analysis.
-- All statements over Nat with cleared denominators; plain decide only.
namespace R2315

/-- Row 2301 grid witness: 21/(2*225^2) > 1/5041. -/
theorem grid_witness_margin : 2 * 225 ^ 2 < 21 * 5041 := by decide
#print axioms grid_witness_margin

/-- kappa >= 2: y = 6/(7*7688) = 3/26908, y/(1-y) = 3/26905, and 5041*3/26905 < 9/16. -/
theorem kappa_two_y : 6 * 26908 = 3 * (7 * 7688) := by decide
#print axioms kappa_two_y
theorem kappa_two_margin : 5041 * 3 * 16 < 9 * 26905 := by decide
#print axioms kappa_two_margin

/-- fine model kappa = D^2 >= 16: y = 6/(63*7688) = 1/80724, y/(1-y)=1/80723, 5041/80723 < 1/16. -/
theorem fine_y : 6 * 80724 = 63 * 7688 := by decide
#print axioms fine_y
theorem fine_margin : 5041 * 16 < 80723 := by decide
#print axioms fine_margin

/-- brief's theta_0-only estimate, M >= 16: y = 8/(15*7688) = 1/14415, y/(1-y) = 1/14414, 5041/14414 < 7/20. -/
theorem theta0_y : 8 * 14415 = 15 * 7688 := by decide
#print axioms theta0_y
theorem theta0_margin : 5041 * 20 < 7 * 14414 := by decide
#print axioms theta0_margin

/-- pair count identity: 12 kappa / C(4 kappa,2) = 6/(4 kappa - 1), checked for kappa = 1..40. -/
theorem pair_ratio : ∀ k : Fin 41, 0 < k.val →
    12 * k.val * (4 * k.val - 1) = 6 * ((4 * k.val) * (4 * k.val - 1) / 2) := by decide
#print axioms pair_ratio

/-- integrality: for D = 4 and D = 8, the first-excited multiplicity kappa (D+1)^2 / D^2 on the
    spatial box (D+1, D+1, D) is an integer only if D^2 divides kappa (instances kappa < D^2). -/
theorem integrality_D4 : ∀ k : Fin 16, 0 < k.val → (k.val * 25) % 16 ≠ 0 := by decide
#print axioms integrality_D4
theorem integrality_D8 : ∀ k : Fin 64, 0 < k.val → (k.val * 81) % 64 ≠ 0 := by decide
#print axioms integrality_D8

/-- row 2301's kappa = 1 already fails at one off-grid side: 2(D+1)/D not integral for D = 4, 8, 12. -/
theorem one_offgrid : (2 * 5) % 4 ≠ 0 ∧ (2 * 9) % 8 ≠ 0 ∧ (2 * 13) % 12 ≠ 0 := by decide
#print axioms one_offgrid

end R2315
