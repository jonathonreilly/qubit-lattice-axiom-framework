import WideReadouts
import MarkData

namespace WalkRepair2186.Pending
open E85
set_option maxHeartbeats 0
set_option maxRecDepth 100000

def upper (h : Array Nat) (n : Nat) : Rat := (h[n]! : Rat)/5^n
def lower (h : Array Nat) (n : Nat) : Rat :=
  ((Ordinary.folded (n/2) : Rat) - (hits6[n]! - h[n]! : Nat))/5^n
def later (h : Array Nat) (s : Nat) :=
  lengths.foldl (fun a n => a+if n ≤ s then upper h n else 0) 0
def born (h : Array Nat) (r : Nat) :=
  lengths.foldl (fun a n => a+if n ≤ r then lower h n -
    upper h n * max (later hits0 (r-n)) (later hits4 (r-n)) else 0) 0
def prob (i : Nat) : Rat := ((#[4800,14655,19225,22417,24653,26315][i]! : Nat) : Rat)/1000000

-- Each two-element hash class is one primitive root occurrence and its reverse.
def twoAt (i : Nat) :=
  let h := orderedSix[i]!.1
  h != 0 && orderedSix[i+1]!.1 == h &&
    (i==0 || orderedSix[i-1]!.1 != h) && (i+2 == 336 || orderedSix[i+2]!.1 != h)
theorem smallClasses : 40*6=20*12 ∧ 80*28=2240 := by decide
#print axioms smallClasses

end WalkRepair2186.Pending
