namespace R2456.Sheet
def s : Rat := 17/20
def T := 1+s^2/24
theorem basic : 1/5 < s/(4+s^2/6) ∧ s/(4+s^2/6) = s/(4*T) ∧
    0 < s ∧ 1 < T := by decide +kernel
#print axioms basic
theorem degree : (3*T/2)^8 * (2/3:Rat)^9 < 1 ∧
    (2*T)^8*(1/2:Rat)^9 < 1 ∧ (3*T/2)^2 * (2/3:Rat)^3 ≤ (17/20:Rat)^2 ∧
    (2*T)^2*(1/2:Rat)^3 ≤ (3/4:Rat)^2 := by decide +kernel
#print axioms degree
end R2456.Sheet
