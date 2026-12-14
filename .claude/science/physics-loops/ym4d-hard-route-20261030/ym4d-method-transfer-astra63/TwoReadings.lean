namespace R2456.TwoReadings

theorem exponents :
    (2:Int)*(-1)+(-1) = -3 ∧ (3:Int)-3=0 ∧
    1-3= -2 ∧ (1:Int)+1-2=0 ∧ (3:Int)+2*(-1) = 1 ∧
    (1:Int)-3+1 < 0 ∧ (3:Nat) < 4 := by decide
#print axioms exponents

theorem wordPrice (r : Int) (a : r ≤ 2) : r-2 ≤ 0 := by omega
#print axioms wordPrice

theorem cutMargin (p eps kappa c : Int)
   (a : p*(eps+kappa) < c) : -c+eps*p+kappa*p < 0 := by grind
#print axioms cutMargin

theorem shellMargin (eps kappa c : Int)
   (h : (3-c)*kappa < c*eps) : -eps*c+kappa*(3-c) < 0 := by grind
#print axioms shellMargin

theorem momentMargin (eps kappa beta p n : Int)
    (h : 1+2*eps*p+2*kappa*p < 2*(eps-beta)*n) :
    1+2*beta*n-2*eps*(n-p)+2*kappa*p < 0 := by grind
#print axioms momentMargin

theorem frequencyEnd (beta : Int) (h : beta > 0) :
    1-beta-2 < -1 ∧ -1-2= -3 ∧ 1+1-3= -1 := by omega
#print axioms frequencyEnd

end R2456.TwoReadings
