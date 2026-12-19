namespace R2456.PlanePriceB
set_option maxHeartbeats 0
set_option maxRecDepth 10000
def b : Rat := 17/20
def u : Rat := 2064/10000
def a : Rat := 20637/100000
def w : Rat := 2881/100000
def C : Rat := 140747/100000
def h : Rat := 109307/100000
def U : Rat := 382/1000
def W : Rat := 103/1000
def d (n : Nat) := u^n/(1-(b/6)^n)
def V (n : Nat) := 4*u^n/(1-(3/2)^2*(b/6)^n)
def T (n : Nat) := U^n/(1-(b/3)^n)
def J : Rat := (C+1)/(2*h^2)
def L : Rat := (C-1)/(C+1)
def M : Rat := C/(2*h^2)
def O : Rat := (C/(140746/100000-1))*W
theorem measures : (C/h^2)^9*(1+T 9)<45/10 ∧
    V 9<2/10^5 ∧ 1+V 9 <1001/1000 ∧
    (2*a-2*d 8)/(1+d 9)>4127/10000 ∧
    2*u+2*d 8<413/1000 ∧ (1+3*w)*(1+d 8)<1087/1000 ∧
    (2*u)^2+4*d 7<171/1000 ∧
    (1+V 6)*u^3 + 4*V 6 <101/10000 := by decide +kernel
#print axioms measures
theorem strips : b/3<1 ∧ L<1 ∧
    J^9*(L^2+L^7)*(1+O^9/(1-(b^2/20)^9))+2*M^9*T 9 < (18/100:Rat)^2 ∧
    J^9*(L+L^8)*(1+O^9/(1-(b^2/20)^9))+2*M^9*T 9 < (43/100:Rat)^2 ∧
    u+4*V 8<207/1000 ∧ u^2+4*V 7<44/1000 ∧
    u^4*(1+V 5)+4*V 5 <44/1000 := by decide +kernel
#print axioms strips
def p : Rat := 1001/1000
def q : Rat := 1087/1000
def j : Rat := 413/1000
def r : Rat := 171/1000
def s : Rat := 79/10000
def g : Rat := 109/10000
def h1 : Rat := 37/1000
def l : Rat := 43/10000
def four : Rat := 65/10000
def two : Rat := 153/10000
def five : Rat := 68/10000
def odd : Rat := 265/10000
def G : Rat := 19/1000
def H : Rat := 48/1000
theorem sectors : (45/10:Rat)*407/10^8<l^2 ∧
    u^8*(9*q^2+72*r^2)<four^2 ∧
    u^8*j^2*(9*q+72*r)<(s-l)^2 ∧ l<s ∧
    u^6*(3*p^2+6*(101/10000:Rat)^2)<two^2 ∧
    18*u^5*p<five ∧
    four^2+2*(two+five)^2<(h1-l)^2 ∧
    h1>l ∧ four+l≤g ∧ two+five+l≤odd := by decide +kernel
#print axioms sectors
theorem insert : 36*5=18*10 ∧ 9*4=18*2 ∧ 6*3=18 ∧
    (45/10:Rat)*(2/b)^2*3/10^6 < (87/10000:Rat)^2 ∧
    (2/b)*(2*u^4*q)+87/10000 <G ∧
    (2/b)*(u^3*p+2*u^4*q+10*u^5*p)+87/10000 <H := by decide +kernel
#print axioms insert
def tail := 3*g^2+h1^3
def A : Rat := 1043/1000
def X : Rat := 44/1000
def Y : Rat := 207/1000
def drift : Rat := 36/1000
theorem single : A^2>q ∧
    2*s*A+(2+j)*tail<176/10000 ∧
    4127/10000-(176/10000:Rat)>395/1000 ∧
    j+176/10000<431/1000 ∧
    4*s*A+(4+q)*tail<drift ∧
    q+drift<1125/1000 ∧ r+drift≤Y ∧
    p+2*s*p+4*tail<102/100 ∧
    1+V 9< p ∧ 2*(p:Rat)<2*A ∧ 4+j<4+q := by decide +kernel
#print axioms single
theorem double : j^2+g*(2*A*j+q)+4*tail<Y ∧
    2*u*(431/1000)+A*G+4*G*g+2*H*h1^2 <Y ∧
    odd*p+4*(3*h1^2+h1^3) <X ∧
    207/1000+drift≤243/1000 ∧ X+drift≤8/100 ∧
    43/100+drift≤47/100 ∧ 18/100+drift≤22/100 := by decide +kernel
#print axioms double
def floor := 81*a^4*(395/1000:Rat)^2
def price3 := 27*u^6*((102/100:Rat)^2+8*X^2)
def price4 := 81*u^8*((1125/1000:Rat)^2+80*Y^2)-floor^2
def mixed := 648*u^8*((243/1000:Rat)^2+2*(8/100:Rat)^2+6*X^2)
def price5 := 648*u^10*((102/100:Rat)^2+2*(47/100:Rat)^2+
      15*(22/100:Rat)^2+36*X^2)
theorem finish : 3*3*3=27 ∧ 3*3^3=81 ∧ 3*2*3*18=324 ∧
    27*4*3=324 ∧ 324*2=648 ∧ 18-1-2=15 ∧ 9-3=6 ∧
    price3 <2205/10^6 ∧ price4 <727/10^6 ∧ mixed <179/10^6 ∧
    price5 <208/10^6 ∧ floor>228/10000 ∧
    price3+price4+mixed+price5<3317/10^6 := by decide +kernel
#print axioms finish
end R2456.PlanePriceB
