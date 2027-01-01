import RadiusSum

/-! A weak Poincaré inequality restricted to sums of bounded
functions of individual planes and a shared pin. C multiplies
the square of the width. The defect scales the same way. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Sweep
variable {a b s i j : ℕ}

def Budget (N : ℕ) [NeZero N] (a b s : ℕ) (C δ : ℝ) : Prop :=
  ∀ v : ℕ → Obs G N, (∀ i ∈ range s, (wallsAt N a (b+(i+1))).reads (v i)) →
    (∀ i ∈ range s, ∀ U, |v i U| ≤ 1) →
    spread β a (∑ i ∈ range s, v i) ≤
      (s:ℝ)^2 * (C * (∑ i ∈ range s, innovation β (b+(i+1)) (v i)) + δ)

def Estimate (A B H : Region N) (K δ : ℝ) : Prop :=
  ∀ x y : Obs G N, A.reads x → B.reads y → (∀ U, |x U| ≤ 1) →
    Q β x - Q β (H.given ct β x) ≤ K * Q β (x-y) + δ

variable {C δ : ℝ}

theorem compares (left : 3 ≤ a) (start : a+2 ≤ b) (right : b+s+3 ≤ N)
    (pos : 0 < s) (nn : 0 ≤ C) (h : Budget β N a b s C δ) :
    Estimate β (wallsAt N a (b+s)) (wallsAt N a b) (planes N {a}) (C+1) δ := by
  intro x y r t d
  have k := h (forecasts β a b x)
    (fun _ _ => project_kept _ _ ct β x)
    (fun _ _ => Information.Junction.given_abs ct β _ x d)
  have l := (accumulate β left start right r).trans k
  have w := le_of_mul_le_mul_left l (by positivity : 0 < (s:ℝ)^2)
  have u := mul_le_mul_of_nonneg_left (telescope β left start right r) nn
  have e : Q β x - Q β (readAt β a b x) ≤ Q β (x-y) := Strip.optimal β _ x y t
  have m := mul_le_mul_of_nonneg_left e (add_nonneg nn zero_le_one)
  rw [spread,retain] at w
  change Q β x - Q β (baseAt β a x) ≤ _
  linarith only [w,u,m]

#print axioms compares
end Sweep
end ObliqueWilson.Time.Staple.Radius
