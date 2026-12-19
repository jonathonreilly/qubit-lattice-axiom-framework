namespace R2456.DiagonalOrders
theorem scalar (j m n : Int) :
   2*(j+2) = 2*j+2+2 ∧
   ((2*m+n)*(2*n+2*m) - (2*n+2*m)*(2*m+n))=0 ∧
   2*(j+2)+2*m = 2*(j+2+m) := by grind
#print axioms scalar
theorem euler (j : Int) :
  (j+2)^2 = 2*(j+2)+(j+2)*j ∧
  2*(j+2) = 2*j+4 ∧ (j+2)+(j+2)=2*(j+2) ∧
  (j+2)+(j-2)=2*j := by grind
#print axioms euler
theorem cluster (b n a : Nat) (h : 2 < b) (hz : 0 < a) :
    2 < b+2*n ∧ 0 < 2*a+n ∧ 0 < n+2 := by omega
#print axioms cluster
theorem regular (j l k t : Int) :
  (j+1)+(l+1)+2=j+l+4 ∧ j+2+l+2=(j+l+2)+2 ∧
   k+(t+1)-1 = k+t ∧ 4-1=(3:Int) := by grind
#print axioms regular
theorem boundary (x y z v : Int) :
  x*(y+z)+v*y = x*y+x*z+v*y ∧
  (x+y)*z+v*(x+y) = x*z+y*z+v*x+v*y := by grind
#print axioms boundary
theorem koszul (r k j a : Nat) (hr : 0 < r)
   (hj : j < 3*r) (ha : a ≤ j) :
   0 < k+3*r-a ∧ j+1 < 3*(r+1) ∧ 1 < 3*r := by omega
#print axioms koszul
theorem pair (j k w : Int) :
    (j+2)*(k+w) = j*(k+w)+2*(k+w) ∧
    (j-2)+(k+2) = j+k ∧ (k+1)-1=k := by grind
#print axioms pair
end R2456.DiagonalOrders
