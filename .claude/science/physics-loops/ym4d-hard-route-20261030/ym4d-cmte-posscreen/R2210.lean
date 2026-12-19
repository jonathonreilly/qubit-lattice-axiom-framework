/-
Row 2210: finite facts behind Lemma CF (centre frustration of the Z_2 fibre).
Core Lean only. Plain `decide`; no native_decide, no sorry.

Cube: vertices in {0,1}^3, encoded as Nat 0..7 with v = x + 2y + 4z.
An edge is a pair (a, b) with a < b differing in one bit (positively oriented).
A face is an oriented closed loop of four vertices.
-/

def edges : List (Nat × Nat) :=
  [(0,1),(2,3),(4,5),(6,7),   -- x-edges
   (0,2),(1,3),(4,6),(5,7),   -- y-edges
   (0,4),(1,5),(2,6),(3,7)]   -- z-edges

/-- The six faces of the cube as oriented vertex loops. -/
def faces : List (List Nat) :=
  [[0,1,3,2],   -- z = 0
   [4,5,7,6],   -- z = 1
   [0,1,5,4],   -- y = 0
   [2,3,7,6],   -- y = 1
   [0,2,6,4],   -- x = 0
   [1,3,7,5]]   -- x = 1

/-- Consecutive (cyclic) pairs of a loop. -/
def steps (l : List Nat) : List (Nat × Nat) :=
  match l with
  | [a,b,c,d] => [(a,b),(b,c),(c,d),(d,a)]
  | _ => []

/-- Does the loop use the unoriented edge e? -/
def usesEdge (f : List Nat) (e : Nat × Nat) : Bool :=
  (steps f).any (fun s => (s.1 == e.1 && s.2 == e.2) || (s.1 == e.2 && s.2 == e.1))

def faceCount (e : Nat × Nat) : Nat :=
  (faces.filter (fun f => usesEdge f e)).length

/-- Every step of every face is an edge of the cube. -/
theorem faces_are_edge_loops :
    faces.all (fun f => (steps f).all (fun s =>
      edges.any (fun e => (s.1 == e.1 && s.2 == e.2) || (s.1 == e.2 && s.2 == e.1)))) = true := by
  decide

/-- Each of the 12 edges lies in exactly two of the six faces. -/
theorem each_edge_in_two_faces : edges.all (fun e => faceCount e == 2) = true := by
  decide

theorem twelve_edges_six_faces : edges.length = 12 ∧ faces.length = 6 := by
  decide

/-- Integer quaternions (a + b i + c j + d k). -/
structure Q where
  a : Int
  b : Int
  c : Int
  d : Int
deriving DecidableEq

def Q.mul (p q : Q) : Q :=
  { a := p.a*q.a - p.b*q.b - p.c*q.c - p.d*q.d,
    b := p.a*q.b + p.b*q.a + p.c*q.d - p.d*q.c,
    c := p.a*q.c - p.b*q.d + p.c*q.a + p.d*q.b,
    d := p.a*q.d + p.b*q.c - p.c*q.b + p.d*q.a }

def Q.conj (p : Q) : Q := { a := p.a, b := -p.b, c := -p.c, d := -p.d }

def Q.norm2 (p : Q) : Int := p.a*p.a + p.b*p.b + p.c*p.c + p.d*p.d

/-- 5 times the unit quaternion (-3 + 4i)/5, and 5 times the identity. -/
def q5 : Q := { a := -3, b := 4, c := 0, d := 0 }
def one5 : Q := { a := 5, b := 0, c := 0, d := 0 }

theorem q5_norm : q5.norm2 = 25 ∧ one5.norm2 = 25 := by decide

/-- Link assignment (scaled by 5): q on edges (0,1) and (1,3), identity elsewhere.
    The two edges share vertex 1 and the face z = 0. -/
def link (e : Nat × Nat) : Q :=
  if (e.1 == 0 && e.2 == 1) || (e.1 == 1 && e.2 == 3) then q5 else one5

/-- Transport along a step: the link if the step is positively oriented, its
    conjugate (= 25 times the inverse, for a scaled unit quaternion) otherwise. -/
def stepQ (s : Nat × Nat) : Q :=
  if s.1 < s.2 then link (s.1, s.2) else (link (s.2, s.1)).conj

/-- Holonomy of a face, scaled by 5^4 (a positive factor). -/
def hol (f : List Nat) : Q :=
  (steps f).foldl (fun acc s => acc.mul (stepQ s)) { a := 1, b := 0, c := 0, d := 0 }

/-- Real parts (scaled by 5^4 = 625) of the six face holonomies. -/
def reals : List Int := faces.map (fun f => (hol f).a)

theorem witness_reals : reals = [-175, 625, -375, 625, 625, -375] := by decide

/-- Exactly three faces have negative trace, none has zero trace:
    the product of the six trace signs is -1 (the cube is frustrated). -/
theorem witness_frustrated :
    (reals.filter (fun r => decide (r < 0))).length = 3 ∧
    reals.all (fun r => r != 0) = true := by
  decide

#print axioms faces_are_edge_loops
#print axioms each_edge_in_two_faces
#print axioms twelve_edges_six_faces
#print axioms q5_norm
#print axioms witness_reals
#print axioms witness_frustrated
