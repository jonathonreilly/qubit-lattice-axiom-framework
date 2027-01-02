import Board

namespace E85
open Walk45
set_option maxRecDepth 100000
set_option maxHeartbeats 0

structure Cover where
  cells : Nat
  phases : Nat
  last : Nat
  labels : Array Nat

def radixBits := 160
def bias := 1 <<< 150
def maskN (n : Nat) := (1 <<< n) - 1
def span (p : Cover) := radixBits * (p.last+1)
def copies (p : Cover) := p.cells / p.phases
def totalBits (p : Cover) := span p * copies p
def ones (p : Cover) := maskN (totalBits p) / maskN radixBits
def cellOnes (p : Cover) := maskN (totalBits p) / maskN (span p)
def delay (p : Cover) (i h : Nat) :=
  (h &&& (cellOnes p * maskN (span p - i*radixBits))) <<< (i*radixBits)

def rotate (p : Cover) (shift : Int) (h : Nat) :=
  let d := span p * imod shift (copies p)
  ((h &&& maskN (totalBits p-d)) <<< d) + (h >>> (totalBits p-d))

def oddBits (x : Nat) : Bool :=
  (List.range x.log2.succ).foldl (fun b i => b != x.testBit i) false

-- Supercell types are (spatial residue mod phases, selected node type).
-- The board entry points OUT of the destination, towards the source.
-- Transport from that neighbour to the destination has the opposite shift.
def termAt (p : Cover) (chi v slot : Nat) (h : Array Nat) :=
  let j : Int := Int.ofNat (v/32)
  let a := board[6*(v%32)+slot]!
  let atLabel := fun (l : Nat) (s : Int) => p.labels[32*imod (j+s) p.phases+l]!
  let tag := atLabel a.l₁ a.s₁ ^^^ atLabel a.l₂ a.s₂
  let src := 32*imod (j+a.jump) p.phases+a.rev/6
  let shift := -((j+a.jump) / Int.ofNat p.phases)
  (oddBits (chi &&& tag), rotate p shift h[src]!)

def rowOK (p : Cover) (chi v : Nat) (h : Array Nat) : Bool :=
  let word := h[v]!
  let sums := (List.range 6).foldl (fun (t : Nat × Nat × Nat) k =>
    let (minus,w) := termAt p chi v k h
    if minus then (t.1+w,t.2.1,t.2.2+1) else (t.1,t.2.1+w,t.2.2)) (0,0,0)
  let neg := sums.2.2
  let c := bias*ones p
  let seed := if v==0 then 1 else 0
  let lhs := word + 5*delay p 2 word + delay p 1 sums.1
             + (seed <<< (2*radixBits)) + (6-neg)*delay p 1 c
  let rhs := seed + delay p 1 sums.2.1 + c + 5*delay p 2 c + neg*delay p 1 c
  word >>> totalBits p == 0 &&
    (word &&& (ones p * (31 <<< (radixBits-5)))) == 0 && lhs == rhs

-- Each snapshot has the same recurrence and advertised root polynomial.
def witnessOK (p : Cover) (chi root : Nat) (h : Array Nat) : Prop :=
  h.size = 32*p.phases ∧ (h[0]! &&& maskN (span p)) = root ∧
    (List.range h.size).all (fun v => rowOK p chi v h) = true

def rootCode (c : List Nat) : Nat :=
  c.foldr (fun v tail => bias+v+(tail <<< radixBits)) 0

end E85
