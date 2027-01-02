import PlanarEdge
namespace PathFloor
open PlanarEdge
set_option Elab.async false
set_option maxHeartbeats 0
def x := q 2733 20000
def poly (v : List Nat) := v.reverse.foldl (fun (a : Q) n => a*x+q n 1) 0
def L0 := poly [0,1,4,12,36,98,254,582]
def extra := poly [0,0,0,0,6,54,30]
def L1 := L0+extra
def B1 := poly [0,0,0,2,12,42,128,322]
def K1 := poly [0,1,3,10,31,116,221,390]
def U1 := poly [0,1,3,9,24,62,116,76]
def million (n : Nat) := q n 1000000
def row (h b a c : Nat) : Bool :=
  let v := million h*(million h+4*million b)
  le (million a) (L1*(1+v)) && le (million c) (B1+2*x*sq x*v)
def counts : Bool :=
  lt (million 261357) L0 && lt (million 266217) L1 && lt (million 12408) B1 &&
  lt (million 236309) K1 && le extra (3*x*sq x) &&
  lt (poly [0,0,1,2,10,12,48,192]) x &&
  row 266217 12408 288602 12837 && row 288602 12837 292336 12909 &&
  row 292336 12909 292987 12921 && row 292987 12921 293101 12924
def failure : Bool :=
  let H := million 293101
  let B := million 12924
  let V := H*(H+4*B)
  let M := K1+7*B1/2+(L0-x+6*x*sq x)*V
  let u := q 22778 100000
  let m := q 29389 100000
  let z := q 26298 100000
  lt (q 10106 100000) V && lt m M && lt u U1 && lt (2*u*m) 1 &&
    lt (z*(1-2*u*m)) u && lt (q 10004 10000*(1-H)) (2*z*(1+H)+8*z*B)
theorem finiteCounts : counts = true := by decide +kernel
theorem reverseEndpoint : failure = true := by decide +kernel
#print axioms finiteCounts
#print axioms reverseEndpoint
end PathFloor
