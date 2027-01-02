import Init
namespace E85Corner
set_option maxRecDepth 20000
set_option maxHeartbeats 0

def rays := List.range 8
def edge (i j : Nat) := 8 * min i j + max i j
def adj (i j : Nat) := i/2 != j/2
def odds := [0,2,4,6]
def edges := rays.flatMap fun i => ((List.range i).filter (adj i)).map (edge i)

-- Weight of simple paths from v to 2, multiplied by 25^remaining.
def paths (b c v used : Nat) : Nat → Nat
  | 0 => if v == 2 then 1 else 0
  | k+1 =>
    if v == 2 then 25^(k+1)
    else 6 * (rays.foldl (fun s w =>
      if adj v w && !used.testBit w && edge v w != b && edge v w != c
      then s + paths b c w (used ||| (1 <<< w)) k else s) 0)

def twoOK (b : Nat) :=
  rays.all fun c => !(adj 0 b && adj 2 c) ||
    paths (edge 0 b) (edge 2 c) 0 1 7 ≤ 25^7

theorem twoOdd0 : twoOK 0 = true := by decide +kernel
#print axioms twoOdd0
theorem twoOdd1 : twoOK 1 = true := by decide +kernel
#print axioms twoOdd1
theorem twoOdd2 : twoOK 2 = true := by decide +kernel
#print axioms twoOdd2
theorem twoOdd3 : twoOK 3 = true := by decide +kernel
#print axioms twoOdd3
theorem twoOdd4 : twoOK 4 = true := by decide +kernel
#print axioms twoOdd4
theorem twoOdd5 : twoOK 5 = true := by decide +kernel
#print axioms twoOdd5
theorem twoOdd6 : twoOK 6 = true := by decide +kernel
#print axioms twoOdd6
theorem twoOdd7 : twoOK 7 = true := by decide +kernel
#print axioms twoOdd7

-- Coefficients through degree seven suffice for a forest on eight rays.
-- For (1+z)^(m-c)*(1-z)^c the logarithmic derivative gives the
-- three-term recurrence below. Horner scaling uses the common 25^7.
def trunc (m c : Nat) : Int :=
  let d := Int.ofNat m - 2*Int.ofNat c
  let v := (List.range 7).foldl (fun (s : Int × Int × Int) j =>
    let next := (d*s.2.1 - (Int.ofNat m-Int.ofNat j+1)*s.1)/(Int.ofNat j+1)
    (s.2.1, next, 25*s.2.2 + next*6^(j+1))) (0,1,1)
  v.2.2

-- Only one edge is forbidden in the two Fourier prices: odd--odd or
-- odd--even. The other known odd--even edges remove explicit witnesses.
def cutSize (s other : Nat) :=
  let m := (rays.filter s.testBit).length
  let opposite := ((List.range 4).filter fun i => s.testBit (2*i) != s.testBit (2*i+1)).length
  m*(8-m)-opposite-(if s.testBit 0 != s.testBit other then 1 else 0)

def priceSlice (other lo : Nat) : Int :=
  (List.range 16).foldl (fun total k =>
    let s := lo+k
    let term := trunc 23 (cutSize s other)
    total+(if (odds.filter s.testBit).length % 2 == 0 then term else -term)) 0

def removed (size : Nat) (other w : List Nat) :=
  let boundary := w.foldl (fun m e => m ^^^ (1 <<< (e/8)) ^^^ (1 <<< (e%8))) 0
  w.length == size && w.eraseDups.length == size && w.all edges.contains &&
  boundary == 85 && !w.contains (edge 0 3) && w.any other.contains

def deletionOK (k : Nat) (a b c : List Nat) : Bool :=
  let u := 1+2*(k/16)
  let v := 1+2*((k/4)%4)
  let t := 1+2*(k%4)
  let known := [edge 2 u,edge 4 v,edge 6 t]
  !(adj 2 u && adj 4 v && adj 6 t) ||
    (removed 3 known a && removed 3 known b && removed 4 known c &&
     a.any (fun e => !b.contains e))

end E85Corner
