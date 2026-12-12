import Std

set_option autoImplicit false
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000

namespace WParPaths

inductive Axis | x | y | z | t
  deriving DecidableEq

structure Site where
  x : Int
  y : Int
  z : Int
  t : Int
  deriving DecidableEq

abbrev Bond := Site × Axis
abbrev Chain := List (Bond × Int)
abbrev Move := Axis × Bool

def axes : List Axis := [.x, .y, .z, .t]
def zeroSite : Site := ⟨0, 0, 0, 0⟩

def shift (p : Site) (a : Axis) (n : Int) : Site :=
  match a with
  | .x => { p with x := p.x + n }
  | .y => { p with y := p.y + n }
  | .z => { p with z := p.z + n }
  | .t => { p with t := p.t + n }

-- Record each oriented displacement in the positive-bond convention.
def follow (weight : Int) (p : Site) : List Move → Chain
  | [] => []
  | (a, forward) :: rest =>
    let q := shift p a (if forward then 1 else -1)
    let start := if forward then p else q
    let coeff := if forward then weight else -weight
    ((start, a), coeff) :: follow weight q rest

def straightMoves (a : Axis) : List Move := List.replicate 3 (a, true)

def sevenPaths (start : Site) (direction : Axis) : Chain :=
  follow 13 start (straightMoves direction) ++
    (axes.filter fun a => a != direction).flatMap fun a =>
      [true, false].flatMap fun side =>
        follow 2 start ([(a, side)] ++ straightMoves direction ++ [(a, !side)])

-- 25 I - 2 Delta is 9 I plus twice each of the eight nearest translates.
def diffusedStraight : Chain :=
  (follow 1 zeroSite (straightMoves .x)).flatMap fun ((p, a), _) =>
    [((p, a), 9)] ++ axes.flatMap fun b =>
      [((shift p b 1, a), 2), ((shift p b (-1), a), 2)]

def endpointStar (p : Site) (charge : Int) : Chain :=
  axes.flatMap fun a => [((p, a), charge), ((shift p a (-1), a), -charge)]

def diffusionAndDivergence : Chain :=
  diffusedStraight ++ endpointStar zeroSite 2 ++ endpointStar (shift zeroSite .x 3) (-2)

def coefficient (c : Chain) (b : Bond) : Int :=
  c.foldl (fun acc term => if term.1 = b then acc + term.2 else acc) 0

-- Testing the union of supports checks equality as finitely supported chains.
def equalChains (lhs rhs : Chain) : Bool :=
  (lhs ++ rhs).all fun term => coefficient lhs term.1 == coefficient rhs term.1

theorem sevenPathsOnOneEdge :
    equalChains (sevenPaths zeroSite .x) diffusionAndDivergence = true := by
  decide +kernel
#print axioms sevenPathsOnOneEdge

-- Summing all coarse translates amounts to folding the weighted occurrences
-- from one emitting cell modulo three. Keep absolute values before folding.
def residue (p : Site) : Site := ⟨p.x % 3, p.y % 3, p.z % 3, p.t % 3⟩

def foldedIncidences : Chain :=
  (axes.flatMap (sevenPaths zeroSite)).map fun ((p, a), coeff) =>
    ((residue p, a), Int.ofNat coeff.natAbs)

theorem incidenceRowSum :
    foldedIncidences.all (fun term => decide (coefficient foldedIncidences term.1 ≤ 25)) =
      true := by
  decide +kernel
#print axioms incidenceRowSum

def squareEdges (a b : Axis) : List Bond :=
  [(zeroSite, a), (shift zeroSite a 3, b), (shift zeroSite b 3, a), (zeroSite, b)]

def pairedSquares : List Bond := squareEdges .x .y ++ squareEdges .z .t

def selectedOccurrences (edge : Bond) : List Int :=
  let middle : Bond := (shift edge.1 edge.2 1, edge.2)
  let patch := pairedSquares.flatMap fun (start, a) => sevenPaths start a
  (patch.filter fun term => term.1 == middle).map Prod.snd

-- For each of the eight private middle bonds the sole occurrence is on its
-- own positive straight segment. Reversing a coarse edge preserves support.
theorem pairedSquareMiddleBonds :
    pairedSquares.all (fun edge => selectedOccurrences edge == [13]) = true := by
  decide +kernel
#print axioms pairedSquareMiddleBonds

end WParPaths
