namespace R2456

theorem angularPowers (j : Nat) (hj : j ≤ 2) :
    (1+2*j)+(5-2*j)=6 ∧ 4-2*j+1=5-2*j ∧ 4-2*2=0 := by omega
#print axioms angularPowers

theorem rayRectangle :
   10 * (8 * 512^2 + 8*(256-8)*256) < 256*512^2 ∧
   (512:Nat)=2*256 ∧ 8+8=16 := by decide
#print axioms rayRectangle

theorem rayTail : (9:Nat)*5*4=9*20 ∧ 9*3=27 ∧
   2*5-4*2+3=5 ∧ 2*5-4+3=9 ∧ 2*3-2*2=2 ∧
   9-8=1 ∧ 27-20=7 ∧ 5-4=1 ∧ 9>2*4 ∧ 27>20 := by decide
#print axioms rayTail

theorem traceReflection :
   (4:Nat)*5=2*10 ∧ 10-1=9 ∧ 9-2*3=3 ∧ 8*(8-2)*10*(10-2)>0 ∧
   8+2+2=12 := by decide
#print axioms traceReflection

theorem planeScale (r : Nat) :
   2+1+r=3+r ∧ 1+(3+r)=4+r ∧ 4+2=6 := by omega
#print axioms planeScale

end R2456
