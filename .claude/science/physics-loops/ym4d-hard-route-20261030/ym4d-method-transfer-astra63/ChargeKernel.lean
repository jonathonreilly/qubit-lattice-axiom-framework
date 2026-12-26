namespace R2456.ChargeKernel
theorem kernel (a b c d i j k l w : Int) :
   (w*a-2*i*k)*(w*b-2*j*l) - (w*c-2*i*l)*(w*d-2*j*k) =
   w*(w*a*b-w*c*d-2*a*j*l-2*b*i*k+2*c*j*k+2*d*i*l) ∧
   -(a*(-2*w*b+8*j*l)-c*(-2*w*d+8*j*k)-d*(-2*w*c+8*i*l)+b*(-2*w*a+8*i*k))
      = 4*(w*a*b-w*c*d-2*a*j*l-2*b*i*k+2*c*j*k+2*d*i*l)
   := by grind
#print axioms kernel
theorem coords (s : Int) : s-1 + 2 = s+2-1 ∧
   -(-2) = (2:Int) ∧ 4*2 = (8:Int) ∧ 2 * 2 = (4:Int) := by grind
#print axioms coords
end R2456.ChargeKernel
