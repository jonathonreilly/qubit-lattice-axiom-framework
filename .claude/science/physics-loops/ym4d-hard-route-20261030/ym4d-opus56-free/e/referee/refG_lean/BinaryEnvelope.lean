namespace R2456.BinaryEnvelope
set_option maxHeartbeats 0
def B : Rat := 140747/100000
def h : Rat := 109307/100000
def a (j : Nat) := (B^j-1)/(B^j+1)
def p (j : Nat) := (B^j+1)/(2*h^(2*j))
def d (j : Nat) := (if j=1 then (63/1000:Rat) else 13/100)*((1+a j)/2)^3
def z : Rat := 415/1000
theorem hydro : (1115/1000:Rat)^3 < (11774/10000:Rat)^2 ∧
    (29/1000:Rat)^3 < (494/100000:Rat)^2 ∧
    (37/10000:Rat)^3 < (226/1000000:Rat)^2 ∧
    (11774/10000:Rat)+2*494/100000+226/1000000 < 1188/1000 ∧
    1+188/1000*((26/100:Rat)/z)^6 < 1012/1000 := by decide +kernel
#print axioms hydro
theorem radicals : (1063/1000:Rat)^27 > 52/10 ∧
    (113/100:Rat)^27 > (52/10)^2 ∧
    a 1 ^3+d 1 < (1+d 1)*(26/100:Rat)^3 ∧
    a 2 ^3+d 2 < (1+d 2)*z^3 := by decide +kernel
#print axioms radicals
theorem prices : (1008/1000:Rat)*p 1^81*(1+d 1)^27*(1012/1000) <262/100 ∧
    (1008/1000:Rat)^2*p 2^81*(1+d 2)^27*(1188/1000) <110 ∧
    (110:Rat)<(21/2)^2 := by decide +kernel
#print axioms prices
end R2456.BinaryEnvelope
