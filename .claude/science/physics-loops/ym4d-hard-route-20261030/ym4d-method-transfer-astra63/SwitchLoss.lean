namespace R2456.SwitchLoss
theorem share (h m r i : Int) (hi : i ≤ h)
    (h1 : h ≤ r) (h2 : m - i ≤ r) : m ≤ 2*r := by omega
#print axioms share
theorem factors : 2*4=8 ∧ 8*8=64 ∧ 2*64=128 ∧ 12*128>13 ∧ 6*128>13 ∧
     18=6+6+6 ∧ 6*2=12 ∧ 4*(2+1+1)=16 := by decide +kernel
#print axioms factors
theorem first (a b c d : Int)
  (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hs : 0 < a+b+c)
  (hd : 0 < d) (hh : ¬ (a=0 ∧ b=1 ∧ c=0)) :
   3*a+2*b+4*c+2*d-4 ≥ 2*(d-1)+1 := by omega
#print axioms first
theorem margin : (1/2:Rat) < 74/100 ∧ 74/100 < (998/1000:Rat)^128 ∧
    (997/1000:Rat)^128 < 74/100 ∧ (687/1000:Rat) < (997/1000:Rat)^2 := by decide +kernel
#print axioms margin
end R2456.SwitchLoss
