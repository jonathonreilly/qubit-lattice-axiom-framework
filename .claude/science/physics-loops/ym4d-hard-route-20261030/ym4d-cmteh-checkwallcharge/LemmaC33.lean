import Init

/- Row 2255. Lemma C at n = 3 and d = 3, with one bottom edge
   translated to y = (0,0). All vertex and edge labels are naturals.
   The other bottom edges remain available to the enumeration. -/
namespace WallCharge2255

-- Vertex 9*t + y is at height t with transverse coordinates (y/3,y%3).
-- Edges 0,...,26 go upwards. Edges 27,...,62 go in the two positive
-- periodic transverse directions on levels 1 and 2.
def endpoints (edge : Nat) : Nat × Nat :=
  if edge < 27 then (edge, edge + 9)
  else
    let slot := (edge - 27) / 2
    let base := 9 * (1 + slot / 9)
    let y := slot % 9
    let neighbour :=
      if (edge - 27) % 2 = 0 then 3 * (y / 3) + (y + 1) % 3
      else (y + 3) % 9
    (base + y, base + neighbour)

-- Untouched vertices have degree zero. Boundary vertices have no constraint.
def covered (edges : List Nat) : Bool :=
  let incident := edges.flatMap fun e =>
    let p := endpoints e
    [p.1, p.2]
  incident.all fun v =>
    if v < 9 ∨ 27 ≤ v then true else incident.count v != 1

def otherEdges : List Nat := (List.range 62).map Nat.succ

def acceptedSecond : List Nat :=
  otherEdges.filter fun i => covered [0, i]

def acceptedPairs : List (Nat × Nat) :=
  otherEdges.flatMap fun i =>
    otherEdges.filterMap fun j =>
      if decide (i < j) && covered [0, i, j] then some (i, j) else none

set_option maxRecDepth 32768 in
set_option maxHeartbeats 6000000 in
theorem minimal_sets_at_bottom_edge :
    (covered [0], acceptedSecond, acceptedPairs) =
      (false, [], [(1, 27), (2, 31), (3, 28), (6, 40), (9, 18)]) := by
  decide

#print axioms minimal_sets_at_bottom_edge

end WallCharge2255
