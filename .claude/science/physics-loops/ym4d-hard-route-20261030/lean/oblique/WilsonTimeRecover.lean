import WilsonTimeGain

/-!
A finite recovery estimate. The term at the last index needs
no compensated decay in that index when the first one is fixed.
-/
noncomputable section
open YangMills.Wilson
namespace ObliqueWilson.Time.Regular
open Fold ObliqueWilson.Time.Dyadic

variable (c : Cutoff) {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
include ct s cy

theorem bounds {k : ℕ} (ok : room c (k+5)) :
    entry c G k k ≤ corrected c G k ∧ corrected c G k ≤ 8 * entry c G k k := by
  have h := sandwich _ _ (good c ct s cy ok) le_rfl (p:=7) (by omega) (by decide)
  norm_num only [Nat.cast_ofNat,Nat.cast_add,Nat.cast_one,show (7:ℝ)+1=8 by norm_num,
    at_shell] at h
  exact h

theorem change_bound {k : ℕ} (ok : room c (k+5)) :
    corrected c G k - corrected c G (k+1) ≤ 255 * cost c G k := by
  rw [corrected,corrected,double]
  have h := compare _ _ (good c ct s cy ok) le_rfl (p:=8) (by omega) (by decide)
  rw [show (2:ℝ)^8-1=255 by norm_num] at h
  exact h

theorem late {k j : ℕ} {B : ℝ} (bp : 0 ≤ B) (kj : k ≤ j)
    (ok : ∀ n, k ≤ n → n ≤ j → room c (n+5))
    (small : ∀ n, k ≤ n → n < j → 256^n * cost c G n ≤ B) :
    256^k * (corrected c G k - corrected c G j) ≤ 256 * B := by
  obtain ⟨m,rfl⟩ := Nat.exists_eq_add_of_le kj
  clear kj
  induction m generalizing k with
  | zero => simpa using (show 0 ≤ 256 * B by positivity)
  | succ m ih =>
    rw [show k+(m+1)=k+1+m by omega] at *
    have a := ih (k:=k+1) (fun n l => ok n (by omega)) (fun n l => small n (by omega))
    have b := mul_le_mul_of_nonneg_left (change_bound c ct s cy
      (ok k le_rfl (by omega))) (by positivity : (0:ℝ) ≤ 256^k)
    rw [pow_succ] at a
    linarith only [a,b,small k le_rfl (by omega)]

theorem recover {k j : ℕ} {B : ℝ} (bp : 0 ≤ B) (kj : k ≤ j)
    (ok : ∀ n, k ≤ n → n ≤ j → room c (n+5))
    (small : ∀ n, k ≤ n → n < j → 256^n * cost c G n ≤ B) :
    256^k * entry c G k k ≤ 256 * B + (8*256^k) * entry c G j j := by
  have a := (bounds c ct s cy (ok k le_rfl kj)).1
  have b := (bounds c ct s cy (ok j kj le_rfl)).2
  have h := mul_le_mul_of_nonneg_left (sub_le_sub a b)
    (by positivity : (0:ℝ) ≤ 256^k)
  linarith only [h,late c ct s cy bp kj ok small]

#print axioms bounds
#print axioms change_bound
#print axioms late
#print axioms recover
end ObliqueWilson.Time.Regular
