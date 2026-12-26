/-
  FINISH row 2256. Finite facts used in the note cmteh-windowtool-opus.md (Lean 4 core, no Mathlib).
  Points of Z^4 are Nat quadruples. Edge = (base, direction). Plaquette = (base, mu, nu), mu < nu.
  Rational comparisons are stated over Nat with denominators cleared.
-/
abbrev P4 := Nat × Nat × Nat × Nat

def shift (x : P4) : Nat → P4
  | 0 => (x.1 + 1, x.2.1, x.2.2.1, x.2.2.2)
  | 1 => (x.1, x.2.1 + 1, x.2.2.1, x.2.2.2)
  | 2 => (x.1, x.2.1, x.2.2.1 + 1, x.2.2.2)
  | _ => (x.1, x.2.1, x.2.2.1, x.2.2.2 + 1)

/-- the four boundary edges of the plaquette based at x in the (mu,nu) plane -/
def bdry (p : P4 × Nat × Nat) : List (P4 × Nat) :=
  [(p.1, p.2.1), (shift p.1 p.2.1, p.2.2), (shift p.1 p.2.2, p.2.1), (p.1, p.2.2)]

def rng (a n : Nat) : List Nat := (List.range n).map (· + a)

/-- base points of every plaquette that can contain an edge based at (5,5,1,5):
    each coordinate of the base is the edge's coordinate or one less. -/
def box : List P4 :=
  (rng 4 2).flatMap fun a => (rng 4 2).flatMap fun b =>
  (rng 0 2).flatMap fun c => (rng 4 2).map fun d => (a, b, c, d)

def dirPairs : List (Nat × Nat) := [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]

def plaqs : List (P4 × Nat × Nat) :=
  box.flatMap fun x => dirPairs.map fun q => (x, q.1, q.2)

/-- outer edge of the 2x2 square: from corner (5,5,1,5) in direction 0 (the note's (4,4,0,4)
    translated by (1,1,1,1); incidence is translation invariant) -/
def e0 : P4 × Nat := ((5,5,1,5), 0)

def containing : List (P4 × Nat × Nat) := plaqs.filter fun p => (bdry p).contains e0

/-- the four unit plaquettes of the 2x2 square in the (0,1) plane -/
def sq : List (P4 × Nat × Nat) :=
  [((5,5,1,5),0,1), ((6,5,1,5),0,1), ((5,6,1,5),0,1), ((6,6,1,5),0,1)]

/-- (N1) the outer edge lies in exactly 6 plaquettes of the candidate box -/
theorem edge_in_six : containing.length = 6 := by decide

/-- (N2) exactly one of them is a plaquette of the 2x2 square -/
theorem edge_in_one_of_square : (containing.filter fun p => sq.contains p).length = 1 := by decide

/-- anchor: round every coordinate down to an even number (row 2073, L106) -/
def anchor (x : P4) : P4 := (x.1 / 2 * 2, x.2.1 / 2 * 2, x.2.2.1 / 2 * 2, x.2.2.2 / 2 * 2)

/-- parent: step down in the smallest direction with an odd coordinate (row 2073, L106) -/
def parent (x : P4) : P4 :=
  if x.1 % 2 = 1 then (x.1 - 1, x.2.1, x.2.2.1, x.2.2.2)
  else if x.2.1 % 2 = 1 then (x.1, x.2.1 - 1, x.2.2.1, x.2.2.2)
  else if x.2.2.1 % 2 = 1 then (x.1, x.2.1, x.2.2.1 - 1, x.2.2.2)
  else if x.2.2.2 % 2 = 1 then (x.1, x.2.1, x.2.2.1, x.2.2.2 - 1)
  else x

/-- (N3) fine stage: the plaquette with corner (4,4,0,4) in the (1,2) plane has one anchor,
    its bottom, left and top edges are tree edges, so its right edge is the only chord. -/
theorem fine_chord :
    anchor (4,4,0,4) = (4,4,0,4) ∧ anchor (5,4,0,4) = (4,4,0,4) ∧
    anchor (4,5,0,4) = (4,4,0,4) ∧ anchor (5,5,0,4) = (4,4,0,4) ∧
    parent (5,4,0,4) = (4,4,0,4) ∧ parent (4,5,0,4) = (4,4,0,4) ∧
    parent (5,5,0,4) = (4,5,0,4) := by decide

/-- (N4) coarse stage (units of two fine spacings): the coarse square with corner (2,2,0,2),
    i.e. fine (4,4,0,4), has the same structure; its corner is its own anchor. -/
theorem coarse_chord :
    anchor (2,2,0,2) = (2,2,0,2) ∧ anchor (3,2,0,2) = (2,2,0,2) ∧
    anchor (2,3,0,2) = (2,2,0,2) ∧ anchor (3,3,0,2) = (2,2,0,2) ∧
    parent (3,2,0,2) = (2,2,0,2) ∧ parent (2,3,0,2) = (2,2,0,2) ∧
    parent (3,3,0,2) = (2,3,0,2) ∧ (2 * 2, 2 * 2, 2 * 0, 2 * 2) = ((4,4,0,4) : P4) := by decide

/-- (N5) the reflection z -> 9 - z of plaquette base coordinates (z1 -> 10 - z1 on sites)
    swaps the base coordinates 4 and 5 of the four sub-plaquettes. -/
theorem reflect_swaps : 9 - 4 = 5 ∧ 9 - 5 = 4 := by decide

/-- (N6) d = 4: (1/6) / (16 * (1/2)) = 2/(6*16) = 1/48, cleared: 6 * 16 = 2 * 48 -/
theorem kappa_sq_4d : 6 * 16 = 2 * 48 := by decide

/-- (N7) d = 5: (1/8) / (16 * (2/5)) = 5/(8*16*2) = 5/256, cleared: 8 * 16 * 2 = 256 -/
theorem kappa_sq_5d : 8 * 16 * 2 = 256 := by decide

/-- (N8) (3 kappa/32)^2 = 9 kappa^2/1024 >= 9/(1024*48) = 3/16384, cleared: 1024 * 48 = 3 * 16384 -/
theorem test_bound : 1024 * 48 = 3 * 16384 := by decide

#print axioms edge_in_six
#print axioms edge_in_one_of_square
#print axioms fine_chord
#print axioms coarse_chord
#print axioms reflect_swaps
#print axioms kappa_sq_4d
#print axioms kappa_sq_5d
#print axioms test_bound
