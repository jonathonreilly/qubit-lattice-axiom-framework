/- OpenAI gpt-6.3-astra | persistent | FINISH 2467 | not an audit
   Denominator checks for KS; the three permutation rows in KU.
   Analytic steps and the variable-size Casimir are on paper. -/
namespace NullBracket

theorem primitiveFactors : (16 = 2 * 2 * 4) ∧
    (6 * 1 * 3 = 6 * 1 * 2 + 1 * 2 * 3) ∧ (6 = 3 * 2) := by decide
#print axioms primitiveFactors

def coeff (i j : Fin 3) : Int := if i = j then -1 else 3

def det (m : Fin 3 → Fin 3 → Int) : Int :=
  m 0 0 * (m 1 1 * m 2 2 - m 1 2 * m 2 1) -
  m 0 1 * (m 1 0 * m 2 2 - m 1 2 * m 2 0) +
  m 0 2 * (m 1 0 * m 2 1 - m 1 1 * m 2 0)

theorem permutationRows : det coeff = 80 ∧ det coeff ≠ 0 := by decide
#print axioms permutationRows

end NullBracket
