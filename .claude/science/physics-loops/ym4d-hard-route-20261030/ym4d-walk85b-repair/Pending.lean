import ShortMarks

namespace Repair2182.Pending
open Walk45 E85

set_option maxRecDepth 100000
set_option maxHeartbeats 0

-- Lane-wise unsigned maximum. Both arguments have 257 digits below 2^31.
def ones : Nat := mask (32*257) / mask 32
def maximum (u v : Nat) :=
  let guard := ones <<< 31
  let choose := (((u+guard-v) &&& guard) >>> 31) * mask 32
  (u &&& choose) ||| (v &&& (mask (32*257) ^^^ choose))

def score (h : Array (Array Nat)) (a v : Nat) :=
  ([4,6,8,10] : List Nat).foldl (fun total len =>
    if a < len then total + 5^(9-(len-a))*h[len-a]![v]! else total) 0

-- Arc k at cell c, followed backwards from the terminal state. The next
-- target is its head. All scores are in units 1/5^9.
def nextValue (scores rest : Array Nat) (k : Nat) :=
  let edge := board[k]!
  let v := edge.rev/6
  let best := (List.range 6).foldl (fun b j =>
    let j' := 6*v+j
    if j' == edge.rev then b else maximum b rest[j']!) 0
  shiftSmall (scores[v]!+best) (-edge.jump)

def sliceOK (here rest : Array Nat) (f a start count : Nat) :=
  let scores := (List.range 32).toArray.map (score (shortHist f) a)
  (List.range count).all fun j =>
    here[start+j]! == nextValue scores rest (start+j)

theorem scales :
    1000*1997205 ≤ 1023*5^9 ∧ 1682411 ≤ 1997205 ∧
    9*4*5^9 < 2^31 ∧ 6*5^9 < 2^32 := by decide
#print axioms scales

def upper4 : Rat := 4/5^4
def upper6 : Rat := upper4+154/5^6
def born (f : Nat) : Rat :=
  let h := shortHist f
  (returnUnits f 10 : Rat)/5^10 -
    ((ret h 4 : Rat)/5^4)*upper6 -
    ((ret h 6 : Rat)/5^6)*upper4

theorem birth :
    ret (shortHist 0) 4 = 3 ∧ ret (shortHist 4) 4 = 4 ∧
    ret (shortHist 0) 6 = 154 ∧ ret (shortHist 4) 6 = 152 ∧
    (22417/1000000 : Rat) < min (born 0) (born 4) := by decide +kernel
#print axioms birth

end Repair2182.Pending
