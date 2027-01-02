/- OpenAI gpt-6.3-astra | persistent | FINISH 2467 | not an audit
   Angular integrals after analytic reduction and clearing denominators.
   Moments of 1, xi^2, xi^4 in the normalization and log integral use
   denominators 15 and 45 respectively. -/
namespace ImpactEuler

theorem momentFactors :
   (2 * 30 * 3 = 45 * (3+1)) ∧
   (3 * 23 * 15 = 45 * (15+5+3)) := by decide
#print axioms momentFactors

theorem normalization :
   (15 * (15+3) = 8 * 15 + 15 * 2 * 5) ∧
   (5 * 15 = 4 * 15 + 5 * 3) ∧
   (5 * (15+6*5+3) = 16 * 15) := by decide
#print axioms normalization

theorem scalarFraction :
   3 * 15 * (45+23) = 8 * 45 + 3 * 15 * 2 * 30 := by decide
#print axioms scalarFraction

theorem spinorFraction :
   18 * 5 * 45 = 11 * 4 * 45 + 18 * 5 * 23 := by decide
#print axioms spinorFraction

theorem vectorFraction :
   18 * 5 * (45 + 6 * 30 + 23) = 31 * 16 * 45 := by decide
#print axioms vectorFraction

theorem threeRows :
   (12 * 3 = 18 * 2 ∧ 12 * 1 = 6 * 2 ∧ 12 * 1 + 3 * 2 = 9 * 2) ∧
   (2 * 150 + 12 * 3 = 12 * 4 * 7 ∧ 2 * 30 = 12 * (1+4) ∧ 2 * 33 = 12 * 1 + 2 * 27) ∧
   (2 * 600 = 12 * (4 * 7 + 12 * 6) ∧ 2 * 24 = 12 * 4 ∧ 108 = 108) ∧
   (42 = 6 * 7 ∧ 12 = 2 * 6) := by decide
#print axioms threeRows

end ImpactEuler
