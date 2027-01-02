namespace R2456.HorizonReplay

theorem change (r m : Int) :
    (r-m)^2 + 4*m*r = (r+m)^2 ∧
    (r-m)^2 - 2*m*r = (r-5*m)*(r+m)+6*m^2 ∧
    (-4)*(r-m) = (-4)*(r+m)+8*m := by grind
#print axioms change

theorem subtraction (r m : Int) :
    r*(r-5*m)+5*r*(r+m) = 6*r^2 ∧
    (r-m)^2 - 2*m*r - (m-5*r)*(r+m) = 6*r^2 ∧
    -4*m*(r-m)-(4*m-8*r)*(r+m) = 8*r^2 ∧
    4*m-4*(r+m) = -4*r := by grind
#print axioms subtraction

theorem transport (d b rw a x rb qq : Int) :
    (rw+2*b*rb+b^2*qq) - b*((a+2*rb+2*x+b*qq)-(d+2*x)) =
    rw-b*(a-d) := by grind
#print axioms transport

theorem jacobian (x s r : Int) :
    x*((s+r)^2)*x=x^2*(s+r)^2 ∧ (s+r)^2=(s+r)*s+(s+r)*r := by grind
#print axioms jacobian

theorem nullChart (b w u : Int) :
    (w+b*u)^2-w^2=b*(2*u*w+b*u^2) ∧
    (w+b*u)-b*u=w := by grind
#print axioms nullChart

end R2456.HorizonReplay
