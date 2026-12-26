import Std
/- Reduction of the scalar coefficients. (u,v) is value and first derivative
   or, after extracting an eps^(-2), double and simple pole. -/
namespace Ward2539
set_option maxHeartbeats 0
set_option maxRecDepth 10000

theorem counting :
    (1:Rat)/2*2^2=2 ∧ (2:Rat)^2/2=2 ∧
    (1:Rat)/4*(-1)*2^2=(-1) ∧ 2/2*(2:Rat)*(-2)=-4 ∧ 2^2/(6:Rat)=2/3 ∧
    (1:Rat)*2^2=4 ∧ 2*192/(2^3*8:Rat)=6 ∧ -192/(2^2*8:Rat)=-6 ∧
    -4*192/(2^2*8:Rat)=-24 ∧ (2/3:Rat)*192/(2*8)=8 := by decide +kernel
#print axioms counting

theorem traces {R : Type} [Lean.Grind.CommRing R] (d k l q : R) :
    2*(16*q+(d-4-4)*k*l) = 32*q+2*(d-8)*k*l ∧
    d*((l-k)^2+(q-l)^2+(k-q)^2)+2*((l-k)*(q-l)+(q-l)*(k-q)+(k-q)*(l-k)) =
     (d-1)*((l-k)^2+(q-l)^2+(k-q)^2) ∧
    (-2*q^2)+2*(-q)*(-q) = 0 ∧
    3*(d-1)+1=3*d-2 ∧
    (2*k+2*l-q)+(2*l+2*q-k)+(2*q+2*k-l)=3*(k+l+q) := by grind
#print axioms traces

theorem longitudinal {R : Type} [Lean.Grind.CommRing R] (a b p q : R) :
    (-b-q)*(-a-p-p)+(-a-p)*(b-(-b-q)) =
    p*q-a*b := by grind
#print axioms longitudinal

theorem angle {R : Type} [Lean.Grind.CommRing R] (d r : R) :
    -4*r*(d-1)+d*(1+r)^2-4*r=d*(1-r)^2 ∧
    (d-1)+1=d ∧
    1-2*(1+r)+(1+r)^2=r^2 := by grind
#print axioms angle

theorem gamma {R : Type} [Lean.Grind.CommRing R] (e : R) :
    (1-2*e)= -(2*e-1) ∧
    (e-1)*(2-2*e)*3=(2*e-2)*(3-3*e) ∧
    -e+e+e-2*e= -e ∧ -2*e+e+2*e+e-3*e= -e := by grind
#print axioms gamma

theorem dimensions :
    3*4-2=10 ∧ (3:Nat)^2=9 ∧ (4:Int)+4-10 < 0 ∧
    (4:Int)-2*3 < 0 ∧ (4:Int)-2*4 < 0 ∧ 2*2< (5:Nat) ∧
    (0:Rat)<1/2 ∧ (4:Rat)-2*(1/2)=3 := by decide +kernel
#print axioms dimensions

-- Each polynomial is entered in increasing powers of the dimension.
abbrev J := Rat × Rat
def mult (x y : J) : J := (x.1*y.1, x.2*y.1+x.1*y.2)
def add (x y : J) : J := (x.1+y.1,x.2+y.2)
def sc (a : Rat) (x : J) : J := (a*x.1,a*x.2)
def divJ (x y : J) : J := (x.1/y.1,(x.2*y.1-x.1*y.2)/y.1^2)
infixl:64 " ⊞ " => add
infixl:70 " ⊡ " => mult
def D : J := (4,-2)
def jet (xs : List Rat) : J := xs.foldr (fun x acc => (x,0) ⊞ D ⊡ acc) (0,0)
def z := jet [64,-56,12]
def tr := sc (1/32) z
def piG := divJ (jet [-2,3]) (jet [-2,2])
def avg := divJ D (jet [-4,4])
def a := sc (1/192) (sc (4*6*6) z ⊞ sc (-24) (jet [192,-168,36]))
def aa := sc (1/192) (sc (4*6*(-2)) z)
def af := sc (1/192) (sc (2*6) (jet [-1920,944,-128]) ⊞ sc (-24) (jet [-224,252,-72])
                                    ⊞ sc 8 (jet [-64,104,-40]))
def aaf := sc (1/192) (sc (4*6) (jet [1344,-472,40]) ⊞ sc (-24) (jet [32,-84,36]))
def e := sc (1/192) (jet [12864,-6264,768,-48])
def ee := sc (1/192) (jet [9600,-3312])
def eee := sc (1/192) (jet [-768,768,-192])

theorem regroup :
  tr=(1,-5/2) ∧ piG=(5/3,1/9) ∧ avg=(1/3,1/18) ∧
  a=(12,-30) ∧ aa=(-8,20) ∧ af=(22,-53) ∧ aaf=(-22,89) ∧
  e=(-31/2,101/4) ∧ ee=(-19,69/2) ∧ eee=(-4,8) := by decide +kernel
#print axioms regroup

def g : J := (1,2)
def i0 := g ⊡ (1/2,3/2)
def i1 := i0 ⊡ divJ (0,-1) (2,-3)
def i2 := sc (1/3) i1
def Epart := g ⊡ g ⊡ (e ⊞ sc (-1/2) ee ⊞ avg ⊡ eee)
def Apart := a ⊡ i0 ⊞ sc (1/2) aa ⊡ (i0 ⊞ sc (-1) i1)
def sunset := af ⊡ i1 ⊞ aaf ⊡ i2
def selfE := sc 4 piG ⊡ tr ⊡ (i0 ⊞ sc (-2) i1 ⊞ i2)
def combined := Epart ⊞ Apart ⊞ sunset ⊞ selfE

theorem poles :
    i0=(1/2,5/2) ∧ i1=(0,-1/4) ∧ i2=(0,-1/12) ∧
    Epart=(-22/3,-170/9) ∧ Apart=(4,9) ∧ sunset=(0,-11/3) ∧ selfE=(10/3,34/3) ∧
    combined=(0,-20/9) := by decide +kernel
#print axioms poles

def ratio := 2*combined.2/(2*tr.1)
def eta := ratio/16
theorem conversion :
  ratio= -20/9 ∧ eta= -5/36 ∧ 144*eta= -20 ∧
  -eta/(2*(11/48))=10/33 ∧ (0:Rat)<10/33 ∧
  (2:Rat)*72=144 ∧ 3*96=2*(144:Rat) ∧ (10:Rat)*2/2=10 := by decide +kernel
#print axioms conversion

theorem units {R : Type} [Lean.Grind.CommRing R] (u v f s w : R) :
  u+2*s+2*(v+2*w-(f+s+2*w))=u+2*(v-f) := by grind
#print axioms units
end Ward2539

