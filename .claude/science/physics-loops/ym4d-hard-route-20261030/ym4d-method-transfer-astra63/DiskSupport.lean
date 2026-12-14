namespace R2456.DiskSupport

theorem powers :
    (4:Int)+2=6 ∧ (6:Nat)<8 ∧ (3:Nat)<4 ∧
    (4:Int)+1=5 ∧ (5:Int)+1=6 ∧ (4:Int)-6= -2 := by decide
#print axioms powers

theorem truncatedCenter :
   (3:Nat)<4 ∧ 4<2*3 ∧ 2*3<2*4 ∧
   (2:Nat)*4 < 4*3 := by decide
#print axioms truncatedCenter

theorem negativeFraction (m d : Int) (a : 8*d < m) :
   4*(m - 2*d) > 3*m ∧ 4*(m - 2*d) - m > 2*m := by omega
#print axioms negativeFraction

theorem tailMass (r : Int) :
   (2*r)^2=4*r^2 ∧ 4*r^2-r^2=3*r^2 := by grind
#print axioms tailMass

theorem sizeRange (r : Int) (h : 4*r ≤ 1) : 2*(2*r) ≤ 1 := by omega
#print axioms sizeRange

end R2456.DiskSupport
