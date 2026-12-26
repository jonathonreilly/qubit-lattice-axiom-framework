namespace R2456.SphereCost

def fac : Nat → Nat
  | 0 => 1
  | n+1 => (n+1) * fac n

-- 2^n E[(H-4)^n] from (1+u/2)^(-8).
def rise : Nat → Nat
  | 0 => 1
  | n+1 => (n+8) * rise n

def centered (n : Nat) : Int :=
  (List.range (n+1)).foldl (fun a j =>
      a + ((fac n / (fac j * fac (n-j)) * rise j : Nat) : Int)
        * (-8 : Int)^(n-j)) 0

theorem moments :
    rise 4 = 495 * 2^4 ∧
    centered 2 = 2*2^2 ∧ centered 4 = 15*2^4 ∧ centered 6 = 265*2^6 ∧
    265 ≤ 17^2 ∧ 2*15 ≤ 6^2 ∧ 17+3*6=35 := by decide +kernel
#print axioms moments

-- The time and radius estimates use exp(s)-1 ≤ s/(1-s/2), s≤3/28.
theorem sphere :
    2*14=28 ∧ 2*3*28=3*4*14 ∧
    3*53*14+6*28*14+59*28 < 28*53*14 ∧
    15*56*7 ≤ 14*53*8 ∧
    16*3*7=2*6*7*4 ∧
    8*(343+9*49+36*7+54) ≤ 9*3*343 ∧
    8*4^2*2^2 ≤ 23^2 ∧ 35*3^2 ≤ 8*3*4^2 ∧
    8*2^2=2*16 ∧
    100*(23*30+16)<79*30^2 := by decide +kernel
#print axioms sphere

theorem recurrence (x n : Int) :
   (4*n^2*x^2+2*n)-4*n^2*x^2=2*n ∧
   2*n*(2*n+1)=4*n^2+2*n ∧
   (2*3)*(4*5)*(6*7)=fac 7 := by
   refine ⟨?_, ?_, ?_⟩
   · grind
   · grind
   · decide +kernel
#print axioms recurrence

def ex : Nat → Nat
  | 0 => 1
  | n+1 => 5*(n+1)*ex n + 54^(n+1)

theorem loss :
   4*82*999*30000*5 ≥ 54*(30000^2+999^2) ∧
   100*(82^2+1)*(82^2+4)*(82^2+9)*(1+6*82)
      < 101*82^6*(6*82) ∧
   101*25*ex 7*5^22*fac 29 < 4*100*ex 29*fac 7 := by decide +kernel
#print axioms loss

-- x^4 (1-x)^4 / (1+x²), the integral of the polynomial quotient, log 2.
theorem elementary (x : Int) :
   x^4*(1-x)^4=(1+x^2)*(x^6-4*x^5+5*x^4-4*x^2+4)-4 := by grind
#print axioms elementary

theorem prices :
   3+21+4*21=22*3+14+28 ∧
   2*250*(5*3^4+5*3+1) > 173*5*3^5 ∧
   22*82*250 < 373*173*7 ∧
   373+1=374 ∧ 2*(380-374)=12 ∧
   (23*30+16)*2^12*100+9*30^2*100 < 79*30^2*2^12 ∧
   21*100<46^2 ∧ 21*5*40>5*100+2*46*40 := by decide +kernel
#print axioms prices

theorem detector :
   7+1=8 ∧ 8*50=400 ∧
   1+8/4=3 ∧
   (16*3*400^4)^2*5 ≤ (2^34)^2*8*fac 7 ∧
   495 ≤ 23^2 ∧
   3*23*7*40*100 < 60*4*50^2*5 ∧
   (8^3*13*8^4)^2*5 ≤ (2^19)^2*8*fac 7 ∧
   3*4+1=13 ∧ (5*30+50)*7<50*30 ∧
   19+380+34=432+1 ∧ 7<5*2 := by decide +kernel
#print axioms detector

theorem null (x y : Int) :
   ((x+y)+(x-y)=2*x) ∧ ((x+y)-(x-y)=2*y) ∧
   4*5<3*7 ∧ 100<2^7 ∧ 450=432+18 ∧
   4*18>35+7*5 ∧ 2*450=900 := by grind
#print axioms null

end R2456.SphereCost
