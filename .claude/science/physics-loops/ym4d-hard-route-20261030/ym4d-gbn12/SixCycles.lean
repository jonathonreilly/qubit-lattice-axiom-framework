import Init

/- Optional kernel replay of the finite intersection counts in row 2014.
   Coordinates use strides 1, 8, 64. Two differences of coordinates in
   [-2, 2]^3 have the same code only if they are equal, by reducing modulo
   eight twice. Adding 192 makes every subtraction below nonnegative. -/
namespace GBN12

def rectangle (longStride shortStride : Nat) : List Nat :=
  [0, longStride, 2 * longStride, shortStride, longStride + shortStride, 2 * longStride + shortStride]

def cubeCorners : List Nat := [0, 1, 8, 9, 64, 65, 72, 73]
def evenCorners : List Nat := [0, 9, 65, 72]
def oddCorners : List Nat := [1, 8, 64, 73]

def cubeHexagon (evenCorner oddCorner : Nat) : List Nat :=
  cubeCorners.filter (fun n => n != evenCorner && n != oddCorner)

def shapes : List (List Nat) :=
  [rectangle 1 8, rectangle 8 1, rectangle 1 64, rectangle 64 1,
   rectangle 8 64, rectangle 64 8] ++
  evenCorners.flatMap (fun u => oddCorners.map (fun v => cubeHexagon u v))

def insertNew (seen : List Nat) (translation : Nat) : List Nat :=
  if seen.contains translation then seen else translation :: seen

def touchingTranslations (root shape : List Nat) : Nat :=
  let shifts := root.flatMap (fun u => shape.map (fun v => 192 + u - v))
  (shifts.foldl insertNew []).length

def degree (root : List Nat) : Nat :=
  shapes.foldl (fun total shape => total + touchingTranslations root shape) 0

set_option maxRecDepth 20000 in
set_option maxHeartbeats 4000000 in
theorem intersection_counts :
    degree (rectangle 1 8) = 466 ∧
    degree (cubeHexagon 0 1) = 461 ∧
    degree (cubeHexagon 0 73) = 478 := by decide

end GBN12
