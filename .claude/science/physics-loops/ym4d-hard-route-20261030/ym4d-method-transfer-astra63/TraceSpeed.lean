namespace R2456.TraceSpeed
theorem powers : 4*2=8 ∧ 8-4=4 ∧ (2:Int)-8= -6 ∧ 4+2=6 ∧
  2-2*5= -8 ∧ -2*2+5=1 ∧ 2-2*4= -6 ∧ (-2: Int)*4= -8 := by decide +kernel
#print axioms powers
theorem quartic (a b c d : Int) :
  (-a)*(-b)*(-c)*(-d)=a*b*c*d := by grind
#print axioms quartic
theorem energy : 4*2=8 ∧ 8^2=64 ∧ 2^2*4=16 ∧
   16*4=64 ∧ 64>0 := by decide +kernel
#print axioms energy
theorem obstruction (x y : Int) (hx : 0<x) (hy : 0<y) :
    64*x*(x-y)<(8*x)^2 := by
  have hh := Int.mul_pos hx hy
  grind
#print axioms obstruction
end R2456.TraceSpeed
