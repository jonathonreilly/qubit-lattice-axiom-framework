import RadiusConvert

/-! Place the pin at three for the slab identities and
translate the final comparison to the origin. Consecutive strips
can have the same constant at every width. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Sweep
variable {a b s i j : ℕ}

variable {B d m : ℕ} {C δ τ : ℝ}

def rateAt (C : ℝ) := Binary.factor (4*(C+1)+1)

theorem rate_range (h : 0 ≤ C) : 0 < rateAt C ∧ rateAt C < 1 :=
  range_factor (by linarith only [h])

theorem pin (per : N = 2*B) (size : 12 ≤ B) (room : 2*(d+s) ≤ B)
    (pos : 0 < s) (nn : 0 ≤ C) (e : 4*δ < τ)
    (h : Budget β N 3 (3+(B+d)) s C δ) : Pin β N B d s (4*(C+1)) τ := by
  have a := decisions β (compares β (by omega) (by omega) (by omega) pos nn h) e
  have u := Triple.shift_pair (N:=N) (t:=3) (a:=0) (b:=B+d+s) (by omega) (by omega)
  have v := Triple.shift_pair (N:=N) (t:=3) (a:=0) (b:=B+d) (by omega) (by omega)
  have z := Triple.shift_one (N:=N) (t:=3) (a:=0) (by omega)
  rw [show 3 + (B+d+s) = 3+(B+d)+s by omega] at u
  exact transport β (Triple.undo_carries u) (Triple.undo_carries v)
    (Triple.undo_carries z) a

def Strips (N : ℕ) [NeZero N] (B s m : ℕ) (C δ : ℝ) : Prop :=
  ∀ i < m, Budget β N 3 (3+(B+i*s)) s C δ

theorem chain (per : N = 2*B) (size : 12 ≤ B) (room : 2*(m*s) ≤ B)
    (pos : 0 < s) (nn : 0 ≤ C) (e : 4*δ < τ)
    (h : Strips β N B s m C δ) : Route β N B τ 0 (m*s) (rateAt C^m) := by
  induction m with
  | zero =>
    rw [zero_mul,pow_zero]
    exact .skip _ _ le_rfl
  | succ m ih =>
    rw [Nat.succ_mul m s] at room ⊢
    rw [pow_succ]
    exact .chain (ih (by omega) (fun i k => h i (by omega)))
      (.edge (by linarith only [nn]) (pin β per size room pos nn e (h m (by omega))))

#print axioms rate_range
#print axioms pin
#print axioms chain
end Sweep
end ObliqueWilson.Time.Staple.Radius
