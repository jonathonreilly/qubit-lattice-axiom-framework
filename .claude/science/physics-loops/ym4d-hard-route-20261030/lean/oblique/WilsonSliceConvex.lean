import WilsonSliceInterval

/-!
Strong subadditivity for the Wilson law, then a bound on a
small entropy increment difference by a macroscopic one.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem Diagram.nonneg (m : Diagram N) : 0 ≤ m.info ct β := by
  let := probability (N := N) G ct β
  have a := m.loss_bound ct β 0 (fun _ _ => rfl) (M := 1) (fun _ => by simp)
  have h : 0 ≤ energyOf β (m.D.given ct β 0 - m.E.given ct β 0) := (square _).pos _
  linarith only [h,a]

theorem convex {l n s : ℕ} (le : l ≤ n) (fit : n+s < N) :
    J ct β N (l+s) - J ct β N l ≤ J ct β N (n+s) - J ct β N n := by
  let r := n-l
  have eq : r+l = n := by unfold r; omega
  let m : Diagram N :=
    { E := block N r l
      D := block N r (l+s)
      A := block N 0 n
      B := block N 0 (n+s)
      ed := by intro x h; rw [in_block] at h ⊢; omega
      ea := by intro x h; rw [in_block] at h ⊢; omega
      ab := by intro x h; rw [in_block] at h ⊢; omega
      db := by intro x h; rw [in_block] at h ⊢; omega
      meet := by intro x h k; rw [in_block] at h k ⊢; omega }
  have h := m.nonneg ct β
  rw [Diagram.info,linear ct β r l (by omega) (by omega) (fun x => in_block x r l),
    linear ct β r (l+s) (by omega) (by omega) (fun x => in_block x r (l+s))] at h
  change 0 ≤ (J ct β N (n+s) - J ct β N (l+s)) - (J ct β N n - J ct β N l) at h
  linarith only [h]

theorem amplify {l n s q : ℕ} (le : l ≤ n) (fit : n+q*s < N) :
    (q:ℝ) * (J ct β N (n+s) - J ct β N n - (J ct β N (l+q*s) - J ct β N (l+q*s-s))) ≤
      J ct β N (n+q*s) - J ct β N n - (J ct β N (l+q*s) - J ct β N l) := by
  let v := J ct β N
  have advance (k : ℕ) (hk : k ≤ q) :
      (k:ℝ) * (v (n+s)-v n) ≤ v (n+k*s)-v n ∧
      v (l+k*s)-v l ≤ (k:ℝ) * (v (l+q*s)-v (l+q*s-s)) := by
    induction k with
    | zero => simp
    | succ k ih =>
      have u := Nat.mul_le_mul_right s hk
      rw [Nat.succ_mul] at u ⊢
      have x := convex ct β (N := N) (Nat.le_add_right n (k*s)) (s := s) (by omega)
      have y := convex ct β (N := N) (l := l+k*s) (n := l+q*s-s) (s := s)
        (by omega) (by omega)
      rw [Nat.sub_add_cancel (by omega)] at y
      have a := ih (by omega)
      rw [Nat.cast_succ,← Nat.add_assoc,← Nat.add_assoc]
      unfold v at *
      constructor <;> linarith only [a.1,a.2,x,y]
  have a := advance q le_rfl
  unfold v at a
  linarith only [a.1,a.2]

#print axioms Diagram.nonneg
#print axioms convex
#print axioms amplify
end ObliqueWilson.Time.Information
