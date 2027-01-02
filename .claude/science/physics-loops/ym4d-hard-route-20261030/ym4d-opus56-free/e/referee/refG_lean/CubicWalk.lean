namespace R2456.CubicWalk
set_option maxHeartbeats 0
set_option maxRecDepth 10000
def b : Rat := 17/20
def u : Rat := 2064/10000
def w : Rat := 2881/100000
def y : Rat := 4261/100000
def z : Rat := 354/10000
def poly (q a x : Rat) := 1-a*x+q*x^2
def zs (x : Rat) :=
   1/((1-x^2)^18*(poly 3 4 x)^2*(poly 3 1 x)^8*(poly 3 (-2) x)^8)
def zc (x : Rat) :=
   1/((1-x^2)^108*(poly 5 6 x)^2*(poly 5 3 x)^12*
        (poly 5 0 x)^24*(poly 5 (-3) x)^16)
def low (x a c d : Rat) := 1+4*(a*x^3+c*x^4+d*x^5)
def resS (x : Rat) := zs x - low x 6 9 36
def resC (x : Rat) := zc x - low x 27 81 324
def resA (x : Rat) :=
   let g := 4*27*x^3
   let h := 4*81*x^4
   let i := 4*324*x^5
   let j := 4*(2295/2)*x^6
   let k := 4*5508*x^7
   let l := 4*(52731/2)*x^8
   let m := 4*108405*x^9
   resC x - (j+k+l+m+(g^2+h^2)/2 + g*h+g*i+g*j+h*i+g^3/6)
def fac (i : Nat) := (List.range i).foldl (fun v x => v*(x+1)) 1
def term (n i : Nat) := (b/2)^(2*i+n)/(fac i*fac (i+n+1):Rat)
def lower (n : Nat) := ((List.range 10).map (term n)).sum
def upper (n : Nat) := lower n + term n 10/(1-(b/22)^2)
theorem bounds : lower 1 > (20637/100000:Rat)*upper 0 ∧
    upper 1 < u * lower 0 ∧ upper 2 < w * lower 0 ∧
    upper 3 < (304/100000:Rat)*lower 0 ∧ upper 4<(257/1000000:Rat)*lower 0 ∧
    u^2<y ∧ (3/2:Rat)*w^2<z^2 ∧ b^2/(8*4)<z ∧ b^2/(8*3)<y ∧
    b^2/24<1/24 ∧ 1/b>u ∧ b/6<20637/100000 ∧
    (1001/1000:Rat)^3 < 1008/1000 := by decide +kernel
#print axioms bounds
theorem allTail : 5*y<1 ∧ z<y ∧ 3*(6/100:Rat)<1 ∧
    resS y < 407/10^8 ∧ resC y <82/10^6 ∧
    (7/6:Rat)^2*y<6/100 ∧
    36/54*(y/(6/100))^6*resS (6/100) <3/10^6 ∧
    resA z < 36/10^9 ∧
    (262/100:Rat)*(resA z+9*(27*w^6+81*w^8)) < (69/100000:Rat)^2 := by decide +kernel
#print axioms allTail
def cyc (n : Nat) (a b : Int) : Int :=
  let x := (List.range (n-1)).foldl (fun v _ => (v.2,a*v.2-b*v.1)) ((2:Int),a)
  x.2
def two (n : Nat) : Int :=
   cyc n 4 3 +4*cyc n 1 3+4*cyc n (-2) 3+9*(1+(-1)^n)
def three (n : Nat) : Int :=
   cyc n 6 5 +6*cyc n 3 5+12*cyc n 0 5+8*cyc n (-3) 5+54*(1+(-1)^n)
theorem traces : two 1=0 ∧ two 2=0 ∧ two 3=6*6 ∧ two 4=8*9 ∧ two 5=10*36 ∧
    three 1=0 ∧ three 2=0 ∧ three 3=6*27 ∧ three 4=8*81 ∧
    three 5=10*324 ∧ three 6=6*2295 ∧ three 7=14*5508 ∧
    three 8=8*52731 ∧ three 9=18*108405 ∧
    2*27*2=108 ∧ 2*9=18 ∧ 3*2=6 ∧ 3*2^2=12 ∧ 2^3=8 := by decide +kernel
#print axioms traces
end R2456.CubicWalk
