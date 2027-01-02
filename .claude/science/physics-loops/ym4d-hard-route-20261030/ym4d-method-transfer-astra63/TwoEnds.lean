namespace R2456.TwoEnds

theorem coeffs : 3 * (2:Int) = 6 ∧ 2 * 3 = 6 ∧
  4 * 6 = 24 ∧ 6 * 64 = 384 ∧ 4 * 16 = 64 ∧
  36 * 2 = 72 ∧ 36 * 3 = 108 ∧ 36 * 4 = 144 ∧
  24 * 3 + 36 = 108 ∧ 3 * 4 = 12 := by decide +kernel
#print axioms coeffs

theorem scalar (s x : Int) :
    s*s-(s+x)*s+x*(s+x) = x*x := by grind
#print axioms scalar

theorem signs (b x bx bb xx : Int) :
    2*(b*(bx-bb)-x*(xx-bx))=2*(b+x)*bx-2*b*bb-2*x*xx := by grind
#print axioms signs

theorem polarized (xx xy yy bx byy bb : Int) :
    (xx - 2*bx + bb)-(yy - 2*byy+bb)=xx+xy-2*bx-xy-yy+2*byy := by omega
#print axioms polarized

theorem rearrange (xv yv h z t d : Int)
    (hh : -2*xv+2*yv=3*h+36*(z-2*t+2*d)) :
    3*h+2*(xv-yv)+36*(z+2*d)=72*t := by omega
#print axioms rearrange

end R2456.TwoEnds
