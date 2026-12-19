namespace R2456.AnomalyRatioB
theorem inv (a c j b : Int) :
    2*((3*a+4*c*j)+4*c*(1-j)-24*b)+3*a
           = 9*a+8*c-48*b ∧
    3*(3*24)=216 ∧ 24*3=72 := by grind
#print axioms inv
theorem shell :
    (1*2*3*4*5*6*7:Int)=5040 ∧ 7*720=5040 ∧
    105*((1:Int)*5*7-2*3*7+1*3*5)=105*8 ∧
    1*7-1*5=2 ∧ (4:Int)*5040*2=1920*3*7 ∧
    4*5040*(2*8+4*2)=4608*105 ∧
    4*1920+15*4608=15*5120 ∧ 5120=8*640 := by decide +kernel
#print axioms shell
theorem measure (x y m : Int) (p : y=1-x) :
    x+y=1 ∧ x^2*y+y^2*x=x*y ∧
    (x*y*m)*(1-x) = x*y^2*m ∧
    (x*y*m)*(1-y) = x^2*y*m ∧
    (x*y*m)-x*(x*y*m)=x*y^2*m ∧
    x*y*m-m*x*y*(x+y)=0 := by grind
#print axioms measure
theorem momentum (x p v k : Int) :
    x*p+v+((1-x)*p-v)=p ∧
    x*p+v+k-x*(p+k)=v+(1-x)*k ∧
    x*p+v-x*(p+k)=v-x*k ∧
    (1-x)*(x*p+v)^2+x*((1-x)*p-v)^2=x*(1-x)*p^2+v^2 := by grind
#print axioms momentum
theorem logIntegral :
    (60:Int)=1*2*2*3*5 ∧ 60+30+20+15=125 ∧
    125+12=137 ∧ (2*137*5-125*6)*5*36=31*2*60*6*5 ∧
    2*5=10 ∧ 640*36=8*2880 ∧
    9*2880=2*12960 ∧ 4*2=8 := by decide +kernel
#print axioms logIntegral
theorem lower :
    (4:Int)*2=8 ∧ 2*3=6 ∧ 8*3=24 ∧
    (8:Int)*12>5*12 ∧ (2:Int)*6=12 := by decide +kernel
#print axioms lower
end R2456.AnomalyRatioB
