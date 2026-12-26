/- Finite bookkeeping for the growing-torus calculation only. -/
namespace R2456

theorem orbitCounts : (2:Nat)^4=16 ∧ 2^2=4 ∧ 4=2*2 ∧ 2^3=8 := by decide
#print axioms orbitCounts

theorem dimensions (v:Nat) : 3*4*v=3*v+9*v ∧
    3*4*v=3*(v-1)+9*(v-1)+12 ∨ v=0 := by omega
#print axioms dimensions

theorem multiplicities : (3:Nat)*4=12 ∧ (4-1)*3=9 ∧
    3-1=2 ∧ 3*2=6 ∧ 2*3=6 ∧ 16-1=15 ∧ 6+2=8 := by decide
#print axioms multiplicities

theorem margins : (4:Nat)+1+7=12 ∧ 2*12<32 ∧ 4*5<32 ∧
    2*8<32 ∧ 2*(7+2)<32 ∧ 2*(6+2)<32 ∧
    4+1=5 ∧ 4+1+3=8 ∧ 1+6=7 ∧ 2+4=6 := by decide
#print axioms margins

theorem powers : (9:Nat)=3*2+3 ∧ 2*3=6 ∧ 4*3=12 ∧
    12-3-2*3=3 ∧ 4*3=2*6 ∧ 2*6-3=9 ∧ 9-2=7 ∧ 9+2=11 := by decide
#print axioms powers

theorem pivotConstants : (4:Nat)*1=4 ∧ 2^3=8 ∧ 16=8*2 ∧ 6-2=4 ∧
    3*2=6 ∧ 1+3+2=6 ∧ 12=4*3 ∧ 3+1=4 ∧ 9-6=3 := by decide
#print axioms pivotConstants
end R2456
