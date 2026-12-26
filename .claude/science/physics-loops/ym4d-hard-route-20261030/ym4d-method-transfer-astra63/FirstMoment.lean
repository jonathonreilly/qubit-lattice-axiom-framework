namespace R2456.FirstMoment

theorem nullMotion (u v x y : Int) :
    (u+v)^2 = u^2+2*u*v+v^2 ∧
    (x+y*(u+v)) = (x+y*u)+y*v ∧
    2*(u+v)=2*u+2*v := by grind
#print axioms nullMotion

theorem nullMetric (s v x y a b : Int) :
    4*(s+a*x+b*y+v*(a^2+b^2))*v-((x+2*v*a)^2+(y+2*v*b)^2)
      =4*s*v-(x^2+y^2) := by grind
#print axioms nullMetric

theorem annulus (r d : Int) :
    2*r - 2*(2*r-d) = -2*r+2*d ∧
    2*r - 2*r = 0 ∧ r-2*r = -r ∧ r + (r-2*r) = 0 := by omega
#print axioms annulus

theorem capPrices :
    (4:Int)+1=5 ∧ 2+1+1=4 ∧ 2+1=3 ∧ 1+1=2 ∧
    (1:Int)-5= -4 ∧ 1-(4:Int)= -3 ∧ 1-(3:Int)-2= -4 ∧
    (1:Int)-2-2= -3 := by decide
#print axioms capPrices

theorem prices (r s d : Int) (hr : r > 0) (h : 4*d < r) (h2 : s=2*r-d) :
    3*r-2*s < 0 ∧ 4*r-3*s < 0 ∧
    3*r-2*s = -r+2*d ∧ 4*r-3*s = -2*r+3*d := by omega
#print axioms prices

theorem inverseMoment (j l : Int) :
    -(j-l)+j-l=0 ∧ 2*(1+j-l)-(1+j-l)=1+j-l := by omega
#print axioms inverseMoment

end R2456.FirstMoment
