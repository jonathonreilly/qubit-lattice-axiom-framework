import Init
namespace Scale
set_option maxRecDepth 10000
set_option maxHeartbeats 2000000

-- Power bookkeeping only, no real analysis or Wilson input.
theorem spatial : (2/5 : Rat) < 1/2 ∧ (3/8 : Rat) < 2/5 ∧
    (1/2 : Rat) - 1/8 = 3/8 ∧ 3*(1/8 : Rat) = 3/8 ∧
    (1 : Rat) - 2*(1/8) > 3/8 ∧ (3/8 : Rat) > 1/4 := by decide +kernel
#print axioms spatial

theorem thermal : (3/8 : Rat)/4 = 3/32 ∧
    (3/8 : Rat)*3/4 = 9/32 ∧
    (3/8 : Rat) - 3/32 = 9/32 ∧ (3/16 : Rat) < 9/32 ∧
    (9/32 : Rat) < 1/2-3/32 ∧ (9/32 : Rat) < 5-1-3/32 ∧
    (9/32 : Rat) < 5-2 ∧ (3 : Nat)*2 = 6 ∧ (3 : Nat)*3 = 9 := by decide +kernel
#print axioms thermal

theorem scales : (3 : Nat)*5 = 15 ∧ (1 : Rat)+15 < 15-1/2+2 ∧
    (1 : Rat)+15 < (1+15)*(3/2) ∧ (1 : Nat)+2*5+2 < 1+15 ∧
    (2 : Nat)^3*2 = 16 ∧ (2 : Nat)^4-1 = 15 ∧ (1 : Rat)/4 + 1/8 < 1 ∧
    (1 : Rat)/8*8 = 1 := by decide +kernel
#print axioms scales

end Scale
