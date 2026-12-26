namespace R2456.TimelikeSpin

theorem restAngle (x y t : Int) :
    (t^2+y^2-x^2)^2+(2*x*t)^2 = (x^2+y^2+t^2)^2-4*x^2*y^2 ∧
    (t^2+x^2-y^2)^2+(2*y*t)^2 = (x^2+y^2+t^2)^2-4*x^2*y^2 ∧
    -(t^2+y^2-x^2)+2*t^2 = t^2+x^2-y^2 := by
  grind
#print axioms restAngle

theorem smoothSquare (x y : Int) :
    (1+x^2+y^2)^2-4*x^2*y^2 = (1+(x+y)^2)*(1+(x-y)^2) := by
  grind
#print axioms smoothSquare

theorem frames (a b u v X Y Z : Int) :
    a*(a*X+u*Z) + u*(u*X-a*Z) = (a^2+u^2)*X ∧
    (-b)*(-b*Y+v*Z) - v*(-v*Y-b*Z) = (b^2+v^2)*Y ∧
    (1+a)+(a-1)=2*a ∧ (1+a)-(a-1)=2 ∧
    (1-b)-(1+b) = -2*b ∧ (1-b)+(1+b)=2 := by
  grind
#print axioms frames

theorem angularPowers (i j : Int) (h : i-j ≤ 2) :
    (2-i)+(2+j) ≥ 2 ∧ 2-i+2+j = 4-(i-j) := by
  omega
#print axioms angularPowers

theorem powers :
    2-(2:Int)=0 ∧ 2-(1:Int)=1 ∧ 2-(0:Int)=2 ∧
    2-(-1:Int)=3 ∧ 2-(-2:Int)=4 ∧
    2+(2:Int)=4 ∧ 2+(1:Int)=3 ∧ 2+(0:Int)=2 ∧
    2+(-1:Int)=1 ∧ 2+(-2:Int)=0 ∧
    (4:Nat)^2=16 ∧ 2+2=4 := by decide
#print axioms powers

end R2456.TimelikeSpin
