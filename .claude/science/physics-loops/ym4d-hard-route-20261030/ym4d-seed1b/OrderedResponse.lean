import Init

set_option autoImplicit false
set_option maxRecDepth 10000
set_option maxHeartbeats 1000000

namespace OrderedResponse

-- On replay the Lean 4.36.0 kernel checks six finite arithmetic statements.
-- The first bounds sqrt(15) by integer squares. The next three enclose
-- the rational bounds for K at the requested couplings. The last two
-- compare those bounds with one on the two sides of the proposed crossing.
-- The real Bessel bounds, the Wilson derivative and uniqueness are proved
-- by hand in the note. No compiled evaluator is used for these theorems.

private structure Fraction where
  num : Nat
  den : Nat

private structure Interval where
  lo : Fraction
  hi : Fraction

private def less (a b : Fraction) : Bool :=
  decide (a.num * b.den < b.num * a.den)

-- GL4 continued fraction, as used in row 2108, with beta = p / q.
private def nextRatio (p q j : Nat) (x : Fraction) : Fraction :=
  ⟨p * x.den, 2 * (j + 1) * q * x.den + p * x.num⟩

private def ratioBounds (p q depth j : Nat) : Interval :=
  match depth with
  | 0 => ⟨⟨0, 1⟩, ⟨p, 2 * (j + 1) * q⟩⟩
  | k + 1 =>
    let inner := ratioBounds p q k (j + 1)
    ⟨nextRatio p q j inner.hi, nextRatio p q j inner.lo⟩

private def sqrtLo : Fraction := ⟨3872983346, 1000000000⟩
private def sqrtHi : Fraction := ⟨3872983347, 1000000000⟩

-- beta times [s times (1 - t^2) + 5r] divided by four.
-- Here t is at most one from GL4, so Nat subtraction is exact.
private def response (p q : Nat) (s t r : Fraction) : Fraction :=
  let d2 := t.den * t.den
  let n2 := t.num * t.num
  let terms := s.num * (d2 - n2) * r.den + 5 * r.num * s.den * d2
  ⟨p * terms, 4 * q * s.den * d2 * r.den⟩

private def responseBounds (p q : Nat) : Interval :=
  let r := ratioBounds p q 5 1
  ⟨response p q sqrtLo r.hi r.lo, response p q sqrtHi r.lo r.hi⟩

private def insideMillionths (p q low high : Nat) : Bool :=
  let k := responseBounds p q
  less ⟨low, 1000000⟩ k.lo && less k.hi ⟨high, 1000000⟩

theorem sqrtBracket :
    sqrtLo.num ^ 2 < 15 * sqrtLo.den ^ 2 ∧
      15 * sqrtHi.den ^ 2 < sqrtHi.num ^ 2 := by decide +kernel

theorem half : insideMillionths 1 2 554036 554037 = true := by decide +kernel

theorem fourFifths : insideMillionths 4 5 940052 940053 = true := by decide +kernel

theorem one : insideMillionths 1 1 1212626 1212627 = true := by decide +kernel

theorem belowCrossing :
    less (responseBounds 844641 1000000).hi ⟨1, 1⟩ = true := by decide +kernel

theorem aboveCrossing :
    less ⟨1, 1⟩ (responseBounds 844642 1000000).lo = true := by decide +kernel

#print axioms sqrtBracket
#print axioms half
#print axioms fourFifths
#print axioms one
#print axioms belowCrossing
#print axioms aboveCrossing

end OrderedResponse
