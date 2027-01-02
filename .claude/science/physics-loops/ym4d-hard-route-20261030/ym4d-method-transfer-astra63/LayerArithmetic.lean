/- Clearing powers in (1202) to (1240). All analytic assertions are separate. -/
namespace R2456

theorem layerBalance (r : Nat) (hr : 2 ≤ r) :
   2*(r-1)+4+4-2*r=6 ∧ 2*(r-1)+4+2-2*r=4 ∧
   8*2 < 8*4 ∧ 2*(r+2)-2*r=4 := by omega
#print axioms layerBalance

theorem layerStep :
   2*(1:Nat) < 4 ∧ 1+2<4 ∧ 16-2>2*6 ∧ 22>16 ∧
   8-1=7 ∧ 2*4≤7+1 ∧ 4-1=3 ∧ 3-2=1 := by decide
#print axioms layerStep

theorem layerCutoffs (p a : Nat) (hp : p ≥ 2) (ha : a ≥ p+41) :
   p+10-(p+4)=6 ∧ p+10+1<p+20 ∧ 2+1<p+20 ∧
   a-(p+20)>2*6 ∧ a-1>2*6 ∧ 2*a>a ∧ 2<6 := by omega
#print axioms layerCutoffs

theorem chebyshevWeightStep (j : Nat) :
   j*j + 2*j + 1 = (j+1)*(j+1) := by grind
#print axioms chebyshevWeightStep

theorem layerBoundary (j k : Nat) (hk : k ≤ 6) :
   2 + 2*(j+6-k) + 3+k ≤ 2*j+17 ∧
   2*j+17<2*j+20 ∧ 2*j+30>2*(j+6)+3+k := by omega
#print axioms layerBoundary

theorem inversionPolynomial (c g a b d : Int) :
    a-2*c*(c*a)+c^2*(c^2*a) - 2*g*b + 2*g*c*(c*b) + g^2*d =
       (1-c^2)^2*a - 2*g*(1-c^2)*b + g^2*d := by grind
#print axioms inversionPolynomial

theorem stripMargins (w : Nat) :
    (10*(1+w))^2 > w+2 ∧ (10+9*w)^2 > (2*w)*(2*w)+2 := by
  have h : (10*(1+w))^2=100+200*w+100*(w*w) := by grind
  have k : (10+9*w)^2=100+180*w+81*(w*w) := by grind
  have l : (2*w)*(2*w)=4*(w*w) := by grind
  omega
#print axioms stripMargins

theorem continuationOrders (r p a : Nat) (hr : r ≥ 3) (ha : a > p+3) :
   2*(r-2)≥2 ∧ 2*2=4 ∧ a+4-2>a ∧ p+1<a ∧
   2*r+3+r=3+3*r := by omega
#print axioms continuationOrders

end R2456
