import Init

set_option autoImplicit false
set_option maxRecDepth 10000
set_option maxHeartbeats 2000000

namespace PlaquetteBounds

-- On replay the Lean 4.36.0 kernel checks five closed arithmetic theorems
-- (three pairs of enclosure tests and two endpoint signs). The intervals use
-- eleven steps of GL4, down from order twelve. The real Bessel recurrence,
-- the sign restriction on the Wilson torus, and the endpoint uniqueness
-- proof are hand arguments in the note.

private structure Fraction where
  num : Nat
  den : Nat

private structure Interval where
  lo : Fraction
  hi : Fraction

-- For t = p/d, this is t divided by 2(j+1) + t r.
private def nextRatio (p d j : Nat) (r : Fraction) : Fraction :=
  ⟨p * r.den, 2 * (j + 1) * d * r.den + p * r.num⟩

private def ratioBounds (p d depth j : Nat) : Interval :=
  match depth with
  | 0 => ⟨⟨0, 1⟩, ⟨p, 2 * (j + 1) * d⟩⟩
  | k + 1 =>
    let inner := ratioBounds p d k (j + 1)
    ⟨nextRatio p d j inner.hi, nextRatio p d j inner.lo⟩

-- Moving every negative term to the right avoids subtraction on Nat.
-- Both sides are cleared by scale times the three positive denominators.
private def left (a b c : Fraction) (scale : Nat) : Nat :=
  scale * 115 * a.num * b.den * c.den

private def right (a b c : Fraction) (digits scale : Nat) : Nat :=
  32 * digits * a.den * b.den * c.den +
    scale * a.den * (4 * b.num * c.den + 9 * c.num * b.den)

private def compareBound (p d digits scale : Nat) (isLower : Bool) : Bool :=
  let a := ratioBounds (2 * p) d 11 1
  let b := ratioBounds (4 * p) d 11 1
  let c := ratioBounds (6 * p) d 11 1
  if isLower then
    decide (right a.lo b.hi c.hi digits scale < left a.lo b.hi c.hi scale)
  else
    decide (left a.hi b.lo c.lo scale < right a.hi b.lo c.lo digits scale)

private def enclosed (p d low high : Nat) : Bool :=
  compareBound p d low 1000000 true && compareBound p d high 1000000 false

theorem half : enclosed 1 2 649326 649327 = true := by decide +kernel

theorem fourFifths : enclosed 4 5 1032163 1032164 = true := by decide +kernel

theorem one : enclosed 1 1 1259779 1259780 = true := by decide +kernel

theorem belowEndpoint : compareBound 773430 1000000 1 1 false = true := by decide +kernel

theorem aboveEndpoint : compareBound 773431 1000000 1 1 true = true := by decide +kernel

#print axioms half
#print axioms fourFifths
#print axioms one
#print axioms belowEndpoint
#print axioms aboveEndpoint

end PlaquetteBounds
