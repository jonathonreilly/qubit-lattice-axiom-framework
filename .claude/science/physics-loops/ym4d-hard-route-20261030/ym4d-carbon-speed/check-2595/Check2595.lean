/-
Row 2595, exact finite computations used in the check of row 2593.
Core Lean only. No native_decide, no sorry. Axioms are printed at the end.
-/
namespace Check2595

/-- NOTE (3.5): the polynomial left after clearing denominators at c = 9/8. -/
theorem II1 (u : Int) :
    (24+9*u)*(3+10*u^2) - 81*u*(3+u^2) = 9*u^3+240*u^2-216*u+72 := by grind

/-- Sum of squares behind II1: positivity for u >= 0. -/
theorem II1_sq (u : Int) :
    5*(240*u^2-216*u+72) = 3*(20*u-9)^2 + 117 := by grind

/-- NOTE Lemma II.3 (2): the numerator of the barrier derivative. -/
theorem II3 (M u : Int) :
    (M^2+M*u+u^2)*(M*u+u^2)*(3+2*u^2) - u*(3+u^2)*(M^3+2*M^2*u+4*M*u^2+2*u^3)
      = M*(M^2-6)*u^3+(2*M^2-3)*u^4 := by grind

theorem II3a (M u : Int) : (M+u)*u^2 - u*(3+u^2) = u*(M*u-3) := by grind

/-- U(1), m = 0 (constant 2 in place of 9/8). -/
theorem U1 (u : Int) : (1+2*u)*(3+3*u^2) - 4*u*(3+u^2) = 2*u^3+3*(u-1)^2 := by grind

theorem sq (M : Int) : (2*M+1)^2 - 3*M*(M+2) = (M-1)^2 := by grind

/-- Constants of NOTE: 71^2 = 5041, the 64/71 step at u > log 5041, 768/780, 196608/202000. -/
theorem c71 : 71*71 = 5041 := by decide
theorem c64 : (64:Nat)*(5041+64*2) < 71*5041 := by decide
theorem c768 : (768:Nat)*5041 < 780*4977 := by decide
theorem c196608 : (196608:Nat)*5041 < 202000*4913 := by decide
theorem c3a : (4:Nat)*36*15 = 16*27*5 := by decide

end Check2595

#print axioms Check2595.II1
#print axioms Check2595.II1_sq
#print axioms Check2595.II3
#print axioms Check2595.II3a
#print axioms Check2595.U1
#print axioms Check2595.sq
#print axioms Check2595.c71
#print axioms Check2595.c64
#print axioms Check2595.c768
#print axioms Check2595.c196608
#print axioms Check2595.c3a
