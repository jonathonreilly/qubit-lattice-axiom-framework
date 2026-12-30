import WilsonTimeDifference

/-!
On the first half of the reflection interval all alternating
differences are nonnegative if their midpoint fits. For odd
orders use the next even order up to the reflected endpoint.
-/
noncomputable section
open YangMills.Wilson
namespace ObliqueWilson.Time.Regular
open Fold

variable {N H : ℕ} [NeZero N] (per : N = 2*H)
  {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  (s : SymmTrace G) (cy : Cyclic G)
include per ct s cy

theorem sign (p a : ℕ) (ha : 3 ≤ a) (fit : 2*a+p ≤ H) :
    0 ≤ diff (values G N β) p a := by
  obtain ⟨k,rfl|rfl⟩ : ∃ k, p=2*k ∨ p=2*k+1 := ⟨p/2,by omega⟩
  · exact even per ct β s cy k a ha (by omega)
  let b := H-a-(2*k+1)
  have e : a+b+(2*k+1) = H := by unfold b; omega
  have step : ∀ x, a ≤ x → x < b →
      diff (values G N β) (2*k+1) (x+1) ≤ diff (values G N β) (2*k+1) x := by
    intro x l h
    have h' := even per ct β s cy (k+1) x (by omega) (by omega)
    rw [show 2*(k+1)=2*k+1+1 by omega] at h'
    exact sub_nonneg.mp h'
  have fall : ∀ x, a ≤ x → x ≤ b →
      diff (values G N β) (2*k+1) x ≤ diff (values G N β) (2*k+1) a := by
    intro x low
    induction x,low using Nat.le_induction with
    | base => exact fun _ => le_rfl
    | succ x low ih =>
      intro high
      exact (step x low high).trans (ih (by omega))
  have r := reverse per ct β (2*k+1) a b e
  rw [pow_succ,pow_mul,neg_one_sq,one_pow,one_mul,neg_one_mul] at r
  linarith only [r,fall b (by omega) le_rfl]

#print axioms sign
end ObliqueWilson.Time.Regular
