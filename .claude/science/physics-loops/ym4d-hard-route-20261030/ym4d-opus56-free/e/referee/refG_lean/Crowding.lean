namespace R2456.Crowding
set_option maxHeartbeats 0
set_option maxRecDepth 30000
def line : List Nat := [0,0,1,3]
def plane : List Nat := [0,0,1,3,4,6,9,11,14,18]
def box : List Nat := [0,0,1,3,4,6,9,11,14,18,19,21,24,26,
    29,33,36,40,45,47,50,54,57,61,66,70,75,81]
def valid (l b : List Nat) : Bool :=
   (List.range l.length).all (fun i =>
   (List.range (i+1)).all (fun j =>
   (List.range (j+1)).all (fun k => decide
      (i+j+k<b.length ∧ l[i]!+l[j]!+l[k]!+j+2*k≤b[i+j+k]!))))
theorem geometry : line.length=4 ∧ plane.length=10 ∧ box.length=28 ∧
     valid line plane=true ∧ valid plane box=true := by decide +kernel
#print axioms geometry
def cap (x : Rat) := 1+x+x^2/2+x^3/6+x^4/24+x^5/120+x^6/720+
    x^7/5040+x^8/40320+x^9/(362880*(1-x/10))
def q : Rat := 4261/100000
def C : Rat := 1307/1000
def y := C*q
def tau := (401/100:Rat)*(27*y^3+81*y^4+324*y^5+1148*y^6+5508*y^7+
                    26366*y^8+108405*y^9+81*5^8*y^10/(10*(1-5*y)))
def H := C*(y-2*y^2+5*y^2/(1-5*y))
def M : Rat := 93/1000
def f0 : Rat := 100011/100000
def f2 : Rat := 100171/100000
def e (k v : Nat) :=
    tau+C*((y-2*y^2)*(box[v]!-k:Nat) + 5*y^2/(2*(1-5*y))*(6*v-2*k:Nat))
def W (k v : Nat) :=
    (4/3:Rat)^(k-v)*(f0^(27-v)*f2^v*(1008/1000)^(k-v))^2 * cap (e k v/4)^8
def each (k : Nat) (b : Rat) : Bool :=
    (List.range (k+1)).all (fun v => if box[v]!<k then true else
       decide (k≤3*v ∧ 0≤e k v ∧ e k v<40 ∧ W k v<b))
theorem prices : each 12 21=true ∧ each 14 39=true ∧ each 16 92=true ∧
    each 18 285=true ∧ each 20 530=true := by decide +kernel
#print axioms prices
theorem long : 0<y ∧ 5*y<1 ∧ y-2*y^2>0 ∧ H<M ∧
    tau<23/1000 ∧ 6*M<10 ∧ (3/4:Rat)*(1+6*M)>1 ∧
    f0<f2 ∧ (1008/1000:Rat)>1 ∧
    f2^54*cap (46/1000)<116/100 ∧ cap (4*M)<146/100 := by decide +kernel
#print axioms long
def poly (a x : Rat) := 1-a*x+5*x^2
def zc (x : Rat) :=
   1/((1-x^2)^108*(poly 6 x)^2*(poly 3 x)^12*
        (poly 0 x)^24*(poly (-3) x)^16)
def x : Rat := 18/100
def tail := (116/100:Rat)*(146/100*q/x)^22*zc x
def short := 21*78234957*q^12+39*2037721860*q^14+92*52705291005*q^16+
     285*1395215107416*q^18+530*36979926365934*q^20
theorem finish : 146/100*q<x ∧ 5*x<1 ∧ tail<2/10^9 ∧
      short<65/10^9 ∧ short+tail<67/10^9 := by decide +kernel
#print axioms finish
end R2456.Crowding
