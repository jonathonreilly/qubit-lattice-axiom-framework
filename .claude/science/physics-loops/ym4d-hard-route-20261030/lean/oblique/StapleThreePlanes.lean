import StapleBudget

/-! Two types of questions on three time planes. For the near
one use a constant decision as the baseline. For the other
use the left endpoint. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
namespace Triple
open Strip
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

open _root_.ObliqueWilson.Time.Staple.Binary

def Outward (N : ℕ) [NeZero N] (B s : ℕ) (k : ℝ) : Prop :=
  ∀ t, 4 ≤ t → 2*(t+s)+6 ≤ B →
    Decisions β (planes N {t,B+t}) (planes N {t+s}) (planes N ∅) k

def Returning (N : ℕ) [NeZero N] (B s d : ℕ) : Prop :=
  ∃ (I : Finset ℕ) (K : ℕ → ℝ), I ⊆ range s ∧ (∀ i ∈ I, 1 ≤ K i) ∧
    ((d+1:ℕ):ℝ) * Real.log s ≤ ∑ i ∈ range s, loss I K i ∧
    ∀ t, 4 ≤ t → 2*t+6 ≤ B → ∀ i ∈ I,
      Decisions β (planes N {t,here B t s (i+1)}) (planes N {here B t s i,t})
        (planes N {t}) (K i)

variable {B s d : ℕ} {k : ℝ}

theorem accumulated (hs : 0 < s) (b : Returning β N B s d) :
    ∃ r : ℕ → ℝ, (∀ i, 0 ≤ r i) ∧ Along β N B s s r ∧
      (s:ℝ)^(d+1) * (∏ i ∈ range s, r i) ≤ 1 := by
  obtain ⟨I,K,_,h,z,a⟩ := b
  refine ⟨remain I K,Triple.nonneg h,?_,budget hs h z⟩
  intro t l u i _
  by_cases e : i ∈ I
  · rw [show remain I K i = Binary.factor (K i) by simp [remain,loss,e,Binary.factor]]
    exact from_events β (h i e) (by simp) (a t l u i e)
  rw [show remain I K i = 1 by simp [remain,loss,e]]
  exact skip β _ _ _ _

theorem finite (per : N = 2*B) (lo : 4 ≤ s) (room : 2*(s*s) ≤ B)
    (p : 1 ≤ k) (front : Outward β N B s k) (back : Returning β N B s d)
    (v : 1 ≤ (s:ℝ)^d * V β (clover N) (2*s))
    (m : ℕ) (hi : 2*((m+1)*s)+6 ≤ B) :
    (s:ℝ) * V β (clover N) (2*((m+1)*s)) ≤
      ((s:ℝ)*Binary.factor k^m + 4*m) * V β (clover N) (2*s) := by
  have hs : 0 < s := by omega
  have a : Across β N B s (Binary.factor k) :=
    fun t l u => from_events β p (by simp) (front t l u)
  obtain ⟨r,z,b,c⟩ := accumulated β hs back
  have w := Triple.ratio β per a (range_factor p).1.le (range_factor p).2.le b z room m lo hi
  have e : (s:ℝ) * (∏ i ∈ range s, r i) ≤ V β (clover N) (2*s) := by
    apply le_of_mul_le_mul_left _ (by positivity : (0:ℝ) < (s:ℝ)^d)
    rw [← mul_assoc,← pow_succ]
    exact c.trans v
  linarith only [mul_le_mul_of_nonneg_left w (Nat.cast_nonneg s),
    mul_le_mul_of_nonneg_left e (Nat.cast_nonneg m)]

#print axioms accumulated
#print axioms finite

end Triple
end ObliqueWilson.Time.Staple
