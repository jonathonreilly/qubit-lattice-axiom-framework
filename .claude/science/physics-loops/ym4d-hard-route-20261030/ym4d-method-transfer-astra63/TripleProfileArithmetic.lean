namespace R2456

theorem tripleProfileWeights (n d j e x : Int) :
   2*e + 3*d*(j+1) - (6*d*(n+j+1)+2*e+3*x) =
      -6*d*n-3*d*(j+1)-3*x ∧
   (6*d*(2*n+2+2)+2*(e-1)+6*x+2) = 12*d*(n+2)+2*e+6*x := by grind
#print axioms tripleProfileWeights

theorem tripleProfileStep (d n : Int) :
    2*d*n + 3*(-2*d*n) + 1 - (4*d+1) = 2*(-2*d*(n+1)) := by grind
#print axioms tripleProfileStep

theorem tripleProfileBounds (n d x e : Int) (h : 1 ≤ e) (he : e ≤ x) (hn : 0 ≤ n) (hd : 0 ≤ d) :
    12*d*(n+2)+2*e+6*x ≤ (24*d+8)*(n+1)*x := by
  have h1 := Int.mul_nonneg hd hn
  have h2 := Int.mul_nonneg (a := 24*d+8) (b := n+1) (by omega) (by omega)
  have h3 := Int.mul_nonneg h2 (show 0 ≤ x-1 by omega)
  have h4 := Int.mul_nonneg hn (show 0 ≤ x-1 by omega)
  have h5 := Int.mul_nonneg hd h4
  have h6 := Int.mul_nonneg hd (show 0 ≤ x-1 by omega)
  grind
#print axioms tripleProfileBounds

theorem tripleProfileCone :
  6-1+1=6 ∧ 6+2+2=10 ∧ 2*5=10 ∧ (3:Nat)*5=15 ∧ 7+2=9 := by decide
#print axioms tripleProfileCone

end R2456
