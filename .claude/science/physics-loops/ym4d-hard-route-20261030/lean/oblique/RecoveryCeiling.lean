import RecoveryReverse
import WilsonShearAligned

/-! Control the entire interior by the two readings at the ends.
For a probe symmetric in its time labels one reading suffices. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Recovery
open Fold Wave Response Columns Smear
attribute [local instance] Response.countable Response.prob

theorem ceiling (f : ℕ → ℝ) {a b : ℕ} {C : ℝ}
    (start : f a ≤ C) (last : f b ≤ C)
    (conv : ∀ i, a ≤ i → i+2 ≤ b → 2*f (i+1) ≤ f i + f (i+2))
    {n : ℕ} (an : a ≤ n) (nb : n ≤ b) : f n ≤ C := by
  induction n,an using Nat.le_induction with
  | base => exact start
  | succ n hn ih =>
    by_contra! high
    have grow (u : ℕ) (nu : n ≤ u) (ub : u+1 ≤ b) : C < f (u+1) ∧ f u < f (u+1) := by
      induction u,nu using Nat.le_induction with
      | base => exact ⟨high,(ih (by omega)).trans_lt high⟩
      | succ u h step =>
        obtain ⟨p,q⟩ := step (by omega)
        have z : f (u+1) < f (u+1+1) := by linarith only [conv u (by omega) ub,q]
        exact ⟨p.trans z,z⟩
    have z := (grow (b-1) (by omega) (by omega)).1
    rw [Nat.sub_add_cancel (by omega : 1 ≤ b)] at z
    exact z.not_ge last

variable {N B m : ℕ} [NeZero N] (β : ℝ) (F : Fin m → Obs G N)

theorem envelope (per : N = 2*B) (odd : ∀ i, F i ∈ oddSlab) {a n : ℕ}
    (ha : 5 ≤ a) (an : a ≤ n) (room : n+a+m ≤ B+1) :
    pair β F F (n+n) ≤ max (pair β F F (a+a))
      (pair β (F ∘ Fin.rev) (F ∘ Fin.rev) (a+a)) := by
  let b := B+1-(a+m)
  have e : b+a+m = B+1 := by unfold b; omega
  refine ceiling (fun i => pair β F F (i+i)) (le_max_left _ _)
    ((opposite_pair β F per e).le.trans (le_max_right _ _)) ?_ an (by unfold b; omega)
  exact fun i u v => convex_pairs β F per odd (by omega) (by omega)

variable (L : Mesh) (Y : Block L)

def Symmetric : Prop := ∀ᶠ n in atTop, Y.f n ∘ Fin.rev = Y.f n

theorem outer (sym : Symmetric L Y) (k : ℕ) :
    ∀ᶠ n in atTop, lag L Y n (k+1) ≤ lag L Y n 1 := by
  filter_upwards [sym,large_step L,fits_lag L Y (k+1)] with n s h u
  have r : (k+1)*step L n+step L n + Y.depth n ≤ L.B n+1+1 := by
    unfold Probe.room at u
    rw [Nat.succ_mul] at u
    omega
  have t := envelope (L.β n) (Y.f n) (B:=L.B n+1) rfl (Y.odd n) (a:=step L n)
    (by omega) (Nat.le_mul_of_pos_left _ (Nat.succ_pos k)) r
  simpa only [lag,s,max_self,one_mul] using t

#print axioms ceiling
#print axioms envelope
#print axioms outer
end ObliqueWilson.Time.Shear.Probe.LocalTime.Recovery
