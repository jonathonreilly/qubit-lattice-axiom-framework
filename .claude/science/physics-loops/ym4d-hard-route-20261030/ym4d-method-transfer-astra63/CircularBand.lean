namespace R2456.CircularBand

theorem profile : 3 * (4:Nat)^2 = 2*24 ∧ 4=2^2 ∧ 3+2*2=7 ∧ 4/2=2 := by decide +kernel
#print axioms profile
theorem weights : (3:Int) + 2 - 1*2=3 ∧ 2*3-2=4 ∧ 1+2=3 ∧
    (-3: Int) + 4 = 1 ∧ -2 + 3=1 ∧ -2+1+3=2 ∧ -2+1-2= -3 ∧
    2+4=6 ∧ 2*2+1=5 ∧ (2:Int)-3= -1 := by decide +kernel
#print axioms weights
theorem detector (u v : Int) (h : u < v) :
   0 < 2 * (v-u) ∧ (2*u - 2*v) < 0 := by omega
#print axioms detector
theorem row : (2:Int)*2=4 ∧ 2*2*2=8 ∧ -2*2= -4 ∧
    2*2*(2: Int)=8 ∧ 2*24=48 ∧ 4*2=2^3 ∧ 2*(2^2-0^2)=8 := by decide +kernel
#print axioms row
theorem difference (x y a b c d h j k t : Int)
   (h1 : x+y+a-b=c+d+h+j)
   (h2 : y-b+k=d+j-t) :
      c=x+a-k-h-t := by omega
#print axioms difference

end R2456.CircularBand
