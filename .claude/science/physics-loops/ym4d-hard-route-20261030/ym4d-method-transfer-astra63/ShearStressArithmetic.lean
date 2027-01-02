namespace R2456

theorem shearFrameDirections :
    (1: Int)+1-1-1=0 ∧ (1: Int)-1+1-1=0 ∧
    (1: Int)*1+1*(-1)+(-1)*1+(-1)*(-1)=0 ∧
    (1: Int)^2+1^2+(-1)^2+(-1)^2=2^2 ∧
    (1: Int)^2 = (-1)^2 := by decide
#print axioms shearFrameDirections

theorem shearTiltPolynomials (c s u v a : Int) (h : c^2 + s^2 = 1) :
    ((c*u+s*a)^2-v^2)-((c*u-s*a)^2-v^2) = 4*c*s*u*a ∧
    ((c*u+s*a)^2-v^2)+((c*u-s*a)^2-v^2)-2*c^2*(u^2-v^2)=2*s^2*(a^2-v^2) := by
  have hk : (c^2+s^2)*v^2=1*v^2 := congrArg (fun j : Int => j*v^2) h
  grind
#print axioms shearTiltPolynomials

theorem shearSeries (k : Nat) : (k+2)*2-(k+1)=k+3 := by omega
#print axioms shearSeries

theorem shearCube :
    2^2=4 ∧ 2*2=4 ∧ 1+1=2 ∧ 4-2=2 ∧ 3*2>4 ∧ 2^3=8 := by decide
#print axioms shearCube

end R2456
