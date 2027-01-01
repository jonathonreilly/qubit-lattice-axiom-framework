import StapleTriple

/-! Accumulate the return losses one plane at a time. Different
offsets may use different factors, even the trivial factor one. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
namespace Triple
open Strip
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

variable {B t s m : ℕ} {r : ℕ → ℝ} {q : ℝ}

def here (B t s i : ℕ) := B + t + i*s

def Along (N : ℕ) [NeZero N] (B s m : ℕ) (r : ℕ → ℝ) : Prop :=
  ∀ t, 4 ≤ t → 2*t+6 ≤ B → ∀ i < m,
    test (N:=N) β t (here B t s (i+1)) (here B t s i) {t} (r i)

def Across (N : ℕ) [NeZero N] (B s : ℕ) (q : ℝ) : Prop :=
  ∀ t, 4 ≤ t → 2*(t+s)+6 ≤ B → test (N:=N) β t (B+t) (t+s) ∅ q

variable (per : N = 2*B) (h : f ∈ oddSlab)
  (back : Along β N B s m r) (p : ∀ i, 0 ≤ r i) (room : 2*(m*s) ≤ B)
include per h back p room

theorem retreat (lo : 4 ≤ t) (hi : 2*t+6 ≤ B) :
    V β f (2*t) - seen β {t} f ≤ (∏ i ∈ range m, r i) * Q β f := by
  let v (i : ℕ) := seen β {t,here B t s i} f - seen β {t} f
  have a (i : ℕ) (l : i < m) : v i ≤ r i * v (i+1) := by
    have u := Nat.mul_le_mul_right s (show i+1 ≤ m by omega)
    have y : here B t s (i+1) = here B t s i+s := by
      unfold here
      simp only [Nat.succ_mul,add_assoc]
    have e : B+t ≤ here B t s i := Nat.le_add_right _ _
    have z : here B t s (i+1)+3 ≤ N := by unfold here; omega
    have b := transmit β (by omega) (by omega) z (by omega) (by omega)
      (by simp) h (back t lo hi i l)
    rw [show ({here B t s i,t} : Finset ℕ) = {t,here B t s i} by
      ext; simp [or_comm]] at b
    exact b
  have k (n : ℕ) (l : n ≤ m) : v 0 ≤ (∏ i ∈ range n, r i) * v n := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [prod_range_succ,mul_assoc]
      exact (ih (by omega)).trans (mul_le_mul_of_nonneg_left (a n l)
        (prod_nonneg fun i _ => p i))
  have z : v m ≤ Q β f := (sub_le_self _ (Columns.nonneg β _)).trans (Strip.ceiling β _ _)
  have b := (k m le_rfl).trans (mul_le_mul_of_nonneg_left z (prod_nonneg fun i _ => p i))
  rw [show v 0 = seen β {t,B+t} f - seen β {t} f by simp [v,here],
    opposite β per lo (by omega) h] at b
  exact b

theorem step_bound (front : Across β N B s q) (lo : 4 ≤ t) (hi : 2*(t+s)+6 ≤ B) :
    V β f (2*(t+s)) ≤ q * V β f (2*t) + (∏ i ∈ range m, r i) * Q β f := by
  linarith only [retreat β per h back p room (by omega) hi,
    forward β per lo (by omega) h (front t lo hi)]

#print axioms retreat
#print axioms step_bound

end Triple
end ObliqueWilson.Time.Staple
