import WilsonSlicePropagation

/-!
The projection of the final observable is already fixed on the slab
beginning at the last plane reached. Account against this larger slab.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Shift
open Fold Wave Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (w : Shift N) (β : ℝ) (j : ℕ → Sweep w)

def stopped (n : ℕ) : Shift N where
  a := w.a
  b := w.a + w.reached j n
  H := w.H
  per := w.per
  start := w.start
  le := Nat.le_add_right _ _
  room := by have := (w.bounds j n).2; have := w.room; omega

theorem localized (n : ℕ) : w.limited (w.reached j n) (w.descent β j n) := by
  induction n with
  | zero =>
    intro U V h
    apply predict_layer w.first.depth ct β (by decide)
    exact fun x hx => h x hx.le
  | succ n ih => exact (j n).propagate β (w.bounds j n).2 ih

theorem unchanged_on (n : ℕ) (L : Slab N) (left : w.a+w.reached j n ≤ L.a)
    (right : L.b ≤ w.H+w.a) (g : Obs G N) (hg : L.closed.reads g) :
    test (law G N β) g (w.descent β j n) = test (law G N β) g (src ct N) := by
  induction n with
  | zero =>
    apply pred_test ct β w.first
    exact L.closed.reads_mono _ (L.closed_sub ⟨left,right⟩) hg
  | succ n ih =>
    rw [descent,(j n).preserve β (w.bounds j n).2 (w.localized β j n) L left right g hg]
    apply ih
    exact (Nat.add_le_add_left ((j n).step _).1 _).trans left

theorem accounting (n : ℕ) :
    energyOf β (w.descent β j n - (w.stopped j n).common ct β) + w.saved β j n =
      (w.stopped j n).near ct β := by
  let v := w.stopped j n
  let u := v.common ct β
  have k (i) (hi : w.a+w.reached j i ≤ v.inner.a) :
      test (law G N β) u (w.descent β j i) = energyOf β u :=
    (w.unchanged_on β j i v.inner hi le_rfl u (predict_keep _ _ _)).trans
      (pred_test ct β v.inner u (predict_keep _ _ _)).symm
  change energyOf β (w.descent β j n - u) + w.saved β j n = energyOf β (w.before ct β - u)
  rw [split_norm β _ _ (k n le_rfl),split_norm β (w.before ct β) u (k 0 v.le)]
  linarith only [w.account β j n]

theorem by_plane (n : ℕ) :
    corr G N β (2*(w.a+w.reached j n)) + w.saved β j n ≤
      corr G N β (2*w.a) + (w.stopped j n).far ct β := by
  have a := (w.stopped j n).balance ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β
  rw [← w.accounting β j n] at a
  exact le_trans (add_le_add le_rfl (le_add_of_nonneg_left ((square (law G N β)).pos _))) a.le

#print axioms localized
#print axioms unchanged_on
#print axioms accounting
#print axioms by_plane
end ObliqueWilson.Time.Shift
