import MarkData
import Transfer
namespace E85
open Walk45
set_option maxRecDepth 100000
set_option maxHeartbeats 0

def residueHash (n a code : Nat) :=
  ((List.range n).foldl (fun (s : Nat × Nat) k =>
    let r := board[s.1]!
    let next := 6*(r.rev/6)+(code/6^(n-1-k))%6
    (next,s.2 ^^^ (1 <<< r.l₁) ^^^ (1 <<< r.l₂))) (a,0)).2

theorem squaresModuloTwo : (List.range 8).all (fun i =>
    let (n,a,w) := shortWords[i]!
    residueHash n a w == 0) = true := by decide +kernel
#print axioms squaresModuloTwo

def lift10 (a b c d : Int) :=
  a.natAbs+b.natAbs+c.natAbs+d.natAbs > 5 ||
  imod (a+7*b+19*c+43*d) 257 != 0 || (a==0 && b==0 && c==0 && d==0)

theorem tenLift : (List.range 11).all (fun a => (List.range 11).all (fun b =>
    (List.range 11).all (fun c => (List.range 11).all (fun d =>
    lift10 (Int.ofNat a-5) (Int.ofNat b-5) (Int.ofNat c-5) (Int.ofNat d-5))))) = true := by
  decide +kernel
#print axioms tenLift

-- One 32-bit digit per spatial cell. A source-node walk has at most
-- 6 * 5^9 realisations through time ten.
def shiftSmall (w : Nat) (d : Int) := Walk45.rot w (32*257) (32*imod d 257)
def smallSeed := #[1] ++ Array.replicate 31 0
def smallFirst (forbid : Nat) :=
  (List.range 32).toArray.map fun v => (List.range 6).foldl (fun s a =>
    let e := board[a]!
    if e.rev/6 == v && a != forbid then s+shiftSmall 1 e.jump else s) 0
def advance (old now : Array Nat) (factor : Nat) :=
  (List.range 32).toArray.map fun v =>
    let tot := (List.range 6).foldl (fun s k =>
      let e := board[6*v+k]!
      s+shiftSmall now[e.rev/6]! (-e.jump)) 0
    tot-factor*old[v]!

def shortHist (forbid : Nat) :=
  (List.range 9).foldl (fun (p : Array (Array Nat)) t =>
    p.push (advance p[t]! p[t+1]! (if t==0 && forbid==6 then 6 else 5)))
    #[smallSeed,smallFirst forbid]

def ret (h : Array (Array Nat)) (n : Nat) := h[n]![0]! % (1 <<< 32)
def returnUnits (forbid n : Nat) :=
  let h := shortHist forbid
  (List.range n).foldl (fun z i => z + ret h (i+1)*5^(n-i-1)) 0

-- The bound on the sum of later return probabilities only needs six steps.
theorem birthProbability : 6*5^9 < 2^32 ∧
    1000 * min (returnUnits 0 10) (returnUnits 4 10) * 5^6 ≥
      21 * 5^10 * (5^6 + returnUnits 6 6) := by decide +kernel
#print axioms birthProbability

-- Per-target caps for 1,...,9 more moves, dropping the restriction on
-- the first arc. Compare every digit using one guard bit per cell.
def fits (word cap : Nat) :=
  let allCells := maskN (32*257) / maskN 32
  let guards := allCells <<< 31
  ((guards+cap*allCells-word) &&& guards) == guards

def pendingOK (caps : List Nat) :=
  let h := shortHist 6
  caps.length == 9 && (List.range 9).all (fun i =>
    caps[i]! < (1 <<< 30) && h[i+1]!.all (fun w => fits w caps[i]!)) &&
  100 * ((List.range 9).foldl (fun s i =>
    let starts := ([4,6,8,10].filter (fun len => i+1<len)).length
    s + starts*caps[i]!*5^(8-i)) 0) ≤ 137*5^9

theorem pendingBound : pendingOK [1,2,4,8,36,184,537,2180,8457] = true := by
  decide +kernel
#print axioms pendingBound

end E85
