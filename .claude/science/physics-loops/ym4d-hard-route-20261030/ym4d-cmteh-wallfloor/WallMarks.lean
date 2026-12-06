import Init

namespace WallMarks

abbrev Weight := Int × Int

def fundamental : List Int := [-1, 1]

def pairs (f : Int → Int → Weight) : List Weight :=
  fundamental.flatMap fun a => fundamental.map (f a)

def returning : List Weight := pairs fun a b => (a - b, 0)
def crossing : List Weight := pairs fun a b => (a, -b)

def moments (weights : List Weight) : Int × Int × Int :=
  let bottom := (weights.map fun p => p.1 * p.1).sum
  let top := (weights.map fun p => p.2 * p.2).sum
  let mixed := (weights.map fun p => p.1 * p.1 * (p.2 * p.2)).sum
  (bottom, top, mixed)

theorem fundamental_marks :
    moments returning = (8, 0, 0) ∧ moments crossing = (4, 4, 4) := by
  decide
#print axioms fundamental_marks

def independentReturns : List Weight :=
  returning.flatMap fun b => returning.map fun t => (b.1, t.1)

theorem disconnected_returns_cancel :
    (moments independentReturns).2.2 = (moments returning).1 * (moments returning).1 := by
  decide
#print axioms disconnected_returns_cancel

structure Vertex where
  t : Nat
  y : Nat
  z : Nat
deriving DecidableEq

-- The test graph has a 3 by 3 transverse torus and walls at 0 and 4.
def neighbors (v : Vertex) : List Vertex :=
  if v.t = 0 then [⟨1, v.y, v.z⟩]
  else if v.t = 4 then [⟨3, v.y, v.z⟩]
  else [⟨v.t - 1, v.y, v.z⟩, ⟨v.t + 1, v.y, v.z⟩,
        ⟨v.t, (v.y + 1) % 3, v.z⟩, ⟨v.t, (v.y + 2) % 3, v.z⟩,
        ⟨v.t, v.y, (v.z + 1) % 3⟩, ⟨v.t, v.y, (v.z + 2) % 3⟩]

-- Endpoints at exactly the requested length, with no repeated vertex or earlier wall hit.
def endpoints (v : Vertex) (visited : List Vertex) : Nat → List Vertex
  | 0 => [v]
  | k + 1 =>
    if v.t = 0 ∨ v.t = 4 then []
    else
      ((neighbors v).filter fun w => !(visited.contains w)).flatMap fun w =>
        endpoints w (w :: visited) k

def firstHits (extra height : Nat) : List Vertex :=
  let bottom : Vertex := ⟨0, 0, 0⟩
  let first : Vertex := ⟨1, 0, 0⟩
  (endpoints first [first, bottom] extra).filter fun w => w.t == height

theorem odd_torus_first_paths :
    (firstHits 1 0).isEmpty ∧ (firstHits 2 0).length = 4 ∧
    (firstHits 2 4).isEmpty ∧ firstHits 3 4 = [⟨4, 0, 0⟩] := by
  decide
#print axioms odd_torus_first_paths

theorem relative_error_step : 2 * (15 : Nat)^2 > 17^2 := by
  decide
#print axioms relative_error_step

inductive Axis where
  | t | y | z
deriving DecidableEq

structure Edge where
  start : Vertex
  dir : Axis
deriving DecidableEq

def step (side : Nat) (v : Vertex) : Axis → Vertex
  | .t => ⟨v.t + 1, v.y, v.z⟩
  | .y => ⟨v.t, (v.y + 1) % side, v.z⟩
  | .z => ⟨v.t, v.y, (v.z + 1) % side⟩

def square (side : Nat) (v : Vertex) (a b : Axis) : List Edge :=
  [⟨v, a⟩, ⟨step side v a, b⟩, ⟨step side v b, a⟩, ⟨v, b⟩]

def pathEdges : List Edge :=
  [⟨⟨0, 0, 0⟩, .t⟩, ⟨⟨1, 0, 0⟩, .y⟩, ⟨⟨0, 1, 0⟩, .t⟩]

def tips : List Vertex := [⟨1, 0, 0⟩, ⟨1, 1, 0⟩]

-- Count deleted longitudinal and within-section plaquettes per longitudinal step.
def tubeNeighbors (height side : Nat) : Nat × Nat :=
  let vertices := (List.range (height + 1)).flatMap fun t =>
    (List.range side).flatMap fun y => (List.range side).map fun z => Vertex.mk t y z
  let edges := vertices.flatMap fun v =>
    let dirs : List Axis := if v.t < height then [.t, .y, .z] else [.y, .z]
    dirs.map fun dir => Edge.mk v dir
  let adjacent := edges.filter fun e =>
    !(pathEdges.contains e) && (tips.contains e.start || tips.contains (step side e.start e.dir))
  let squares := vertices.flatMap fun v =>
    if v.t < height then
      [square side v .t .y, square side v .t .z, square side v .y .z]
    else [square side v .y .z]
  let touched := squares.filter fun s => s.any fun e => pathEdges.contains e
  (adjacent.length, touched.length)

set_option maxRecDepth 8192 in
theorem tube_neighbors_and_price :
    tubeNeighbors 2 3 = (8, 10) ∧ tubeNeighbors 4 4 = (8, 10) ∧
    (8 + 10) + (10 : Nat) = 28 := by
  decide
#print axioms tube_neighbors_and_price

end WallMarks
