import Thermal.EntropyTrace
import Thermal.DyadicRate

/-! A finite conditional entropy test. No eigenfunctions or
infinite limits appear in BoundaryTest. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
open Wilson.Assembly
variable {β r : ℝ}

def BoundaryEstimate (β r : ℝ) (R : Box) (t : ℕ) :=
  ∃ s : List (Edge R), (∀ e, e ∈ s) ∧ ∃ q : C(Slice R, ℝ), (∀ y, 0 < q y) ∧
    400 * chainCost s (cylinder β R t) (lastWeight q) ≤
      Real.exp (-r * (↑(2*(t+1) : ℕ) : ℝ)) * Z β (2*(t+1)) R

def BoundaryTest (β r : ℝ) :=
  ∃ t : ℕ, 3 ≤ 2*(t+1) ∧ BoundaryEstimate β r (cube (2*(2*(t+1)))) t

theorem boundary_seed (hb : 0 < β) (hr : 0 < r) {t : ℕ} (hn : 3 ≤ 2*(t+1))
    (h : BoundaryEstimate β r (cube (2*(2*(t+1)))) t) :
    (torusData β hb).seed (2*(t+1)) ≤ 1/150 ∧
      90*(torusData β hb).seed (2*(t+1)) ≤ Real.exp (-r)^(2*(t+1)) := by
  obtain ⟨s,hs,q,hq,hc⟩ := h
  let n := 2*(t+1)
  have hp : 3 ≤ 2*n := by unfold n; omega
  have hv : (cube (2*n)).Valid := ⟨hp,hp,hp⟩
  have hu : Real.exp (-r*n) ≤ 1 :=
    Real.exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg (by linarith) (Nat.cast_nonneg _))
  have ht : (torusData β hb).seed n ≤ 5/2 * (Real.exp (-r*n)/400) := by
    apply trace_chain hb hv hn hs hq (by positivity) (by linarith)
    rw [cost_eq_Z hb]
    unfold n
    linarith only [hc]
  rw [← Real.exp_nat_mul,mul_comm _ (-r)]
  change (torusData β hb).seed n ≤ _ ∧ 90*(torusData β hb).seed n ≤ Real.exp (-r*n)
  constructor <;> linarith only [ht,hu,Real.exp_pos (-r*n)]

theorem boundary_rate (hb : 0 < β) (hr : 0 < r) (h : BoundaryTest β r) :
    r ≤ best (torusData β hb) := by
  obtain ⟨t,hn,h⟩ := h
  obtain ⟨hs,ha⟩ := boundary_seed hb hr hn h
  simpa only [Real.log_exp,neg_neg] using
    dyadic_best (finite_rate hb).1 hn hs (Real.exp_pos _) ha

theorem boundary_box (hb : 0 < β) (hr : 0 < r) {t : ℕ} (hn : 3 ≤ 2*(t+1))
    (h : BoundaryEstimate β r (cube (2*(2*(t+1)))) t) {L : ℕ} (hl : 2*(2*(t+1)) ≤ L) :
    (r : EReal) ≤ ((torusData β hb).spectrum (cube L)).gap := by
  obtain ⟨hs,ha⟩ := boundary_seed hb hr hn h
  simpa only [Real.log_exp,neg_neg] using dyadic_gap hn hs (Real.exp_pos _) ha hl

#print axioms boundary_seed
#print axioms boundary_rate
#print axioms boundary_box
end
end GapChain.Thermal
