namespace R2456.FlatMeasurements
theorem orders (z : Int) :
  (1 - (z-1)) = -(z-2) ∧
  (-z)*(1-(z-1)) = (z-2)*z ∧
  (z+1+1)*(-z)*(1-(z-1)) = (z-2)*z*(z+2) ∧
  (z+2+2)*(z+1+1)*(-z)*(1-(z-1)) = (z-2)*z*(z+2)*(z+4) := by grind
#print axioms orders
theorem conjugacy (x p dp : Int) :
  -2*(1-x)*(1-(1-x))*dp + (4-6*(1-x))*p =
    2*p - (2*x*(1-x)*dp + (4-6*x)*p) ∧
  2*x*(2*x*(1-x)*dp+(4-6*x)*p) =
    4*((2*x-3*x^2)*p+(x^2-x^3)*dp) := by grind
#print axioms conjugacy
theorem angular (x : Int) :
   30*x^2*(1-x)^2 = 5*6*x^2*(1-x)^2 ∧
   2*(10*x*(1-x)*(x^2+(1-x)^2)) =
     5*(4*x^3*(1-x)+4*x*(1-x)^3) ∧
   x^2*(1-x)^2 = x^2-2*x^3+x^4 ∧
   x*(1-x)*(x^2+(1-x)^2) = x-3*x^2+4*x^3-2*x^4 ∧
   x^4+(1-x)^4 = 1-4*x+6*x^2-4*x^3+2*x^4 ∧
   x*(1-x)+(1-x)*x+x^2+(1-x)^2 = 1 := by grind
#print axioms angular
theorem normalization :
  30*((20:Int)-2*15+12)=60 ∧
  10*((30:Int)-3*20+4*15-2*12)=60 ∧
  5*((60:Int)-4*30+6*20-4*15+2*12)=2*60 ∧
  (4:Int)*3=2*6 ∧ (4:Int)*3*2*1=24 ∧ 5*24=120 := by decide +kernel
#print axioms normalization
theorem harmonic :
   2*180 = 6*60 ∧ 3*180=6*(60+30) ∧
   4*165=6*(60+30+20) ∧ 5*150=6*(60+30+20+15) ∧
   6*137=6*(60+30+20+15+12) ∧
   30*((165:Int)-2*150+137)=6*10 ∧
   10*((180:Int)-3*165+4*150-2*137)=11*10 ∧
   5*((180:Int)-4*180+6*165-4*150+2*137)=2*31*10 := by decide +kernel
#print axioms harmonic
theorem endpoint :
   (9:Int)*2880=2*12960 ∧ (8:Int)*2880=640*36 ∧
   (16:Int)*2*6=32*6 ∧ (16:Int)*2*27=16*9*6 ∧
   (6:Int)>0 ∧ (11:Int)>6 ∧ (31:Int)>11 := by decide +kernel
#print axioms endpoint
end R2456.FlatMeasurements
