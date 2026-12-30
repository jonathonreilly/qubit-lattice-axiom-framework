import WilsonSliceJump

/-!
A finite sum of local savings is a lower bound for the near loss,
even if successive sweeps use overlapping sets of sites.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Time.Shift
open Fold Wave Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (w : Shift N) (β : ℝ) (j : ℕ → Sweep w)

def descent : ℕ → Obs G N
  | 0 => w.before ct β
  | n+1 => (j n).update β (descent n)

def saved (n : ℕ) := ∑ k ∈ range n, (j k).saving β (w.descent β j k)

theorem account (n : ℕ) :
    energyOf β (w.descent β j n) + w.saved β j n = energyOf β (w.before ct β) := by
  induction n with
  | zero => simp [saved,descent]
  | succ n ih =>
    rw [descent,saved,sum_range_succ,← saved]
    linarith only [ih,(j n).decrease β (w.descent β j n)]

theorem kept (n : ℕ) (g : Obs G N) (hg : w.inner.closed.reads g) :
    test (law G N β) g (w.descent β j n) = test (law G N β) g (w.common ct β) := by
  induction n with
  | zero =>
    rw [descent,before,common,pred_test ct β w.inner g hg]
    exact pred_test ct β w.first g (w.inner.closed.reads_mono _ (w.inner.closed_sub w.left) hg)
  | succ n ih => rw [descent,(j n).keep β _ g hg,ih]

theorem remainder (n : ℕ) :
    energyOf β (w.descent β j n - w.common ct β) + w.saved β j n = w.near ct β := by
  have k (m) : test (law G N β) (w.common ct β) (w.descent β j m) =
      energyOf β (w.common ct β) := w.kept β j m _ (predict_keep _ _ _)
  rw [near,split_norm β _ _ (k n),split_norm β (w.before ct β) _ (k 0)]
  linarith only [w.account β j n]

theorem budget (n : ℕ) :
    corr G N β (2*w.b) + w.saved β j n ≤ corr G N β (2*w.a) + w.far ct β := by
  rw [← w.balance ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)),← w.remainder β j n]
  exact add_le_add le_rfl (le_add_of_nonneg_left ((square (law G N β)).pos _))

def effective := ∃ (j : ℕ → Sweep w) (n : ℕ),
  256 * corr G N β (2*w.a) ≤ 257 * w.saved β j n

theorem signal (h : w.effective β) :
    257 * (corr G N β (2*w.b) - w.far ct β) ≤ corr G N β (2*w.a) := by
  obtain ⟨j,n,a⟩ := h
  linarith only [w.budget β j n,a]

#print axioms account
#print axioms kept
#print axioms remainder
#print axioms budget
#print axioms signal
end ObliqueWilson.Time.Shift
