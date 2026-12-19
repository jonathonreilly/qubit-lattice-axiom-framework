namespace R2456.SeedTotal
def g : Rat := 3629/10^6
def v : Rat := 915/10000
theorem small : (3/4:Rat)*(1+6*(93/1000))>(1008/1000)^2 ∧
     (79/10:Rat)^2*((144+67)/10^9) < g^2 ∧
     (3317+219+312+892)/10^6+g <v^2 ∧
     (v+69/10^5)^2<(813/10^5:Rat)*(10228/10^4)^2 ∧
     813*10^5=81300000 ∧ 813<850 ∧ 2*16=32 ∧ 2*32=64 := by decide +kernel
#print axioms small
end R2456.SeedTotal
