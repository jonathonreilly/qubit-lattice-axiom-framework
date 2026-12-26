/-
Check 2541, decision-bearing statements stated for the Lean 4.36.0 kernel.
Prelude only (no import).  No native_decide, no sorry, no axiom.

What this file states (and nothing more):

* `shift18`, `shift18_div`: the algebra of INPUT (18).  From
  F2 - V2 = s V0 and U2 = Ub + 2 s U0 the normalised combination
  U2/U0 + 2 (V2 - F2)/V0 equals Ub/U0 (first in cross-multiplied form in
  any commutative ring, then with divisions in any field).
* `ward`: INPUT section 6, first display.  From (16) for the flux list
  (one stress, two scalars) and for the scalar pair, and from (17) at
  orders zero and two, RF - RV = rS e B0V.
* `calibration`: (U, V, F) -> (z^2 U, w^2 V, z w^2 F) leaves U (V/F)^2
  unchanged (cross-multiplied).
* `rowShift`: shifts (2s, 2w, s + 2w) of the three normalised rows cancel
  in eta = u + 2 (v - f).
* `sufficient2538`: the algebra of the sufficient test of row 2538
  (opus56-exercise-2537-check-astra63.md:76-82).
* `Line`, `endsOrdinary`, `repairEligible`, `J`: rule 13(c) (FINISH.md:70)
  and PLAN rule 6 read literally, applied to line J after run 2539.
  The field values of `J` are inputs from the record, not kernel facts.
-/
namespace Logic2541

open Lean.Grind in
theorem shift18 {R : Type} [CommRing R] (U0 V0 Ub s U2 F2 V2 : R)
    (h1 : F2 - V2 = s * V0) (h2 : U2 = Ub + 2 * s * U0) :
    U2 * V0 + 2 * (V2 - F2) * U0 = Ub * V0 := by
  grind

open Lean.Grind in
theorem shift18_div {R : Type} [Field R] (U0 V0 Ub s U2 F2 V2 : R)
    (hU : U0 ≠ 0) (hV : V0 ≠ 0)
    (h1 : F2 - V2 = s * V0) (h2 : U2 = Ub + 2 * s * U0) :
    U2 / U0 + 2 * (V2 - F2) / V0 = Ub / U0 := by
  grind

open Lean.Grind in
theorem ward {R : Type} [CommRing R] (rho e rS rP BF BV B0F B0V RF RV : R)
    (h17two : BF = BV) (h17zero : B0F = B0V)
    (h16F : RF = rho * BF + (rS + 2 * rP) * e * B0F)
    (h16V : RV = rho * BV + 2 * rP * e * B0V) :
    RF - RV = rS * e * B0V := by
  grind

open Lean.Grind in
theorem calibration {R : Type} [CommRing R] (U V F z w : R) :
    (z ^ 2 * U) * (w ^ 2 * V) ^ 2 * F ^ 2 = U * V ^ 2 * (z * w ^ 2 * F) ^ 2 := by
  grind

open Lean.Grind in
theorem rowShift {R : Type} [CommRing R] (u v f s w : R) :
    (u + 2 * s) + 2 * ((v + 2 * w) - (f + (s + 2 * w))) = u + 2 * (v - f) := by
  grind

open Lean.Grind in
theorem sufficient2538 {R : Type} [CommRing R]
    (U0 V0 F0 Ud Vd Fd s w U2 V2 F2 : R)
    (hF0 : F0 = V0) (hWard : Fd = Vd)
    (hU : U2 = Ud + 2 * s * U0) (hV : V2 = Vd + 2 * w * V0)
    (hF : F2 = Fd + (s + 2 * w) * F0) :
    (U2 - Ud) * V0 = 2 * (F2 - V2) * U0 := by
  grind

/-- Kill kinds of rule 13(g) (FINISH.md:70) and PLAN rule 6. -/
inductive Kind where
  | K1 | K2 | K3 | K4
  deriving DecidableEq

structure Line where
  rounds : Nat
  inBandLemmaAtNamedCoupling : Bool
  lastFailure : Option Kind

/-- Rule 13(c), literal: two rounds without a proved lemma at a named coupling
in the band end the ordinary attempts of a line. -/
def endsOrdinary (l : Line) : Bool :=
  decide (2 ≤ l.rounds) && !l.inBandLemmaAtNamedCoupling

/-- PLAN rule 6: one P for a checked K2 or K3, also at K4 if the last failure
qualifies. -/
def repairEligible (label : Option Kind) (l : Line) : Bool :=
  match label with
  | some Kind.K2 => true
  | some Kind.K3 => true
  | some Kind.K4 => l.lastFailure == some Kind.K2 || l.lastFailure == some Kind.K3
  | _ => false

/-- Line J after run 2539 as this check found it: PLAN section 5 and the run
counted as rounds one and two; no lemma at a named coupling in the band; no
failed step (no K1, K2 or K3). -/
def J : Line := { rounds := 2, inBandLemmaAtNamedCoupling := false, lastFailure := none }

theorem jOrdinaryAttemptsEnd : endsOrdinary J = true := by decide

theorem jEarnsNoRepair :
    repairEligible none J = false ∧ repairEligible (some Kind.K4) J = false := by decide

/-- One round would not have ended the line; an in-band lemma would not either. -/
theorem ruleIsNotVacuous :
    endsOrdinary { J with rounds := 1 } = false ∧
    endsOrdinary { J with inBandLemmaAtNamedCoupling := true } = false := by decide

/-- A K4 end after a K2 failure would have been eligible: the rule can say yes. -/
theorem repairCanBeEarned :
    repairEligible (some Kind.K4) { J with lastFailure := some Kind.K2 } = true := by decide

end Logic2541

#print axioms Logic2541.shift18
#print axioms Logic2541.shift18_div
#print axioms Logic2541.ward
#print axioms Logic2541.calibration
#print axioms Logic2541.rowShift
#print axioms Logic2541.sufficient2538
#print axioms Logic2541.jOrdinaryAttemptsEnd
#print axioms Logic2541.jEarnsNoRepair
#print axioms Logic2541.ruleIsNotVacuous
#print axioms Logic2541.repairCanBeEarned
