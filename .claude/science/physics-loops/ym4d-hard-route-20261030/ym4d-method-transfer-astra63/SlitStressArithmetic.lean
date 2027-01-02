namespace R2456

theorem rootComparison (l x y : Int) :
    (l^2+x^2-y^2)^2+4*x^2*y^2 = (x^2+y^2-l^2)^2 + 4*x^2*l^2 ∧
    (x^2+2*x*l)^2 - (x^4+4*x^2*l^2) = 4*x^3*l := by grind
#print axioms rootComparison

theorem stressBuffers (t s : Int) (h : -1 ≤ s) (k : s ≤ 1) :
    t-3 < t+s-1 ∧ t-3 < t-s-1 ∧ (t+s-1)+2+(t-s-1) = 2*t := by grind
#print axioms stressBuffers

end R2456
