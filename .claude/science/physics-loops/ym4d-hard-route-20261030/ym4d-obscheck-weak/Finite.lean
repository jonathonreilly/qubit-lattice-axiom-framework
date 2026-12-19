import Init

/- Finite comparisons for row 2023. Each fraction below is cleared with a
   positive denominator. The analytic implications are in the research note. -/
namespace ObsCheckWeak

-- 16(74/375) - 4/239 > 157/50.
-- atan(1/239) > 1/239 - 1/(3 * 239^3) > 1/240.
-- 16(74/375 + 1/15625) - 4/240 < 22/7.
theorem machinBounds :
    50 * 16 * 74 * 239 > 157 * 375 * 239 + 50 * 4 * 375 ∧
    240 * (3 * 239^2 - 1) > 3 * 239^3 ∧
    7 * 240 * 16 * (74 * 15625 + 375) <
      (22 * 240 + 7 * 4) * 375 * 15625 := by decide

-- With u = 5/(2 pi^2) use l=245/968 < u < h=6250/24649.
-- l+l²/2+l³/3 > 29/100; h+h²/(2(1-h)) < 3/10.
theorem budgetBounds :
    55 * 8 * 12 * 8 = 5 * 768 * 11 ∧
    100 * (6 * 245 * 968^2 + 3 * 245^2 * 968 + 2 * 245^3) > 29 * 6 * 968^3 ∧
    10 * (2 * 6250 * 24649 - 6250^2) < 3 * 2 * 24649 * (24649 - 6250) ∧
    3 * 200 < 3 * 201 := by decide

-- G(4) = 1/4 + 6/36 + 5/100 = 7/15; the tree ratio is 1/(4 G(4)).
theorem straightTree :
    15 * (36 * 100 + 6 * 4 * 100 + 5 * 4 * 36) = 7 * 4 * 36 * 100 ∧
    4 * 7 = 28 ∧ 15 < 28 := by decide

-- These are the reduced rational quotients from the existing chart certificate.
theorem rescaledWitness :
    50552 < 50625 ∧
    44 * 468181241325 < 21784003087352 ∧
    44 * 18727249653 < 825764816900 := by decide

theorem linearPrice :
    675 * 43^2 = 1248075 ∧ 1248075 < 4 * 313600 ∧
    675 * 50176 = 4 * 313600 * 27 ∧
    675 * 44^2 = 4 * 326700 ∧ 313600 < 326700 ∧
    25 * 228^2 = 1299600 := by decide

-- Unreduced nonnegative fractions. The comparison checks both denominators.
private abbrev Frac := Nat × Nat
private def prodF (a b : Frac) : Frac := (a.1 * b.1, a.2 * b.2)
private def quotF (a b : Frac) : Frac := (a.1 * b.2, a.2 * b.1)
private def sumF (a b : Frac) : Frac := (a.1 * b.2 + b.1 * a.2, a.2 * b.2)
private def meanF (a b : Frac) : Frac := prodF (1, 2) (sumF a b)
private def response (v d : Frac) : Frac := quotF (prodF v v) d
private abbrev ltF (a b : Frac) : Prop :=
  0 < a.2 ∧ 0 < b.2 ∧ a.1 * b.2 < b.1 * a.2

-- The mixed trial exceeds both diagonal responses of the two-coordinate OU law.
theorem mixedMode :
    let v₁ : Frac := (1, 2)
    let v₂ : Frac := (1, 3)
    let d₁ : Frac := (1, 1)
    let d₂ : Frac := (1, 2)
    let mixed := prodF v₁ (quotF v₂ d₂)
    ltF (response v₁ d₁) mixed ∧ ltF (response v₂ d₂) mixed := by decide

-- Equal probabilities, known mean zero. The two plug-in means exceed the
-- corresponding ratios of population moments.
theorem ratioBias :
    let v₁ : Frac := (1, 4)
    let v₂ : Frac := (1, 2)
    let d₁ : Frac := (3, 4)
    let d₂ : Frac := (1, 2)
    let v := meanF v₁ v₂
    let d := meanF d₁ d₂
    ltF (quotF v d) (meanF (quotF v₁ d₁) (quotF v₂ d₂)) ∧
    ltF (response v d) (meanF (response v₁ d₁) (response v₂ d₂)) := by decide

-- One outer observation can exceed one with an outer mean below one.
theorem outerDraw :
    let high : Frac := (2, 1)
    let low : Frac := (1, 4)
    let average := sumF (prodF (1, 4) high) (prodF (3, 4) low)
    ltF average (1, 1) ∧ ltF (1, 1) high := by decide

#print axioms machinBounds
#print axioms budgetBounds
#print axioms straightTree
#print axioms rescaledWitness
#print axioms linearPrice
#print axioms mixedMode
#print axioms ratioBias
#print axioms outerDraw

end ObsCheckWeak
