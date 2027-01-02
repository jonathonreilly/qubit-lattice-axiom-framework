namespace R2456

theorem diagonalAxis :
     (1: Int)^2+1^2+1^2+1^2 = 2^2 ∧
     (1: Int)^2+(-1)^2+0^2+0^2 = 2 ∧
     (1: Int)+(-1)+0+0 = 0 := by decide
#print axioms diagonalAxis

theorem diagonalStress (x y z : Int) :
     x + (-1)*z+(-1)*z+(-1)^2*y = x+y-2*z := by grind
#print axioms diagonalStress

theorem stressGridStep (k d : Int) :
     (k+1)*d-k*d = d ∧ 2*(k+1)-2*k=2 := by grind
#print axioms stressGridStep

end R2456
