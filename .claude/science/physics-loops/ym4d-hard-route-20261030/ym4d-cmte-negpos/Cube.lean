import Init

/-!
Optional orientation replay for FINISH row 2213.
Angles are integer multiples of π/4 in the diagonal circle of SU(2).
The two bits in an edge name are its transverse coordinates in increasing
axis order. A true flag traverses the stored edge forwards.
-/

namespace CmteNegPos

inductive Edge where
  | x00 | x10 | x01 | x11
  | y00 | y10 | y01 | y11
  | z00 | z10 | z01 | z11
  deriving DecidableEq, BEq

open Edge

def edges : List Edge :=
  [x00, x10, x01, x11, y00, y10, y01, y11, z00, z10, z01, z11]

abbrev Walk := List (Edge × Bool)

-- xy at z=1,0, xz at y=0,1, then yz at x=0,1.
def faces : List Walk :=
  [ [(x01, true), (y11, true), (x11, false), (y01, false)],
    [(x00, true), (y10, true), (x10, false), (y00, false)],
    [(x00, true), (z10, true), (x01, false), (z00, false)],
    [(x10, true), (z11, true), (x11, false), (z01, false)],
    [(y00, true), (z01, true), (y01, false), (z00, false)],
    [(y10, true), (z11, true), (y11, false), (z10, false)] ]

def linkAngle : Edge → Int
  | .x01 => 1
  | .y11 => 1
  | .x11 => -1
  | .y01 => -1
  | _ => 0

def walkAngle (face : Walk) : Int :=
  face.foldl (fun total step =>
    total + (if step.2 then linkAngle step.1 else -(linkAngle step.1))) 0

theorem orientedFaceAngles :
    faces.map walkAngle = [4, 0, -1, 1, 1, -1] := by decide
#print axioms orientedFaceAngles

def incidences (edge : Edge) : Nat :=
  (faces.flatMap (fun face => face.map Prod.fst)).count edge

theorem eachEdgeOccursTwice :
    edges.map incidences = List.replicate edges.length 2 := by decide
#print axioms eachEdgeOccursTwice

end CmteNegPos
