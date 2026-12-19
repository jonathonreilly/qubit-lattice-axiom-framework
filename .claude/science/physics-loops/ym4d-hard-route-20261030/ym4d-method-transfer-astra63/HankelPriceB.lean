namespace R2456.HankelPriceB

theorem derivative (d k v u h : Int) :
     2*d*(v-u)-2*d*(v-u-(k-h)) = 2*d*k -2*d*h := by grind
#print axioms derivative
theorem endpoint (j h d : Int) :
    (j*j-h*h)-2*d*0=j^2-h^2 ∧
    (j - h)*0 = 0 := by constructor <;> grind
#print axioms endpoint
theorem exponents (a : Int) :
    (-3:Int)+2 = -1 ∧ (4:Int)+2-8 = -2 ∧
    2*a-3*a = -a ∧ 1+2-2 = 1 ∧ 2+4+1=7 := by omega
#print axioms exponents
def inner : Rat := (8/45)/7+(4/3)*(1/5-1/7)+2*(1/3-2/5+1/7)
theorem integral : inner = 16/63 ∧
    4*(1*2*3*4*5*6*7)*inner = 5120 ∧
    (8/5120:Rat)=1/640 ∧
    (4:Rat)/2=2 ∧ 1+2=3 ∧ 1/2+1/2=(1:Rat) := by decide +kernel
#print axioms integral
theorem sumDerivative (a b z : Int) :
    2*a*(-b*z)+2*b*(a*z-b) = -2*(b*b) := by grind
#print axioms sumDerivative
end R2456.HankelPriceB
