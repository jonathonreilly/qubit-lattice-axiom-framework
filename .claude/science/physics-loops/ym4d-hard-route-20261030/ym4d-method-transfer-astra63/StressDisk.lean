namespace R2456.StressDisk

theorem pair :
   2^8=16^2 ∧ 4=8/2 ∧ 8*9=18*4 ∧ 2*2=4 ∧
   4≤12*3^4 ∧ 4≤2*11*3^4 ∧ 4≤62*3^4 := by decide +kernel
#print axioms pair

theorem roundEq (y h b : Int) :
  (1+(y+h)*(y-h))*2*b=2*b*(1+y^2-h^2) ∧
  (y+h)-(y-h)=2*h := by grind
#print axioms roundEq

-- tau ≤ 2.01 b, and (1-b²)+4/2.01 >= 20/7
theorem chart :
  2*100*10000 < 201*9999 ∧
  (9999*201+400*10000)*7 > 20*10000*201 ∧ 2048>100 := by decide +kernel
#print axioms chart

theorem light (a s : Int) : (a+2*s)^2-a^2=4*a*s+4*s^2 := by grind
#print axioms light

theorem disk :
   2*8*2=32 ∧
   32*(4*201^2+2*201*100*100) ≤ 12^2*100^2*100 ∧
   4*32*(4*201^2+2*201*100*2048) ≤ 23^2*100^2*2048 ∧
   7*125^2 < 20*74^2 ∧ 7*5^2 < 20*3^2 ∧
   (23*125*8)^2 < (5*2*(125-74))^2 * 2048 := by decide +kernel
#print axioms disk

theorem strip (x h : Int) :
   2*(x-h)+2*h=2*x ∧ 2*(x+h)-2*x=2*h := by grind
#print axioms strip

theorem lost :
   2*31*8*(32*2048)^2 ≥ 15*32*((32*2048)^2+31^2) ∧
   15*4*4=15*(2*8) ∧ 8192=4*2048 ∧ 16=2^4 := by decide +kernel
#print axioms lost

def fac : Nat → Nat
 | 0 => 1
 | n+1 => (n+1)*fac n

def ex : Nat → Nat
 | 0 => 1
 | n+1 => 4*(n+1)*ex n + 15^(n+1)
theorem expBound : 5*16*4^8*fac 8 < 2*ex 8 := by decide +kernel
#print axioms expBound

-- 4 times 1−1/3+1/5−1/7+1/9−1/11+1/13 < 10/3
def den := 3*5*7*9*11*13
theorem piBound :
   4*3*(den+den/5+den/9+den/13) <
   10*den+4*3*(den/3+den/7+den/11) ∧
   5*2=10 := by decide +kernel
#print axioms piBound

theorem instrument :
   9*100<2^(2*7) ∧ 8-1=7 ∧
   25*(100*8-5*100-8)>9*8*100 ∧
   3^2=9 ∧ 3*(3-2)=3 ∧ 5+2=7 := by decide +kernel
#print axioms instrument

theorem grid :
  3*(4*9)^2 < (4*16)^2 ∧ 4*2*2048>9 ∧
  18*4^2<17^2 ∧
  7+2*(7+1)≤4*7 ∧
  1024^2=2^20 ∧
  3*4*2048*5*100*1024 >
    25*7*100*(17*16*1024+2*4*2048)+7*25*4*2048*5*1024 := by decide +kernel
#print axioms grid

theorem smear :
   2*4*32+4*4<9*32 ∧ 5+1=6 ∧
   8+2=10 ∧ 2*4=8 ∧ 1+4<8*fac 7 ∧
   64*(6*32)^4*2048 < 2^49 ∧ 4^3=64 := by decide +kernel
#print axioms smear

def n:=9^3
def m:=2^20

theorem price :
   2*m+16 ≤ 2^22 ∧ 5*2^22≤2^25 ∧ 49+25+1=75 ∧
   2^2*2^75=2^77 ∧ n+m<n*m ∧
   2^77+2^75<2^78 ∧
   (n+m)*7^2*1000 < m*(n-1)*5^2*3 ∧
   7^2*1000*1024>3*100^2*1024+100^2*1000 ∧
   10+78=88 ∧ 2*(88+2*(5*8192+8))<170000 := by decide +kernel
#print axioms price

end R2456.StressDisk
