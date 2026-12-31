import WilsonPlaneSecants
import WilsonPlaneThreshold

/-! Two adjacent dyadic readings bound the one-plane shortfall,
apart from the measured loss on the upper side. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic
open StressCharge Wave.Band.Transverse

variable (c : Cutoff) {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
include ct s cy

theorem midpoint {m : ℕ} (h : room c (m+1))
    {i : ℕ} (p : 5 ≤ i) (q : i ≤ 2^m) : 0 ≤ diff (sample c G) i := by
  have e := detected c ct s cy h _ (walls c ct) i (mem_Ico.mpr ⟨p,by omega⟩)
  refine le_trans ?_ e
  unfold probeAt evidence
  exact div_nonneg (sq_nonneg _) (integral_nonneg fun _ => mul_self_nonneg _)

theorem shortfall_upper (w : ℝ) {m : ℕ} (hm : 2 ≤ m) (h : room c (m+1+1)) :
    w^2 * shortfall c ct (m+1) ≤
      2359296 * (256^m * scaledPair G c w m) + w^2 * missed c ct (m+1) := by
  have a : 4 ≤ 2^m := pow_le_pow_right₀ (by decide : (1:ℕ) ≤ 2) hm
  have b := falling c ct s cy h (n:=2^(m+1)+1) (by omega) le_rfl
  rw [pow_succ'] at b
  have v := earlier_pair (sample c G) a b (fun i p q =>
    midpoint c ct s cy h (by omega) (by rw [pow_succ']; exact q))
  rw [← pow_succ',match_entry,Dyadic.diagonal,Nat.cast_pow,Nat.cast_ofNat,← pow_mul,
    Nat.mul_comm m,pow_mul,show (2:ℝ)^8=256 by norm_num] at v
  rw [account c ct (by omega),mul_add]
  apply add_le_add_left
  unfold scaledPair
  linarith only [mul_le_mul_of_nonneg_left v (sq_nonneg w)]

#print axioms midpoint
#print axioms shortfall_upper
end ObliqueWilson.Time.Curvature
