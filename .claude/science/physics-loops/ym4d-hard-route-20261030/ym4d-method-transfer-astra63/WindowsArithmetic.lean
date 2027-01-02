/- Fixed constants of XLIV and XLV only -/
namespace R2456
theorem windowMargins : (1:Nat) + 15 = 16 ∧
    (7:Nat)<10 ∧ 2*2*100<500 ∧ 500<1000 ∧
    2*2*2*2 = 16 ∧ 2^4=16 ∧
    (2:Nat)^4 + 2^3 + 2^2 + 2 + 1 = 31 ∧
    31 < 341 := by decide
#print axioms windowMargins
theorem uniformTiles : (1:Nat) < 2 ∧
    2 + 2 = 2 * 2 ∧ 2^4 < 4^4 ∧ 2*4=8 ∧
    4*2^3+3*2^2+2*2+1=49 ∧ 4*16=64 := by decide
#print axioms uniformTiles
end R2456
