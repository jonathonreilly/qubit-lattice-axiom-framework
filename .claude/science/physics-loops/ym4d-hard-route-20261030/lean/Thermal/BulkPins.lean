import Thermal.BulkRatio

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

def pinned (o : Fin (N 0)) (r d : ℕ) (E : Finset (Site N)) (e : Link N) :=
  r ≤ ribbonHeight o e.1 ∧ ribbonHeight o e.1 ≤ r+d ∧ ¬(e.2 = 1 ∧ e.1 ∈ E)

theorem bulk_z_pins {U V : Config N} (β : ℝ) (f : Config N → ℝ)
    (h : ∀ e, pinned o r d E e → U e = V e) :
    bulkZ β E o r d f U = bulkZ β E o r d f V := by
  have he (z : Config N × Config N) (Y : Config N) :
      refit E (bulkFill o r d U z) Y = refit E (bulkFill o r d V z) Y := by
    funext e
    simp only [refit,bulkFill]
    split
    · rfl
    · split
      · rfl
      · split
        · rfl
        · exact h _ ⟨by omega,by omega,‹_›⟩
  simp only [bulkZ,ribbonIntegral,he]

theorem bulk_pins {U V : Config N} (β : ℝ) (f : Config N → ℝ)
    (h : ∀ e, pinned o r d E e → U e = V e) :
    bulkMean β E o r d f U = bulkMean β E o r d f V := by
  rw [bulkMean,bulkMean,bulk_z_pins β f h,bulk_z_pins β 1 h]

theorem bulk_cont (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (cf : Continuous f) : Continuous (bulkMean β E o r d f) :=
  (bulk_z_cont β E o r d cf).div (bulk_z_cont β E o r d continuous_const)
    fun U => (bulk_pos β E o r d U).ne'

theorem bulk_extract (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (f g : Config N → ℝ) (U : Config N) :
    bulkZ β E o r d (bulkMean β E o r d f * g) U =
      bulkMean β E o r d f U * bulkZ β E o r d g U := by
  have he (z : Config N × Config N) (Y : Config N) :
      bulkMean β E o r d f (refit E (bulkFill o r d U z) Y) = bulkMean β E o r d f U := by
    refine bulk_pins β f ?_
    rintro e ⟨ha,hb,hc⟩
    simp only [refit,if_neg hc,bulkFill,if_neg (not_lt.mpr ha),if_neg (not_lt.mpr hb)]
  simp only [bulkZ,ribbonIntegral,Pi.mul_apply,he,mul_left_comm (density β _) (bulkMean β E o r d f U),
    integral_const_mul]

#print axioms bulk_z_pins
#print axioms bulk_pins
#print axioms bulk_cont
#print axioms bulk_extract
end
end GapChain.Thermal
