namespace R2456

theorem plaquetteGeometry :
    (1:Int)^2 + 1^2 + 2^2 + 2^2 = 10 ∧
    (1:Int) - 1 + 1 - 1 = 0 ∧
    (4:Int) - 4 - 1 + 1 = 0 ∧
    (1:Int) - 1 + 2^2 - 2^2 = 0 ∧
    (4:Int) - 4 - 2^2 + 2^2 = 0 ∧
    (1:Int)*4 + (-1)*(-4) + 1*(-1)*2^2 + (-1)*1*2^2 = 0 ∧
    (1:Int)*4 + (-1)*(-4) + 1*(-1) + (-1)*1 = 6 ∧
    (6:Int) = 3*(1^2 + (-1)^2) := by decide
#print axioms plaquetteGeometry

theorem plaquettePlanes (a b c d e f : Int) :
    (1-1)*a+(1+1)*b+(1-1)*c+(-1+1)*d+(-1-1)*e+(1-1)*f=2*(b-e) ∧
    (4-4)*a+(4-1)*b+(4+1)*c+(-4-1)*d+(-4+1)*e+(-1+1)*f=3*(b-e)+5*(c-d) := by
  omega
#print axioms plaquettePlanes

theorem plaquetteScale :
    (1:Int)*2*2=4 ∧ (4:Int)*2=8 ∧ (4:Int)*2=2*2*2 ∧
    2+2=4 ∧ 2+3=5 ∧ 2*2=4 ∧ 2*3=6 ∧ 2*1=2 ∧ 1+1=2 := by decide
#print axioms plaquetteScale

theorem plaquetteFlux (x y a s t : Int) :
    s*x + t*(y+s*a) - s*(x-t*a) - t*y = 2*s*t*a := by
  grind
#print axioms plaquetteFlux

theorem plaquetteFlight (v w l n m e : Int)
    (hv : v ≤ w) (hn : 2*n ≤ w) (hl : 0 ≤ l) (hm : 0 ≤ m) (he : 0 ≤ e) :
    2 + e * (v+l+2*n) ≤ 2*(2+e*(w+l+2*m)) := by
  have h : v+l+2*n ≤ 2*(w+l+2*m) := by omega
  have h' := Int.mul_le_mul_of_nonneg_left h he
  rw [← Int.mul_assoc, Int.mul_comm e 2, Int.mul_assoc] at h'
  omega
#print axioms plaquetteFlight

end R2456
