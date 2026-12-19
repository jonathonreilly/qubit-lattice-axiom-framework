import Mathlib.Tactic

/-! Exact arithmetic for FINISH row 1951. The real implications take the
two analytic pressure bounds and mass preservation as premises. Haar
integration, reflection, character convergence, and the head projection
are hand proofs in the companion note. -/

namespace YM4D.CoreStep

theorem pressureConstants :
    (3 : ℚ) * (((11 / 25 : ℚ)^2 / 8) / (1 + (11 / 25 : ℚ)^2 / 8)) = 363 / 5121 ∧
    (17 / 240 : ℚ) < 363 / 5121 ∧
    (3 / 4 : ℚ) * (2 * (6 / 5 : ℚ)) = 9 / 5 ∧
    (9 / 5 : ℚ) * (11 / 25 : ℚ)^2 = 1089 / 3125 ∧
    (1089 / 3125 : ℚ) < 7 / 20 := by
  norm_num

theorem vacuumConventions :
    (9 / 5 : ℚ) * (1 / 2 : ℚ)^2 - 6 * (11 / 25) = -(219 / 100) ∧
    (16 : ℚ) * (219 / 100) / 2 = 438 / 25 ∧
    (47 / 60 : ℚ) - 1 / 32 = 361 / 480 := by
  norm_num

private theorem fineScale {D f r : ℝ} (hD : 16 ≤ D)
    (hf : 363 / 5121 ≤ f) (hr : r ≤ 1 / 64) :
    16 * (17 / 240 - 2 * r) < D * (f - 2 * r) := by
  have hstrict : (17 / 240 : ℝ) < f :=
    lt_of_lt_of_le (by norm_num : (17 / 240 : ℝ) < 363 / 5121) hf
  have hnonneg : 0 ≤ f - 2 * r := by linarith
  calc
    16 * (17 / 240 - 2 * r) < 16 * (f - 2 * r) := by linarith only [hstrict]
    _ ≤ D * (f - 2 * r) := mul_le_mul_of_nonneg_right hD hnonneg

private theorem headCost {b c : ℝ} (h : |b| ≤ c) :
    9 / 5 * b^2 ≤ 9 / 5 * c^2 := by
  obtain ⟨hl, hu⟩ := abs_le.mp h
  have hprod := mul_nonneg (sub_nonneg.mpr hu) (show 0 ≤ c + b by linarith)
  nlinarith only [hprod]

/-- (C) with any exit head, including a different allocation of the tail. -/
theorem exitRadius {D f b rIn rOut : ℝ}
    (hD : 16 ≤ D) (hf : 363 / 5121 ≤ f) (hr : rIn ≤ 1 / 64)
    (hb : |b| ≤ 11 / 25)
    (hmass : D * (f - 2 * rIn) ≤ 9 / 5 * b^2 + 2 * rOut) :
    47 / 120 - 16 * rIn < rOut := by
  have budget := lt_of_lt_of_le (fineScale hD hf hr) hmass
  have cap := headCost hb
  nlinarith only [budget, cap]

/-- (C) at the smaller head certified by the four-link series. -/
theorem projectedRadius {D f b rIn rOut : ℝ}
    (hD : 16 ≤ D) (hf : 363 / 5121 ≤ f) (hr : rIn ≤ 1 / 64)
    (hb : |b| ≤ 1 / 512)
    (hmass : D * (f - 2 * rIn) ≤ 9 / 5 * b^2 + 2 * rOut) :
    9 / 16 - 16 * rIn < rOut := by
  have budget := lt_of_lt_of_le (fineScale hD hf hr) hmass
  have cap := headCost hb
  nlinarith only [budget, cap]

theorem thresholdConstants :
    (47 / 120 : ℚ) - 16 / 64 = 17 / 120 ∧
    (1 / 64 : ℚ) < 17 / 120 ∧
    (9 / 16 : ℚ) - 16 / 64 = 5 / 16 ∧
    (2 / 64 : ℚ) + (9 / 5 : ℚ) * (3 / 4 : ℚ)^2 < 17 / 15 := by
  norm_num

theorem zeroStep :
    (6 * 2^4 * (1 + 4) : ℚ) = 480 ∧
    (480 : ℚ) * (1 / 30720) = 1 / 64 ∧
    (11 / 25 : ℚ) + 1 / 30720 < 13201 / 30000 ∧
    (11 / 25 : ℚ) + 1 / 30000 = 13201 / 30000 ∧
    (13201 / 30000 : ℚ) < 1 / 2 := by
  norm_num

def wilsonTail (m : ℕ) : ℚ :=
  ((1 / 2 : ℚ)^(m + 1) / ((m + 1).factorial : ℚ)) /
    (1 - 1 / (2 * ((m : ℚ) + 2)))

theorem tensorCharacterTail :
    wilsonTail 6 = 1 / 604800 ∧
    96 * (2 * wilsonTail 6) / (1 - 2 * wilsonTail 6) = 96 / 302399 ∧
    (96 / 302399 : ℚ) < 1 / 3000 ∧
    (17 / 240 : ℚ) < 363 / 5121 - 9 / 302399 := by
  norm_num [wilsonTail, Nat.factorial]

def fourLinkBracket : ℚ := (1 + 1 / 8 : ℚ)^4 - 1

theorem fourLinkTail :
    fourLinkBracket = 2465 / 4096 ∧ fourLinkBracket < 1 ∧
    fourLinkBracket / (1 - fourLinkBracket) = 2465 / 1631 ∧
    4 * ((1 / 64 : ℚ) / (1 / 8))^4 *
      (fourLinkBracket / (1 - fourLinkBracket)) < 1 / 512 ∧
    (9 / 5 : ℚ) * (1 / 512 : ℚ)^2 < 1 / 120 := by
  norm_num [fourLinkBracket]

theorem independentCut :
    ((16 * (1 - 2 / 20) * (17 / 240) - (6 * (11 / 25))^2 / 8) / 2 : ℚ)
      = 93 / 1250 ∧ (1 / 64 : ℚ) < 93 / 1250 ∧
    (1 - 2 / 20 : ℚ) * (17 / 240) = 51 / 800 ∧
    (2 / 64 : ℚ) < 51 / 800 ∧
    ((16 * (51 / 800) - 7 / 20) / 2 : ℚ) = 67 / 200 ∧
    (67 / 200 : ℚ) - 16 / 64 = 17 / 200 ∧ (1 / 64 : ℚ) < 17 / 200 := by
  norm_num

#print axioms pressureConstants
#print axioms exitRadius
#print axioms projectedRadius
#print axioms thresholdConstants
#print axioms zeroStep
#print axioms tensorCharacterTail
#print axioms fourLinkTail
#print axioms independentCut
#print axioms vacuumConventions

end YM4D.CoreStep
