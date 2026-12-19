namespace R2456

theorem lowerPower (j : Int) :
    2 - (2+2*j) + (8-4)-4 = -2*j := by omega
#print axioms lowerPower

theorem determinantTerm (u v a b : Int) :
    (2*u*v)*(2*a*b) = (2*u*b)*(2*a*v) := by
  simp only [Int.mul_assoc,Int.mul_comm,Int.mul_left_comm]
#print axioms determinantTerm

def detMultC (x y : Int × Int) : Int × Int :=
  (x.1*y.1 - x.2*y.2, x.1*y.2+x.2*y.1)

-- Minus i in v. Plus i takes x+i*tau to -tau+i*x.
theorem detectorOrientation (x t : Int) :
    detMultC (0,1) (x,t) = (-t,x) ∧ detMultC (0,1) (0,1) = (-1,0) := by
  constructor
  · simp [detMultC]
  · decide
#print axioms detectorOrientation

theorem longitudinalCancel :
    detMultC (0,-1) (0,-1) = (-1,0) ∧ (1:Int) + (-1)=0 := by decide
#print axioms longitudinalCancel

-- Multiply angular coefficients by 4, then by 8 in the plane integral.
theorem wickRatio : (-2:Int)*(-1)*(-1) = -2 ∧ (-2:Int)*2=(-4) := by decide
#print axioms wickRatio
theorem fourierRatio :
    (-2:Int)*(-1)=2 ∧ (-1:Int)*(-1)=1 ∧ (2:Int)*4=8 ∧
    (-1:Int)*4= -4 ∧ (2:Int)*2=4 := by decide
#print axioms fourierRatio
end R2456
