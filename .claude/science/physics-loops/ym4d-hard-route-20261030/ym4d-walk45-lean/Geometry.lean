import Basis
namespace Walk45

set_option maxRecDepth 32000
set_option maxHeartbeats 0

def axes := [0,1,2,3]
def digit (p i : Nat) := (p >>> (4*i)) % 16
def buildPoint (f : Nat → Nat) := axes.foldl (fun a i => a + (f i <<< (4*i))) 0
def basePoint (p : Nat) := buildPoint (fun i => 8 + digit p i % 4)
def weights : Array Int := #[1,7,19,43]
def location (p : Nat) : Int :=
  axes.foldl (fun a i => a + weights[i]! * (Int.ofNat (digit p i / 4) - 2)) 0
def axis (p : Nat) := (axes.find? (fun i => digit p i % 2 == 1)).getD 4
def colour (p : Nat) :=
  let i := axis p
  axes.foldl (fun a j => if (digit p j / 2) % 2 = 1 then
    a ^^^ (#[0,2,3,1] : Array Nat)[i ^^^ j]! else a) i
def link (j : Nat) := buildPoint (fun i =>
  8 + 2*(((j/4) >>> i)%2) + (if j%4 == i then 1 else 0))
def tailOf (a : Nat) := selected[a/6]!
def dimOf (a : Nat) :=
  let k := a%6/2
  if k < axis (tailOf a) then k else k+1
def faceOf (a : Nat) :=
  let v := tailOf a
  let delta := 1 <<< (4 * dimOf a)
  if a%2 = 0 then v+delta else v-delta
def sidesOf (a : Nat) :=
  let f := faceOf a
  [axis (tailOf a),dimOf a].flatMap (fun j => let t := 1 <<< (4*j); [f+t,f-t])

def validArc (a : Nat) : Bool :=
  let v := tailOf a
  let ss := sidesOf a
  let t := board[a]!
  let u := (ss.find? (fun b => b != v && colour b < 2)).getD 0
  let l₁ := (ss.find? (fun b => colour b == 2)).getD 0
  let l₂ := (ss.find? (fun b => colour b == 3)).getD 0
  ss.contains v && axes.all (fun k => (ss.map colour).contains k) && t.rev < 192 &&
    t.l₁ < 32 && t.l₂ < 32 && board[t.rev]!.rev == a &&
    basePoint u == tailOf t.rev && location u == t.jump &&
    Int.ofNat (faceOf a) - Int.ofNat u == Int.ofNat (faceOf t.rev) - Int.ofNat (tailOf t.rev) &&
    basePoint l₁ == otherLinks[t.l₁]! && location l₁ == t.s₁ &&
    basePoint l₂ == otherLinks[t.l₂]! && location l₂ == t.s₂

theorem colourBoard :
    selected == ((List.range 64).map link |>.filter (fun p => colour p < 2)).toArray ∧
    otherLinks == ((List.range 64).map link |>.filter (fun p => colour p ≥ 2)).toArray ∧
    board.size = 192 := by decide
#print axioms colourBoard

def imageOf (op : Array Nat) (p : Nat) :=
  buildPoint (fun j =>
    let x := digit p op[j]! % 4
    8 + ((if op[4]!.testBit j then 4-x else x) + (if op[5]!.testBit j then 2 else 0)) % 4)

def isometry (op : Array Nat) (c d : Nat) : Bool :=
  op.size == 6 && axes.all (fun k => axes.any (fun i => op[i]! == k)) &&
    (List.range 64).all (fun j =>
      let p := link j
      let b := colour (imageOf op p)
      (colour p < 2) == (b == c || b == d))

def arcEdge (a : Nat) : Bool :=
  let w := arcParents[a]!
  if a == 0 || a == 4 then w[3]! == a && w[2]! == 0
  else
    let b := w[0]!
    let op := generators[w[1]!]!
    b < 192 && w[1]! < generators.size && arcParents[b]![2]! < w[2]! &&
      arcParents[b]![3]! == w[3]! && imageOf op (tailOf b) == tailOf a &&
      imageOf op (faceOf b) == basePoint (faceOf a)

def linkEdge (l : Nat) : Bool :=
  let w := linkParents[l]!
  if l == 0 then w[2]! == 0 else
    w[0]! < 32 && w[1]! < generators.size && linkParents[w[0]!]![2]! < w[2]! &&
    imageOf generators[w[1]!]! otherLinks[w[0]!]! == otherLinks[l]!

def through (l a : Nat) := board[a]!.l₁ == l || board[a]!.l₂ == l

theorem incidence :
    (List.range 32).all (fun v =>
      let roots := (List.range 6).map (fun j => 6*v+j)
      let ts := (List.range 192).filter (through v)
      ([0,4].map (fun k => (roots.filter (fun a => arcParents[a]![3]! == k)).length)) == [4,2] &&
      ([0,4].map (fun k => (ts.filter (fun a => arcParents[a]![3]! == k)).length)) == [8,4]) := by decide
#print axioms incidence


theorem arcs0 : (List.range 16).all (fun j => validArc (0+j)) = true := by decide
#print axioms arcs0

theorem arcs1 : (List.range 16).all (fun j => validArc (16+j)) = true := by decide
#print axioms arcs1

theorem arcs2 : (List.range 16).all (fun j => validArc (32+j)) = true := by decide
#print axioms arcs2

theorem arcs3 : (List.range 16).all (fun j => validArc (48+j)) = true := by decide
#print axioms arcs3

theorem arcs4 : (List.range 16).all (fun j => validArc (64+j)) = true := by decide
#print axioms arcs4

theorem arcs5 : (List.range 16).all (fun j => validArc (80+j)) = true := by decide
#print axioms arcs5

theorem arcs6 : (List.range 16).all (fun j => validArc (96+j)) = true := by decide
#print axioms arcs6

theorem arcs7 : (List.range 16).all (fun j => validArc (112+j)) = true := by decide
#print axioms arcs7

theorem arcs8 : (List.range 16).all (fun j => validArc (128+j)) = true := by decide
#print axioms arcs8

theorem arcs9 : (List.range 16).all (fun j => validArc (144+j)) = true := by decide
#print axioms arcs9

theorem arcs10 : (List.range 16).all (fun j => validArc (160+j)) = true := by decide
#print axioms arcs10

theorem arcs11 : (List.range 16).all (fun j => validArc (176+j)) = true := by decide
#print axioms arcs11

theorem arcMaps0 : (List.range 32).all (fun j => arcEdge (0+j)) = true := by decide
#print axioms arcMaps0

theorem arcMaps1 : (List.range 32).all (fun j => arcEdge (32+j)) = true := by decide
#print axioms arcMaps1

theorem arcMaps2 : (List.range 32).all (fun j => arcEdge (64+j)) = true := by decide
#print axioms arcMaps2

theorem arcMaps3 : (List.range 32).all (fun j => arcEdge (96+j)) = true := by decide
#print axioms arcMaps3

theorem arcMaps4 : (List.range 32).all (fun j => arcEdge (128+j)) = true := by decide
#print axioms arcMaps4

theorem arcMaps5 : (List.range 32).all (fun j => arcEdge (160+j)) = true := by decide
#print axioms arcMaps5

theorem holeMaps : (List.range 32).all linkEdge = true := by decide
#print axioms holeMaps

theorem generatorsOK : (List.range generators.size).all (fun j => isometry generators[j]! 0 1) = true := by decide
#print axioms generatorsOK

def pairs : Array (Nat × Nat) := #[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]

theorem pair0 : isometry pairMaps[0]! pairs[0]!.1 pairs[0]!.2 = true := by decide
#print axioms pair0

theorem pair1 : isometry pairMaps[1]! pairs[1]!.1 pairs[1]!.2 = true := by decide
#print axioms pair1

theorem pair2 : isometry pairMaps[2]! pairs[2]!.1 pairs[2]!.2 = true := by decide
#print axioms pair2

theorem pair3 : isometry pairMaps[3]! pairs[3]!.1 pairs[3]!.2 = true := by decide
#print axioms pair3

theorem pair4 : isometry pairMaps[4]! pairs[4]!.1 pairs[4]!.2 = true := by decide
#print axioms pair4

theorem pair5 : isometry pairMaps[5]! pairs[5]!.1 pairs[5]!.2 = true := by decide
#print axioms pair5

theorem reverseTypes : (List.range 192).all (fun a =>
    arcParents[board[a]!.rev]![3]! == arcParents[a]![3]!) = true := by decide
#print axioms reverseTypes

end Walk45
