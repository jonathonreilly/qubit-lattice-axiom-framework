namespace R2456

theorem chargeProfileWeights (n d j e x : Int) :
   2*e + 2*d*(j+1) - (4*d*(n+j+1)+2*e+2*x) =
      -4*d*n-2*d*(j+1)-2*x ∧
   (4*d*(2*n+2+2)+2*(e-1)+4*x+2) = 8*d*(n+2)+2*e+4*x := by grind
#print axioms chargeProfileWeights

theorem chargeProfileRadii :
    4*32=128 ∧ 2*(2+2*2)=12 ∧ 3+1=4 ∧ 1*8 ≤ 16 := by decide
#print axioms chargeProfileRadii

theorem chargeProfilePower (n : Nat) : n+2 ≤ 2^(n+1) := by
  induction n with
  | zero => decide
  | succ n ih =>
      rw [Nat.pow_succ]
      omega
#print axioms chargeProfilePower

theorem chargeProfileBounds (n d x e : Int) (h : 1 ≤ e) (he : e ≤ x) (hn : 0 ≤ n) (hd : 0 ≤ d) :
    8*d*(n+2)+2*(e-1)+4*x+2 ≤ (16*d+8)*(n+1)*x := by
  have h1 := Int.mul_nonneg hd hn
  have h2 := Int.mul_nonneg (a := 16*d+8) (b := n+1) (by omega) (by omega)
  have h3 := Int.mul_nonneg h2 (show 0 ≤ x-1 by omega)
  have h4 := Int.mul_nonneg hn (show 0 ≤ x-1 by omega)
  have h5 := Int.mul_nonneg hd h4
  have h6 := Int.mul_nonneg hd (show 0 ≤ x-1 by omega)
  grind
#print axioms chargeProfileBounds

end R2456
