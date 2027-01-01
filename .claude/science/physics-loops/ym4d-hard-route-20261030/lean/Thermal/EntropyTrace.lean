import Thermal.EntropySpectral

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
open Wilson.Assembly
variable {β ε : ℝ} {t : ℕ}

theorem cost_eq_Z (hb : 0 < β) (R : Box) (t : ℕ) :
    costMass (cylinder β R t) = Z β (2*(t+1)) R :=
  power_mass hb.le (Nat.succ_pos t) (cylinder_lp β R t) (cylinder_operator β R t)

theorem mass_thermal (hb : 0 < β) (hv : R.Valid) (hn : 3 ≤ 2*(t+1)) :
    costMass (cylinder β R t) = ‖transfer β R‖^(2*(t+1)) *
      (1 + ((torusData β hb).spectrum R).thermal (2*(t+1))) := by
  rw [cost_eq_Z hb,← torusData_weight β hb R hv hn,BoxSpectrum.weight,
    torusData_spectrum β hb R hv,(transfer_boxSpectrum β hb R hv).choose_spec.1]

theorem trace_scalar {x : ℝ} (he : 0 ≤ ε) (hu : ε ≤ 1/400)
    (hl : (1-ε)^2*(1+x) ≤ 1) : x ≤ 5/2*ε := by
  have hh : 1 ≤ (1-ε)^2*(1+5/2*ε) := by
    linarith only [he,pow_nonneg he 3,mul_le_mul_of_nonneg_left hu he]
  exact le_of_add_le_add_left (le_of_mul_le_mul_left (hl.trans hh)
    (sq_pos_of_pos (by linarith)))

theorem trace_chain (hb : 0 < β) (hv : R.Valid) (hn : 3 ≤ 2*(t+1))
    {s : List (Edge R)} (hs : ∀ e, e ∈ s) {q : C(Slice R, ℝ)} (hq : ∀ y, 0 < q y)
    (he : 0 ≤ ε) (hu : ε ≤ 1/400)
    (hc : chainCost s (cylinder β R t) (lastWeight q) ≤ ε * costMass (cylinder β R t)) :
    ((torusData β hb).spectrum R).thermal (2*(t+1)) ≤ 5/2*ε := by
  have hh := cost_spectral hs hq (by linarith) hc
  rw [mass_thermal hb hv hn] at hh
  apply trace_scalar he hu
  apply le_of_mul_le_mul_left _ (pow_pos (norm_pos_iff.mpr (transfer_ne_zero β R)) (2*(t+1)))
  linarith only [hh]

#print axioms cost_eq_Z
#print axioms mass_thermal
#print axioms trace_scalar
#print axioms trace_chain
end
end GapChain.Thermal
