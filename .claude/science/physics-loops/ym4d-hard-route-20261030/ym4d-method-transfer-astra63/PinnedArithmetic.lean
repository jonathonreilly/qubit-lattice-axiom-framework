/- Integer margins and powers in XVIII. -/
namespace R2456
theorem pinsGeometry : (4:Nat)+1 = 5 ∧ 2*5+1=11 ∧
    2*5+11 ≤ 24 ∧ 10-2=8 ∧ 10-4>4 ∧
    2*4=8 ∧ (4+1:Nat)<6 ∧ 3<10 ∧ 4*2<100 ∧
    10*2>4+4 ∧ 2^4=16 ∧ 4-1=3 ∧ 4*4=16 := by decide
#print axioms pinsGeometry
theorem pinsScales : (8:Nat)*2=16 ∧ 8+16=24 ∧ 1000-24=976 ∧
    8*10<976 ∧ 1000/100 = 10 ∧ 10-8=2 ∧ 2*500=1000 ∧
    2*10>8 ∧ 10*4=40 ∧ 4+4=8 ∧ 3<4 ∧ 4-3=1 := by decide
#print axioms pinsScales
theorem pinsWindows : (32:Nat)=2*16 ∧ 32=4*8 ∧
    4-1=3 ∧ 8=2*4 ∧ 16=2*8 ∧ 2*5=10 ∧ 6+5=11 ∧ 2*3=6 ∧
    2*(4+2)<16 ∧ 2^4*4=64 := by decide
#print axioms pinsWindows
end R2456
