namespace R2456.WindowSignal

theorem powers :
   9-4+1=6 ∧ 11-6+1=6 ∧
   1+2+2+1=6 ∧ 2+2+4=8 ∧
   (2:Nat)*5-2=8 ∧ 3*2=6 ∧ 2*3-2=4 ∧
   9+1-2=8 ∧ 9-2=7 ∧ 10-8=2 ∧ 4+2=6 := by decide +kernel
#print axioms powers

theorem sum (n : Nat) (h : 1 ≤ n) :
    n+1 ≤ 2*n ∧ n+1+n=2*n+1 ∧ 2*n+1≤3*n := by omega
#print axioms sum

theorem support :
   (10:Nat)^2=100 ∧ 1+1+4+4=10 ∧ 2=2*1 ∧
   2^9=512 ∧ 9=8+1 ∧ 2*4=8 ∧ 4*2=8 := by decide +kernel
#print axioms support

theorem tails : (1:Nat)+1=2 ∧ 2+1=3 ∧
   4*2+2=10 ∧ 8+2=10 ∧ 10+2=12 ∧ 4+2=6 := by decide +kernel
#print axioms tails

end R2456.WindowSignal
