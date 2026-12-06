import Ordinary

namespace WalkRepair2186.Pending
open Walk45
set_option maxHeartbeats 0
set_option maxRecDepth 100000

def bits := 48
def cells := 257
def width := bits*cells
def mask1 := mask bits
def shift (z : Nat) (j : Int) := rot z width (bits*imod j cells)
def ones := mask width / mask1
def maximum (u v : Nat) :=
  let guard := ones <<< (bits-1)
  let select := (((u+guard-v) &&& guard) >>> (bits-1))*mask1
  (u &&& select) ||| (v &&& (mask width ^^^ select))

def start := #[1] ++ Array.replicate 31 0
def first (f : Nat) := (List.range 32).toArray.map fun v =>
  (List.range 6).foldl (fun s a =>
    let e := board[a]!
    if a != f && e.rev/6 == v then s + shift 1 e.jump else s) 0

def step (n f : Nat) (old now : Array Nat) :=
  (List.range 32).toArray.map fun v =>
    let side := (List.range 6).foldl (fun s j =>
      let e := board[6*v+j]!
      s+shift now[e.rev/6]! (-e.jump)) 0
    side-(if n==1 && f==6 then 6 else 5)*old[v]!

def lengths := [4,6,8,10,12,14]
def score (h : Array (Array Nat)) (age v : Nat) :=
  lengths.foldl (fun s n =>
    if age < n then s+5^(13-(n-age))*h[n-age]![v]! else s) 0

def next (h : Array (Array Nat)) (rest : Array Nat) (age k : Nat) :=
  let e := board[k]!
  let v := e.rev/6
  let best := (List.range 6).foldl (fun s j =>
    let a := 6*v+j
    if a == e.rev then s else maximum s rest[a]!) 0
  shift (score h age v + best) (-e.jump)

-- Eliminate the first coordinate by taking its least absolute residue.
def faithful (a b c : Int) :=
  let r := imod (17*a+149*b+751*c) 2048
  a.natAbs+b.natAbs+c.natAbs+min r (2048-r) > 7 || (a==0 && b==0 && c==0)
theorem smallLift : (List.range 15).all (fun i => (List.range 15).all (fun j =>
    (List.range 15).all (fun k => faithful (Int.ofNat i-7) (Int.ofNat j-7) (Int.ofNat k-7)))) = true := by decide +kernel
#print axioms smallLift

theorem space : 13*6*5^13 < 2^(bits-1) ∧ 36*5^14 < 2^bits := by decide
#print axioms space

end WalkRepair2186.Pending
