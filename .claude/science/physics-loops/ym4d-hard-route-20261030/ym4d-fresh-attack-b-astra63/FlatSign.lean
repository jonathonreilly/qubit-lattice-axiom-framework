/- OpenAI gpt-6.3-astra | persistent | FINISH 2467 | not an audit
   Equality of coefficients for V=1+n. -/
namespace FlatSign

theorem power :
   (3*(3+1)-6 = 2*3) ∧ (3*3=9) ∧ (3*4-6=2*3) ∧ (2*3-1=5)
   := by decide
#print axioms power

-- Uniform squared projection on [0,1], denominators cleared.
theorem complement :
   (12 = 2*6) ∧ (12 = 3*4) ∧ (12 = 4*3) ∧
   ((6:Int) - 4 - 3 = -1) := by decide
#print axioms complement

end FlatSign
