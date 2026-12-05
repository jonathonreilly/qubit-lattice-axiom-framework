import Init

set_option autoImplicit false

namespace TypicalFace

-- A set bit denotes a minus sign. Corners and edges have the same cyclic order.
private def signBit (mask : Nat) (i : Nat) : Nat :=
  (mask / (2 ^ i)) % 2

private def edgeMask (corners : Nat) : Nat :=
  (List.range 4).foldl (fun (edges : Nat) (i : Nat) =>
    if signBit corners i == signBit corners ((i + 1) % 4) then
      edges
    else
      edges + 2 ^ i) 0

private def fibreSize (edgeSigns : Nat) : Nat :=
  ((List.range 16).filter (fun (corners : Nat) =>
    edgeMask corners == edgeSigns)).length

-- This checks the size of each fibre of the four-corner sign map.
-- A prescribed sign on every edge has at most two preimages out of sixteen.
theorem cornerSignFibres :
    (List.range 16).map fibreSize =
      [2, 0, 0, 2, 0, 2, 2, 0, 0, 2, 2, 0, 2, 0, 0, 2] := by
  decide

-- These are cleared integer identities and comparisons for the cubic
-- exponential partial sum, the geometric tail, and the final threshold.
-- Gauge invariance, ORD-S, concavity and the exponential series are hand steps.
theorem thresholdArithmetic :
    6 * 5^3 + 6 * 8 * 5^2 + 3 * 8^2 * 5 + 8^3 = 2 * 1711 ∧
    4 * 375 < 1711 ∧
    1275 * 8^4 * 25 = 512 * 24 * 5^4 * (25 - 8) ∧
    1711 * 17 + 512 * 5 = 3 * 10549 ∧
    10549 < 5 * 2125 ∧
    3 * 5 = 15 ∧
    (16 - 2) * 3 * 256 = 21 * 16 * 4 * 8 ∧
    15 * 21 = 315 ∧ 256 < 315 := by
  decide

#print axioms cornerSignFibres
#print axioms thresholdArithmetic

end TypicalFace
