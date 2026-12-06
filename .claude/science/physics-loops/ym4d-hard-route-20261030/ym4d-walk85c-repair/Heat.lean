import Geometry

namespace WalkRepair2186.Heat
open Walk45

set_option maxRecDepth 100000
set_option maxHeartbeats 0

-- Cell coordinates in the two-site translation lattice, from the checked board.
def coordinate (a k : Nat) : Int :=
  let v := tailOf a
  let u := ((sidesOf a).find? (fun p => p != v && colour p < 2)).getD 0
  Int.ofNat (digit u k / 4) - 2

def jump (axisID a : Nat) : Int :=
  if axisID < 4 then coordinate a axisID else
    coordinate a 0 + 17*coordinate a 1 + 149*coordinate a 2 + 751*coordinate a 3

def cells (axisID : Nat) := if axisID < 4 then 127 else 2048
def bits := 288
def digitMask := (1 <<< bits)-1

def offsets (axisID : Nat) := (List.range 192).toArray.map fun a =>
  bits*imod (-jump axisID a) (cells axisID)

def advance (axisID time : Nat) (shift old now : Array Nat) :=
  let width := bits*cells axisID
  (List.range 32).toArray.map fun v =>
    let sum := (List.range 6).foldl (fun s j =>
      let a := 6*v+j
      s + rot now[board[a]!.rev/6]! width shift[a]!) 0
    sum-(if time==1 then 6 else 5)*old[v]!

def start := (Array.replicate 32 0, #[1] ++ Array.replicate 31 0)
def atCell (word : Nat) (j : Int) :=
  (word >>> (bits * imod j 127)) &&& digitMask

-- The final selected type equals the initial one on a physical return.
def winding (time word : Nat) :=
  if time < 26 then 0 else
    (List.range (time/2-12)).foldl (fun best k =>
      let p := 13+k
      let part := (List.range (time/(2*p))).foldl (fun s j =>
        let d : Int := Int.ofNat ((j+1)*p)
        s+atCell word d+atCell word (-d)) 0
      max best part) 0

def readRoot (axisID time word : Nat) :=
  if axisID == 4 then word &&& digitMask else winding time word

def checkBatch (axisID first count : Nat) (shift a b c d roots : Array Nat) :=
  let final := (List.range count).foldl (fun (state : Array Nat × Array Nat × Bool) j =>
    let time := first+j
    let old := state.1
    let now := state.2.1
    let ok := state.2.2 && (time%2==1 || readRoot axisID time now[0]! == roots[time/2]!)
    (now,advance axisID time shift old now,ok)) (a,b,true)
  final.2.2 && final.1 == c && final.2.1 == d

theorem packing : (36:Nat)*5^120 < 2^bits ∧ 2*60 < 127 := by decide
#print axioms packing

end WalkRepair2186.Heat
