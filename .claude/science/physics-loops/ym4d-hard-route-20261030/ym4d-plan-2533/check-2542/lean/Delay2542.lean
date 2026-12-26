import Std
/-!
Check 2542, companion file (checker's own encoding). One algebraic step of the checker's note N7 and the
remaining dispatch logic of check.md §11. Generic over an ordered field in the sense of Lean core `grind`.
The kernel checks only these finite steps; the analytic inputs ((9) as an integral inequality, the
identity for the integral of U/b) and the decision inputs (judgments of check.md) are outside it.
-/
open Lean.Grind Std

namespace Delay2542

section Ordered
variable {R : Type} [Field R] [LE R] [LT R] [LawfulOrderLT R] [IsLinearOrder R] [OrderedRing R]

/-- N7, lower bound, algebraic step. With X = exp(−∫_v^w R dℓ), inequality (9) on [v,w] reads
hw ≥ hv·X − 4(1/v − 1/w). Since 1/w > 0 this gives hv·X ≤ hw + 4/v, i.e. X ≤ (hw + 4/v)/hv. -/
theorem delayCost (hv hw X iv iw : R) (hiw : 0 < iw)
    (h9 : hw ≥ hv * X - 4 * (iv - iw)) : hv * X ≤ hw + 4 * iv := by grind

/-- N7, upper bound, algebraic step. With Y = exp(−∫_v^w (U/b) dℓ) = hw/hv (the integrated form of (3))
and X ≥ Y (because R ≤ U/b), one gets hv·X ≥ hw. -/
theorem delayCostUpper (hv hw X Y : R) (hhv : 0 < hv) (hY : Y * hv = hw) (hXY : Y ≤ X) :
    hw ≤ hv * X := by
  have := OrderedRing.mul_le_mul_of_nonneg_right hXY (show (0:R) ≤ hv by grind)
  grind

end Ordered

/-! ### Dispatch logic (inputs are judgments recorded in check.md, not kernel facts) -/

/-- PLAN §3 rule 2 (P:255): W is strictly weaker than O when W is sufficient, O ⇒ W, and W ⇒ O fails. -/
structure Comparison where
  sufficient : Bool
  forward : Bool        -- O ⇒ W
  reverseHolds : Bool   -- W ⇒ O
deriving DecidableEq

def strictlyWeaker (c : Comparison) : Bool := c.sufficient && c.forward && !c.reverseHolds

/-- INPUT's three criteria as judged in check.md §9: P_B < ∞ for some B (In:157-162), an integrable
envelope of (W) on b ≥ B (In:305), summability with the retained numerator (In:278). Each is
sufficient for H, implied by H, and implies H. -/
def pBCriterion : Comparison := { sufficient := true, forward := true, reverseHolds := true }
def wEnvelope : Comparison := { sufficient := true, forward := true, reverseHolds := true }
def retainedSeries : Comparison := { sufficient := true, forward := true, reverseHolds := true }

theorem noStrictWeakening :
    strictlyWeaker pBCriterion = false ∧ strictlyWeaker wEnvelope = false ∧
    strictlyWeaker retainedSeries = false := by decide

/-- P:151 and P:219: M takes its finite (threshold) form only if a checked K from H is supplied. -/
inductive MBrief | finiteCrossing | unconditionalWindow
deriving DecidableEq

def mBrief (checkedK : Bool) : MBrief := if checkedK then .finiteCrossing else .unconditionalWindow

/-- This check supplies no K: (10) needs a number P ≥ P_B on the matched law, and none is known. -/
def checkedKFromThisCheck : Bool := false

theorem mGoesUnconditional : mBrief checkedKFromThisCheck = .unconditionalWindow := by decide

/-- PLAN §3 rule 6 (P:259): no extra job on an unchanged residual. INPUT's residual (an envelope of (W))
is H restated (check.md §9), so it is unchanged. -/
def extraJobAllowed (residualChanged : Bool) : Bool := residualChanged
def wResidualChanged : Bool := false

theorem noExtraHJob : extraJobAllowed wResidualChanged = false := by decide

/-- Same encoding of PLAN §3 rule 6 (P:259) as in Check2542.lean, repeated here so that this file stands alone. -/
inductive Kill | K1 | K2 | K3 | K4
  deriving DecidableEq

structure Outcome where
  kills : List Kill
  concreteChange : Bool
  survivingEstimate : Bool
  consumer : Bool
  hRoundsUsed : Nat

def pEligible (o : Outcome) : Bool :=
  (o.kills.any fun k => k == Kill.K2 || k == Kill.K3) && o.concreteChange && o.survivingEstimate && o.consumer

/-- Robustness of the repair decision: even if the failed sign inference (In:319-324) is read as a K3,
P is not eligible, because no concrete change has been specified. -/
theorem noRepairEvenIfK3 :
    pEligible { kills := [Kill.K3], concreteChange := false, survivingEstimate := true, consumer := true,
                hRoundsUsed := 1 } = false := by decide

/-- The same for every possible list of kill labels. -/
theorem noRepairWithoutChange (ks : List Kill) :
    pEligible { kills := ks, concreteChange := false, survivingEstimate := true, consumer := true,
                hRoundsUsed := 1 } = false := by
  simp [pEligible]

end Delay2542

-- axioms report
#print axioms Delay2542.delayCost
#print axioms Delay2542.delayCostUpper
#print axioms Delay2542.noStrictWeakening
#print axioms Delay2542.mGoesUnconditional
#print axioms Delay2542.noExtraHJob
#print axioms Delay2542.noRepairEvenIfK3
#print axioms Delay2542.noRepairWithoutChange
