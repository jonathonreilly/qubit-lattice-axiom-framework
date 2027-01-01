import RadiusForward

/-! Disjoint intervals with arbitrary gaps. Use the larger of the
two constants in both directions so that a product can be reused. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

inductive Route (β : ℝ) (N : ℕ) [NeZero N] (B : ℕ) (δ : ℝ) : ℕ → ℕ → ℝ → Prop
  | skip (i j : ℕ) (le : i ≤ j) : Route β N B δ i j 1
  | edge {i w : ℕ} {k : ℝ} (p : 1 ≤ k) (test : Pin β N B i w k δ) :
      Route β N B δ i (i+w) (Binary.factor (k+1))
  | chain {i j l : ℕ} {p q : ℝ} (left : Route β N B δ i j p)
      (right : Route β N B δ j l q) : Route β N B δ i l (p*q)

variable {B i j a b : ℕ} {δ q : ℝ}

theorem limits (w : Route β N B δ i j q) : i ≤ j ∧ 0 < q ∧ q ≤ 1 := by
  induction w with
  | skip _ _ le => exact ⟨le,zero_lt_one,le_rfl⟩
  | @edge i w k p _ =>
    obtain ⟨l,r⟩ := range_factor (show 1 ≤ k+1 by linarith)
    exact ⟨Nat.le_add_right _ _,l,r.le⟩
  | chain _ _ l r =>
    exact ⟨l.1.trans r.1,mul_pos l.2.1 r.2.1,
      mul_le_one₀ l.2.2 r.2.1.le r.2.2⟩

theorem shrink (left : 3 ≤ a) (span : a+2 ≤ b) (right : b+3 ≤ N)
    (h : f ∈ oddSlab) (u : a ≤ i) (v : i ≤ b) (y : j=a ∨ j=b) :
    seen β {i,j} f ≤ seen β {a,b} f := by
  have r (k) (m : k ∈ ({i,j} : Finset ℕ)) : a ≤ k ∧ k ≤ b := by
    simp only [mem_insert,mem_singleton] at m
    omega
  rw [← Radius.inside β left span right h r]
  exact Strip.ceiling _ _ _

def leftExcess (t : ℕ) (f : Obs G N) (δ : ℝ) (u : ℕ) :=
  seen β {t,u} f - seen β {t} f - 128*δ

theorem pull (per : N = 2*B) (h : f ∈ oddSlab) (bd : ∀ U, |f U| ≤ 2)
    {t : ℕ} (lo : 4 ≤ t) (hi : 2*t+6 ≤ B)
    (w : Route β N B δ i j q) (room : 2*j ≤ B) :
    leftExcess β t f δ (B+t+i) ≤ q * leftExcess β t f δ (B+t+j) := by
  induction w with
  | skip i j le =>
    rw [one_mul,leftExcess,leftExcess]
    rw [show ({t,B+t+i} : Finset ℕ) = {B+t+i,t} by ext; simp [or_comm]]
    exact sub_le_sub (sub_le_sub (shrink β (by omega) (by omega) (by omega) h
      (by omega) (by omega) (Or.inl rfl)) le_rfl) le_rfl
  | @edge i l k p a =>
    rw [show B+t+(i+l) = B+t+i+l by omega]
    exact backward β per lo hi room h bd (show 1 ≤ k+1 by linarith)
      (enlarge β a (by linarith))
  | @chain i j l p q a b il ir =>
    rw [mul_assoc]
    exact (il (by have := (limits β b).1; omega)).trans
      (mul_le_mul_of_nonneg_left (ir room) (limits β a).2.1.le)

#print axioms limits
#print axioms shrink
#print axioms pull
end ObliqueWilson.Time.Staple.Radius
