namespace R2456.Extensions
set_option maxHeartbeats 0
set_option maxRecDepth 10000
def b : Rat := 17/20
def u : Rat := 2064/10000
def w : Rat := 2881/100000
def j : Rat := 304/100000
def t : Rat := 24/10^6
def h : Rat := 831/10^6
def low : Rat := 109307/100000
def ft (i : Nat) : Nat := (List.range i).foldl (fun z k => z*(k+1)) 1
def term (x : Rat) (n : Nat) := (x/2)^(2*n)/(ft n*ft (n+1):Rat)
def top (x : Rat) := ((List.range 10).map (term x)).sum+term x 10/(1-(x/22)^2)
def ch (n : Nat) := b^(2*n)/(ft (2*n):Rat)
def S : Rat := 171/1000
def Y : Rat := 113/100
def C : Rat := 127/100
theorem moments : 6*b<22 ∧ (top (2*b)-1)/(2*low^2)<S ∧
    (top (6*b)+6*top (4*b)+15*top (2*b)+10)/(32*low^6)<Y ∧
    ((List.range 8).map ch).sum + ch 8/(1-(b/17)^2)<C*low ∧
    (1+6+15+10=32) ∧ 17*18>17^2 := by decide +kernel
#print axioms moments
def cost (i l : Nat) := Y^(81-i)*C^(6*l)*S^(3*i)
theorem bands : cost 3 0 <(41*u^3)^6 ∧ cost 4 0<(78*u^4)^6 ∧
    cost 5 1 <(195*u^5)^6 ∧ cost 7 4<(1600*u^7)^6 ∧
    j/u < w ∧ w^3<t ∧ w^2<h ∧ h<w ∧ 0<t ∧ 0<u ∧ w<1 := by decide +kernel
#print axioms bands
def g33 := 4*(t+t)+t*41
def g35 := 4*(t+w)+t*195
def g37 := 16*t+4*w+t*1600
def g44 := 8*h+h*78
def zero := (231/100:Rat)*(82/10^6+8*(27*u^6*t+81*u^8*h+324*u^10*w))
def a : Rat := 431/1000
def c : Rat := 29/100
def p : Rat := 45/100
def nohit := a+3*c^3*(1061/1000)
def hit := a+12*c^3
def short := 81*2*u^10*(19*nohit^2+4*hit^2+23*g37*p)+p*81*8*u^8*g35
theorem prices : zero<219/10^6 ∧ (1061/1000:Rat)^2>1125/1000 ∧
    27-4=23 ∧ 23-4=19 ∧ 2*4=8 ∧ short<312/10^6 ∧
    g33<12/10000 ∧ g35<121/1000 ∧ g44<121/1000 ∧
    b*4=34/10 ∧ 4*3=12 ∧ 2^4=16 := by decide +kernel
#print axioms prices
end R2456.Extensions
