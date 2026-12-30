import WilsonScreenLayer
import WilsonChain

/-!
Sum relative losses between any two radii. Zero starting power
causes no division assumption and forces zero ending power.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable (d : Depth N)

def fraction (t : ℕ) (D : Finset (Face N)) :=
  gain β d t D / powerAt d β G t

theorem step_bound (hn : 2 ≤ N) {t : ℕ} {D : Finset (Face N)} (h : onLayer d t D) :
    powerAt d β G (t+1) ≤ Real.exp (-fraction β d t D) * powerAt d β G t := by
  have u := layer β d hn (Nat.lt_succ_self t) h
  rcases (Fold.power_nn d β G t).eq_or_lt with e|p
  · rw [← e,mul_zero]
    linarith only [u,e,gain_nn β d t D]
  apply le_trans _ (mul_le_mul_of_nonneg_right (Real.add_one_le_exp _) p.le)
  rw [add_mul,neg_mul,fraction,div_mul_cancel₀ _ p.ne',one_mul]
  linarith only [u]

variable (D : ℕ → Finset (Face N))

def totalLoss (r z : ℕ) := ∑ t ∈ Ico r z, fraction β d t (D t)

theorem decay (hn : 2 ≤ N) {r z : ℕ} (le : r ≤ z)
    (ok : ∀ t ∈ Ico r z, onLayer d t (D t)) :
    powerAt d β G z ≤ Real.exp (-totalLoss β d D r z) * powerAt d β G r := by
  induction z, le using Nat.le_induction with
  | base => simp [totalLoss]
  | succ z le ih =>
    have a := step_bound β d hn (ok z (mem_Ico.mpr ⟨le,by omega⟩))
    have b := ih fun t ht => ok t (mem_Ico.mpr ⟨(mem_Ico.mp ht).1,by
      have := (mem_Ico.mp ht).2
      omega⟩)
    apply (a.trans (mul_le_mul_of_nonneg_left b (Real.exp_pos _).le)).trans_eq
    rw [← mul_assoc,← Real.exp_add,totalLoss,totalLoss,sum_Ico_succ_top le,neg_add_rev]

#print axioms step_bound
#print axioms decay
end ObliqueWilson.Response.Screen
