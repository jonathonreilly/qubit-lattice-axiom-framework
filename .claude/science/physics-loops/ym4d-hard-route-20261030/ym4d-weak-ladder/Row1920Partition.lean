import Init

/- Geometry and price labels for the axial contour partition.
   A leaf bound on its matrix inverse is a separate analytic obligation. -/
namespace Row1920Partition

abbrev Span := Nat × Nat
structure Box where
  a : Span
  b : Span
  c : Span
  d : Span
deriving DecidableEq, Repr

def ordered (x y : Span) : Span × Span :=
  if x.1 < y.1 ∨ (x.1 = y.1 ∧ x.2 ≤ y.2) then (x,y) else (y,x)

def canonical (q : Box) : Box :=
  let (x,y) := ordered q.b q.c
  let (z,w) := ordered y q.d
  let (u,v) := ordered x z
  ⟨q.a,u,v,w⟩

def spanAt (q : Box) : Nat → Span
  | 0 => q.a
  | 1 => q.b
  | 2 => q.c
  | _ => q.d

def replaceSpan (q : Box) (s : Span) : Nat → Box
  | 0 => {q with a := s}
  | 1 => {q with b := s}
  | 2 => {q with c := s}
  | _ => {q with d := s}

inductive Tree where
  | leaf (recorded : Box) (method vectorCeiling scalarCeiling : Nat)
  | split (axis : Nat) (left right : Tree)

def covers (vc gc : Nat) : Tree → Box → Bool
  | .leaf r m v g, q =>
    decide (r = q ∧ m < 3 ∧ 0 < v ∧ v ≤ vc ∧ 0 < g ∧ g ≤ gc)
  | .split j left right, q =>
    let (a,b) := spanAt q j
    let mid := (a+b)/2
    decide (j < 4 ∧ a < mid ∧ mid < b) &&
      covers vc gc left (canonical (replaceSpan q (a,mid) j)) &&
      covers vc gc right (canonical (replaceSpan q (mid,b) j))

def bin (i : Nat) : Span := (128*i,128*(i+1))

def starts : List Box :=
  (List.range 8).flatMap fun a =>
    (List.range 8).flatMap fun b =>
      (List.range 8).flatMap fun c =>
        (List.range 8).filterMap fun d =>
          if b ≤ c ∧ c ≤ d then some ⟨bin a,bin b,bin c,bin d⟩ else none

def multiplicity (q : Box) : Nat :=
  if q.b = q.d then 1 else if q.b = q.c ∨ q.c = q.d then 3 else 6

set_option maxRecDepth 20000
set_option maxHeartbeats 0
theorem baseCount : starts.length = 960 := by decide
theorem volume : starts.foldl (fun s q => s + multiplicity q * 128^4) 0 = 1024^4 := by decide
#print axioms baseCount
#print axioms volume

end Row1920Partition
