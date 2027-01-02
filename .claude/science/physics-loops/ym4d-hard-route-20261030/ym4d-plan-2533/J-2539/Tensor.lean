import Std
/- Two-loop numerators for twice the stress norm. Each momentum dot is doubled.
   D occurs as a formal variable. In the output polynomial only the E, AD and
   BC faces can contribute. No native reduction. -/
namespace Curl2539
set_option maxRecDepth 20000
set_option maxHeartbeats 0
inductive Pin where
  | i (n : Nat)
  | v (p k l : Int)
open Pin

def diff : Pin → Pin → Pin
  | v a b c, v x y z => v (a-x) (b-y) (c-z)
  | _, _ => i 100
def minus (p : Pin) := diff (v 0 0 0) p
def K := v 0 1 0
def L := v 0 0 1
def M := v 1 (-1) 0
def N := v 1 0 (-1)
def R := v 0 1 (-1)
abbrev Edge := Pin × Pin
abbrev Term := Int × List Edge
def quad (a b p q h j : Pin) : List Term :=
  [(1,[(a,b),(p,h),(q,j)]), (-1,[(a,q),(p,h),(b,j)]),
   (-1,[(p,b),(a,h),(q,j)]), (1,[(p,q),(a,h),(b,j)])]
def bulk (a b c p q r : Pin) : List Term :=
  [(1,[(a,b),(c,diff q p)]),(1,[(b,c),(a,diff r q)]),(1,[(c,a),(b,diff p r)])]
def tri (a b c p q r h j : Pin) : List Term :=
  quad a c p b h j ++ quad b a q c h j ++ quad c b r a h j
def pairS (d : Int) : List Term :=
  [(8,[(i 5,i 7),(i 6,i 8)]),(8,[(i 5,i 8),(i 6,i 7)]),(d-8,[(i 5,i 6),(i 7,i 8)])]

structure Gram where
  d : Int
  a : Int
  b : Int
  c : Int
  f : Int
  e : Int
def dot (g : Gram) (p k l x y z : Int) : Int :=
  2*(p*x+g.a*k*y+g.c*l*z) + (1+g.a-g.b)*(k*x+p*y) +
  (1+g.c-g.f)*(l*x+p*z) + (g.a+g.c-g.e)*(k*z+l*y)

def repl (n : Nat) (y : Pin) : Pin → Pin
 | i k => if k == n then y else i k
 | z => z
def subEdges (n : Nat) (y : Pin) (es : List Edge) : List Edge :=
  es.map fun (s,t) => (repl n y s, repl n y t)

def graph (g : Gram) : Nat → List Edge → Int
 | _, [] => 1
 | 0, _::_ => 0
 | fuel+1, (i a,i b)::es =>
    if a == b then g.d * graph g fuel es else graph g fuel (subEdges a (i b) es)
 | fuel+1, (i a,y)::es => graph g fuel (subEdges a y es)
 | fuel+1, (y,i a)::es => graph g fuel (subEdges a y es)
 | fuel+1, (v p k l,v x y z)::es => dot g p k l x y z * graph g fuel es

def network (g : Gram) (es : List Edge) : List (List Term) → Int
 | [] => graph g 12 es
 | vtx::rest => (vtx.map fun (c,f) => c * network g (f ++ es) rest).sum

def first := quad (i 0) (i 2) K M (i 5) (i 6)
def second := quad (i 1) (i 3) L N (i 7) (i 8)
def base (g : Gram) :=
  network g [] [first,quad (i 0) (i 2) K M (i 7) (i 8),pairS g.d]
def crossG (g : Gram) :=
  network g [] [first,second,bulk (i 0) (i 1) (i 4) (minus K) L R,
                bulk (i 2) (i 3) (i 4) M (minus N) R,pairS g.d]
def four (g : Gram) :=
  network g [] [first,second,
    [(2,[(i 0,i 2),(i 1,i 3)]),(-1,[(i 0,i 3),(i 1,i 2)]),(-1,[(i 0,i 1),(i 2,i 3)])],pairS g.d]
def tri1 := tri (i 0) (i 1) (i 2) L R M (i 5) (i 6)
def mixed (g : Gram) :=
  network g [] [tri1,bulk (i 0) (i 1) (i 3) L R (minus K),
                quad (i 2) (i 3) M (minus K) (i 7) (i 8),pairS g.d]
def sunset (g : Gram) :=
  network g [] [tri1,tri (i 0) (i 1) (i 2) L R M (i 7) (i 8),pairS g.d]

def B : Int := 2^64
def d := B^16
def AD : Gram := ⟨d,B,0,0,B^4,0⟩
def BC : Gram := ⟨d,0,B,B^4,0,0⟩
def E : Gram := ⟨d,0,0,0,0,B⟩
def c0 (x : Int) := 64-56*x+12*x^2
def xx (x a f : Int) :=
  c0 x*(-4+6*(a+f)-2*(a^2+f^2)) +
  (-1920+944*x-128*x^2)*a*f+(1344-472*x+40*x^2)*a*f*(a+f)

theorem treeD : base AD = c0 d * (1-B)^2 := by decide +kernel
#print axioms treeD
theorem crossedAD : crossG AD = xx d B (B^4) := by decide +kernel
#print axioms crossedAD


theorem crossedBC : crossG BC = xx d B (B^4) := by decide +kernel
#print axioms crossedBC

def central (x u : Int) :=
  -1536+1344*x-288*x^2 + (12864-6264*x+768*x^2-48*x^3)*u +
  (9600-3312*x)*u^2 + (-768+768*x-192*x^2)*u^3
theorem centralFace : 6*crossG E-6*B*four E = central d B := by decide +kernel
#print axioms centralFace

def rest (x a f : Int) :=
  -24*f*(192-168*x+36*x^2 + (-224+252*x-72*x^2)*a + (32-84*x+36*x^2)*a^2)
  + 8*a*f*(-64+104*x-40*x^2)

theorem lastFace : -24*AD.f*mixed AD+8*AD.a*AD.f*sunset AD = rest d B (B^4) := by decide +kernel
#print axioms lastFace

-- L1 bound after one common denominator and collecting both faces.
theorem coding :
   6*2*4*650*24*25*144^3 < (2^64 : Nat) ∧
   3*4 < (16 : Nat) ∧ 3 + 4*3 < (16 : Nat) ∧
   2*3+2*2+2 ≤ (12 : Nat) ∧ 2*3+2 ≤ (12 : Nat) := by decide +kernel
#print axioms coding
