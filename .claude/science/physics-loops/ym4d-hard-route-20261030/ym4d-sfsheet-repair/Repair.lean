import Init

set_option autoImplicit false
set_option maxRecDepth 20000
set_option maxHeartbeats 8000000

namespace SFSheetRepair

-- Replay with Lean 4.36.0. These theorems check only the stated finite
-- path counts for the six-period neighbour rule and the integer arithmetic.
-- The note proves the graph identification, uniform-period comparison,
-- Haar contraction and KP estimate on paper.

-- A site is encoded in base six. A positive link has code 4 * site + axis.
def step (site axis : Nat) (forward : Bool) : Nat :=
  let place : Nat := 6 ^ axis
  let digit : Nat := site / place % 6
  let delta : Nat := if forward then 1 else 5
  (site - place * digit) + place * ((digit + delta) % 6)

def link (site axis : Nat) : Nat := 4 * site + axis

def neighbours (node : Nat) : List Nat :=
  let site : Nat := node / 4
  let axis : Nat := node % 4
  let digitSum : Nat := site % 6 + site / 6 % 6 + site / 36 % 6 + site / 216
  let other : Nat := step site axis true
  let evenEnd : Nat := if digitSum % 2 = 0 then site else other
  let oddEnd : Nat := if digitSum % 2 = 0 then other else site
  let eAxis : Nat := axis ^^^ 1
  let oAxis : Nat := axis ^^^ 2
  let pAxis : Nat := axis ^^^ 3
  [link evenEnd eAxis, link (step evenEnd eAxis false) eAxis,
   link oddEnd oAxis, link (step oddEnd oAxis false) oAxis,
   link (step site pAxis true) axis, link (step site pAxis false) axis]

abbrev Arc := Nat × Nat

def extendArc (arc : Arc) : List Arc :=
  ((neighbours arc.2).filter (fun (node : Nat) => node != arc.1)).map
    (fun (node : Nat) => (arc.2, node))

def firstArcs : List Arc := (neighbours 0).map (fun (node : Nat) => (0, node))
def twoArcs : List Arc := firstArcs.flatMap extendArc
def threeArcs : List Arc := twoArcs.flatMap extendArc

abbrev Histogram := List (Nat × Nat)

def hit (node : Nat) (entries : Histogram) : Histogram :=
  match entries with
  | [] => [(node, 1)]
  | p :: rest =>
    if p.1 = node then (node, p.2 + 1) :: rest else p :: hit node rest

def histogram (arcs : List Arc) : Histogram :=
  arcs.foldl (fun (entries : Histogram) (arc : Arc) => hit arc.2 entries) []

def squareCount (entries : Histogram) (axis : Nat) : Nat :=
  entries.foldl (fun (n : Nat) (p : Nat × Nat) =>
    if p.1 % 4 = axis then n + p.2 * p.2 else n) 0

-- Two-step endpoints have precisely two double hits, the axis-zero
-- links one axial unit either side of the root. All other hits are single.
theorem twoStepCollisions :
    twoArcs.length = 30 ∧
    ((histogram twoArcs).filter (fun (p : Nat × Nat) => p.2 != 1)).length = 2 ∧
    (link (step 0 0 false) 0, 2) ∈ histogram twoArcs ∧
    (link (step 0 0 true) 0, 2) ∈ histogram twoArcs := by decide

-- Squared endpoint multiplicities on the six torus for all 150 paths.
theorem threeStepCollisions :
    threeArcs.length = 150 ∧
    (List.range 4).map (squareCount (histogram threeArcs)) = [92, 58, 58, 144] := by decide

-- Cleared comparisons for the two falsifiers, using r2 < 121/9600.
theorem doubledFalsifiers :
    (1 : Nat) + 3^2 + 2^2 + 1 = 15 ∧
    (6 : Nat)^4 = 1296 ∧ 4 * 1296 = 5184 ∧ 6 * 1296 = 7776 ∧
    (121 : Nat) * 75 < 9600 ∧ (30 : Nat) * 8000000 < 25^6 ∧
    (135 : Nat) * 1000000000 < 75^6 := by decide

-- Cyclic words and transition collisions from the paper's pair count.
theorem arcCounts :
    (92 : Nat) + 58 + 58 + 144 = 352 ∧
    (352 : Nat) - 150 - 16 - 16 = 170 ∧
    (150 : Nat) * 25 + 202 * 16 + (16 + 16) * 4 = 7110 := by decide

-- For x = 3/20 the walk series bound has denominator 7 * 20^8.
def walkNumerator : Nat :=
  2 * (4 * 3^4 * 7 * 20^4 + 170 * 3^6 * 7 * 20^2 + 7110 * 3^8 * 16)

def walkDenominator : Nat := 7 * 20^8

-- The walk sum is 4550823/280000000 < 1/60. The face-price comparison is
-- (3/20)(1 - 4/125 - 1/20) = 1377/10000 > 11/80. Removing the two flat
-- disks gives the upper bound 419/30000 < 3/200 for the marked root.
theorem physicalBudget :
    walkNumerator * 280000000 = 4550823 * walkDenominator ∧
    60 * walkNumerator < walkDenominator ∧
    (3 : Nat) * (500 - 16 - 25) = 1377 ∧ (11 : Nat) * 125 < 1377 ∧
    (30000 : Nat) * (20^4 - 60 * 8 * 3^4 * 2 / 3) = 419 * 60 * 20^4 ∧
    (419 : Nat) * 200 < 3 * 30000 := by decide

#print axioms twoStepCollisions
#print axioms threeStepCollisions
#print axioms doubledFalsifiers
#print axioms arcCounts
#print axioms physicalBudget

end SFSheetRepair
