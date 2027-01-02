/-! Row 2313: exact integer facts used in cmtel-october-anchor.md.
Plain `decide` only. -/

namespace R2313

/-- F2: a common factor per torus enters the defect with weight 16 - 1. -/
theorem perTorusWeight : (16 : Int) * 1 - 1 = 15 := by decide

/-- A common factor per site cancels: 16 * s^4 = (2s)^4 (checked for s < 32). -/
theorem perSiteCancels : ∀ s : Nat, s < 32 → 16 * s ^ 4 = (2 * s) ^ 4 := by decide

/-- Interpolation volume factors: 16 * 6 * D^4 = 96 * D^4 = 6 * (2D)^4 (D < 32). -/
theorem plaquetteCounts : ∀ D : Nat, D < 32 → 16 * (6 * D ^ 4) = 96 * D ^ 4 ∧ 6 * (2 * D) ^ 4 = 96 * D ^ 4 := by
  decide

/-- Levi-Civita symbol on indices 0,1,2. -/
def eps : Nat → Nat → Nat → Int
  | 0, 1, 2 => 1 | 1, 2, 0 => 1 | 2, 0, 1 => 1
  | 0, 2, 1 => -1 | 2, 1, 0 => -1 | 1, 0, 2 => -1
  | _, _, _ => 0

def sum3 (f : Nat → Int) : Int := f 0 + f 1 + f 2

/-- With X_a = i sigma_a (orthonormal for -(1/2) tr XY), ad(X_a) has entries
(ad X_a)_{cb} = -2 eps a b c. Minus the trace of ad(X_a)^2, summed over a. -/
def minusTraceAdSq : Int :=
  sum3 fun a => sum3 fun b => sum3 fun c => -((-2 * eps a b c) * (-2 * eps a c b))

theorem casimirNumerator : minusTraceAdSq = 24 := by decide

/-- casimir = 24 / 3 = 8, and 11 * casimir / 24 = 11 / 3 (cleared: 11*8*3 = 11*24). -/
theorem casimirSU2 : minusTraceAdSq = 8 * 3 := by decide
theorem slopesAgree : (11 : Int) * 8 * 3 = 11 * 24 := by decide

/-- Rounding: for odd L in {3,5,7}, 1 <= n0 < 8 and any integer q with n0 <= q < n0*L,
the rounded side n' = L * ceil(q/L) satisfies q <= n' and n' <= L*(n0+1).
Checked as a Boolean table over L < 8, n0 < 8, q < 60. -/
def roundOK (L n0 q : Nat) : Bool :=
  if L % 2 = 1 && 3 ≤ L && 1 ≤ n0 && n0 ≤ q && q < n0 * L then
    q ≤ L * ((q + L - 1) / L) && L * ((q + L - 1) / L) ≤ L * (n0 + 1)
  else true

def allRound : Bool :=
  (List.range 8).all fun L => (List.range 8).all fun n0 => (List.range 60).all fun q => roundOK L n0 q

theorem rounding : allRound = true := by decide

end R2313

#print axioms R2313.perTorusWeight
#print axioms R2313.perSiteCancels
#print axioms R2313.plaquetteCounts
#print axioms R2313.casimirNumerator
#print axioms R2313.casimirSU2
#print axioms R2313.slopesAgree
#print axioms R2313.rounding
