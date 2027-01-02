namespace R2456.CurlTriple
theorem polarize (a b c d : Int) :
   (a+b)^2-(c+d)^2-(a^2-c^2)-(b^2-d^2)=2*(a*b-c*d) := by grind
#print axioms polarize
theorem radial (a b c u v w h j : Int) :
    a*(-w-h*v+j*u)-(-(c*u+2*b*v+a*w)-h*(b*u+a*v)+j*a*u)
      = 2*b*v+(c+h*b)*u := by grind
#print axioms radial
theorem mix (b c h z y u v : Int) :
    2*b*(z*u+y*v)+(c+h*b)*y*u-y*(2*b*v+(c+h*b)*u)=2*b*z*u := by grind
#print axioms mix
theorem energy :
   2*5=6+2+2 ∧ 5=3+2 ∧ 5=4+1 ∧ 2*5=10 ∧ 3*5=15 := by decide +kernel
#print axioms energy
theorem ratios :
   2*12=2^2*3*2 ∧ 2*2*2*2=16 ∧ 2*1=2 ∧
    12*2=24 ∧ 6*2=12 ∧ 2*31=62 := by decide +kernel
#print axioms ratios
theorem residual (a b c : Int) :
  2*(6*a+11*(6*b)+31*(12*c))=12*(a+11*b+62*c) := by grind
#print axioms residual
end R2456.CurlTriple
