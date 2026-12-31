import WilsonPlaneEdgeBounds
import WilsonPlaneGrid

/-! Difference between the one-plane optimum and the upper
bound from polynomial summation by parts. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic
open StressCharge Wave.Band.Transverse

variable (c : Cutoff) {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)

def shortfall (m : ℕ) :=
  362880 * sample c G 4 + 72 * signal (sample c G) (2^m) -
    measured (probeAt c (trials c ct)) (2^m)

theorem account {m : ℕ} (hm : 3 ≤ m) :
    shortfall c ct m = edge (sample c G) (2^m) + missed c ct m := by
  have h : 8 ≤ 2^m := pow_le_pow_right₀ (by decide : (1:ℕ) ≤ 2) hm
  unfold shortfall missed
  linarith only [telescope (sample c G) (by omega : 4 ≤ 2^m)]

include s cy in
theorem two_sides {m : ℕ} (hm : 3 ≤ m) (fit : room c (m+1)) :
    256^m * pair G c.beta (location c m) ≤ 128 * shortfall c ct m ∧
    shortfall c ct m ≤ 512 * 512^m * pair G c.beta (location c m) + missed c ct m := by
  have h : 8 ≤ 2^m := pow_le_pow_right₀ (by decide : (1:ℕ) ≤ 2) hm
  have v := falling c ct s cy fit (n:=2^m+1) (by omega) le_rfl
  obtain ⟨lo,hi⟩ := edge_sides h _ v
  have z := missed_nn c ct s cy fit
  have x : ((2^m:ℕ):ℝ)^8 = 256^m := by
    rw [Nat.cast_pow,Nat.cast_ofNat,← pow_mul,Nat.mul_comm,pow_mul]
    norm_num
  have y : (2*((2^m:ℕ):ℝ))^9 = 512*512^m := by
    rw [mul_pow,Nat.cast_pow,Nat.cast_ofNat,← pow_mul 2 m 9,Nat.mul_comm m,pow_mul]
    norm_num
  rw [x,match_entry,Dyadic.diagonal] at lo
  rw [y,match_entry,Dyadic.diagonal] at hi
  rw [account c ct hm]
  exact ⟨by linarith only [lo,z],add_le_add_left hi _⟩

#print axioms account
#print axioms two_sides
end ObliqueWilson.Time.Curvature
