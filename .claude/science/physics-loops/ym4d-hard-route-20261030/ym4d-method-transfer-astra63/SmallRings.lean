namespace R2456.SmallRings
theorem scaling : 2+2=4 ∧ 4+1=5 ∧ 2^4=16 ∧ 2+6=8 ∧ 6+4=2*5 ∧
  6*64=384 ∧ 384=16*24 ∧ 384=16*2*12 ∧ 24*3=36*2 ∧ 3*2>5 := by decide +kernel
#print axioms scaling
theorem limits : (3:Int)-2*2= -1 ∧ 4-3=1 ∧
   (6:Int)-1-1-2=2 ∧ 2*5+3<2*10 ∧ 2*4>7 ∧ 7>2*3 ∧
   2*2-3=1 ∧ 6-1=5 ∧ 2*2-2=2 ∧ 3-2=1 := by decide +kernel
#print axioms limits
theorem lost (x y : Int) (h : 0 ≤ x) (k : 2*x+y=2) : 1<32*x+y := by grind
#print axioms lost
theorem remove (x y z : Int) (p : x+y-2*z=0) (q : -x+y-2*z=0) : x=0 := by grind
#print axioms remove
theorem combine (s t b d : Int) (h : (s-t)^2*b= -8*s*d) (e : s*d=t*d) :
    (s+t)*(4*d+(s+t)*b)=4*s*t*b := by grind
#print axioms combine
end R2456.SmallRings
