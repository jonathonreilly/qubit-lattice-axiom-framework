namespace R2456.WindowPrice

theorem margins : (2:Nat)*4=8 ∧ 8/2-1≥8/4 ∧ 3+2<10 ∧ 4>2 ∧ 4=2*2 ∧
   1+2+4=7 ∧ 2^3=8 ∧ 2^4=16 ∧ 128>32 ∧ 4*32=128 := by decide +kernel
#print axioms margins

theorem scale : (3:Nat)+1=4 ∧ 5-4=1 ∧ 4-3=1 ∧ 2*(3+1)-1=7 ∧
    2*3+1=7 ∧ 2*3+2=8 ∧ 2*4-1=7 ∧ 1+2+2=5 ∧ 2+1=3 := by decide +kernel
#print axioms scale

theorem area (r : Nat) : (2*r)^3=8*r^3 ∧ (2*r)^2=4*r^2 ∧
   (2*r)^3*(2*r)=16*r^4 ∧ (2*r)^2*r=4*r^3 := by
   constructor
   · rw [Nat.mul_pow]
   constructor
   · rw [Nat.mul_pow]
   constructor
   · rw [← Nat.pow_succ,Nat.mul_pow]
   · rw [Nat.mul_pow,Nat.mul_assoc,← Nat.pow_succ]
#print axioms area

theorem accounts (k r w : Nat) :
    (k*r)^3 = k^3*r^3 ∧ r^2*r=r^3 ∧ (2*w+2*w)=4*w ∧
    (8*w)/2 - w ≥ (8*w)/4 := by
   refine ⟨Nat.mul_pow k r 3,rfl,?_,?_⟩ <;> omega
#print axioms accounts

end R2456.WindowPrice
