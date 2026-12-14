namespace R2456.StackCode

theorem fractions :
    (4:Nat)*5^8 < 7^8 ∧ (7:Nat)^8*2 < 8^8 ∧ 2*8=16 ∧ 2*16=32 ∧
    2*2*2=8 ∧ 2*3+2=8 ∧ 1+1+2=4 ∧ 3+1=4 := by decide +kernel
#print axioms fractions

theorem margins :
    (1:Nat)*20-2>10 ∧ 40-25-2>10 ∧
    100-25-45-2>10 ∧ 20-2>10 ∧ 40-2>10 ∧
    4*2*2 < 128 ∧ 4*4*4 < 1000 ∧ 4*2*5<1000 ∧
    4*32<1000 ∧ 4*4<64 ∧ 4*2*5<64 ∧ 3*2<8 ∧ 2*4<16 ∧
    2*2*3<16 ∧ 5*3<16 ∧ 2*2*4<100 := by decide +kernel
#print axioms margins

theorem frequency :
    (4:Nat)*4<32 ∧ 1+2<4 ∧ 2*2=4 ∧ 2*4*4<128 ∧
    2*16<128 ∧ 2*8<64 ∧ 4*4<64 ∧ 1+2+4=7 ∧ 2^4=16 ∧ 1*8<100 := by decide +kernel
#print axioms frequency

theorem rankCosts (n m r k : Nat) (hn : m≤2*n)
    (hr : 128*r ≤ m) (hk : 128*k ≤ m) :
    8*(2*(r+k)) ≤ n ∧ 16*(r+k) ≤ n := by omega
#print axioms rankCosts

theorem growth :
    (3:Nat)+1=4 ∧ 1+1+2=4 ∧
    2+2-3=1 ∧ 2+2+1=5 ∧ 8+1=9 ∧
    1*2<4 ∧ 2*2=4 ∧ 3*2=6 ∧
    5*100 < 1000 ∧ 2*128=256 ∧ 4*128=512 := by decide +kernel
#print axioms growth

end R2456.StackCode
