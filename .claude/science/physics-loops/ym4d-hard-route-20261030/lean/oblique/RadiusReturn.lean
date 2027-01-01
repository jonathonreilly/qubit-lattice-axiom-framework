import RadiusStrength

/-! Return along as many strips as needed for the reference
amplitude. No polynomial visibility or fixed number of strips
is imposed in this version. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

open Sweep
variable {B s m : ℕ} {C δ τ ε : ℝ}

def Across (N : ℕ) [NeZero N] (B s m : ℕ) (C δ : ℝ) : Prop :=
  ∀ d < m, Supply β N 3 (3+(B+d*s)) s C δ

theorem traverse (per : N = 2*B) (size : 12 ≤ B) (room : 2*(m*s) ≤ B)
    (nn : 0 ≤ C) (e : 4*δ < τ)
    (h : Across β N B s m C δ) : Route β N B τ 0 (m*s) (rateAt C^m) := by
  induction m with
  | zero =>
    rw [zero_mul,pow_zero]
    exact .skip _ _ le_rfl
  | succ m ih =>
    rw [Nat.succ_mul m s] at room ⊢
    rw [pow_succ]
    exact .chain (ih (by omega) (fun i k => h i (by omega)))
      (Spatial.interval β per size room nn e (h m (by omega)))

def Enough (N : ℕ) [NeZero N] (B s : ℕ) (C ε : ℝ) : Prop :=
  ∃ (m : ℕ) (δ : ℝ), 0 < m ∧ 2*(m*s) ≤ B ∧ 0 ≤ δ ∧
    1024*δ + 4*rateAt C^m < ε * V β (clover N) (2*s) ∧
    Across β N B s m C δ

theorem control (per : N = 2*B) (size : 12 ≤ B)
    (nn : 0 ≤ C) (w : Enough β N B s C ε) : Control β N B s (rateAt C) ε := by
  obtain ⟨m,δ,pos,room,z,h,d⟩ := w
  obtain ⟨τ,e,l⟩ := exists_between
    (show 4*δ < (ε*V β (clover N) (2*s)-4*rateAt C^m)/256 by linarith only [h])
  have u := traverse β per size room nn e d
  have b := d 0 pos
  rw [zero_mul] at b
  have v := Spatial.interval β per size
    (show 2*(0+s) ≤ B by have := Nat.le_mul_of_pos_left s pos; omega) nn e b
  rw [zero_add] at v
  exact ⟨τ,0,s,m*s,_,_,by linarith only [e,z],by omega,by omega,v,le_rfl,room,u,
    by linarith only [l]⟩

#print axioms traverse
#print axioms control
end Spatial
end ObliqueWilson.Time.Staple.Radius
