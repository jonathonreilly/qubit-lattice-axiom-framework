namespace R2456

theorem rowDiffPrices : 4*2^3=32 ∧ 2+32=34 ∧
    2*2=4 ∧ 1+1=2 ∧ 2*4=8 := by decide
#print axioms rowDiffPrices

theorem rowDiffExponents (r : Nat) (hr : 0<r) :
    4*r+1-1=2*(2*r) ∧ 1<4*r+1 ∧ 2*(2*r)<4*r+1 := by omega
#print axioms rowDiffExponents

theorem rowDiffBlank (a d w : Nat) (ha : 4*d+1≤a) (hw : w≤d) :
  let h := (a+1)/2
  let s := 2*(2*d)+2*h
  a≤2*h ∧ s≤2*a ∧ a≤s-2*w := by
  dsimp
  omega
#print axioms rowDiffBlank

end R2456
