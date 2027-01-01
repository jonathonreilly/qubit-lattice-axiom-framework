import RadiusLabelFold

/-! Reflect and translate a maximizing pattern until its first half is constant, then reflect once more. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

variable {ι : Type} (Y : ι → SumField N) (d : ∀ i, Fits B (Y i)) (per : N = 2*B)

theorem fill_labels (v : ZMod N → ι) (j : ι) (per : N = 2*B)
    (p : ∀ i : ℕ, i < B → v i = j) : joinLabels v v B = fun _ => j := by
  funext t
  unfold joinLabels
  split_ifs with h
  · simpa using p t.val h
  have w : (-t-1).val < B := by rw [Wall.val_back]; have := t.val_lt; omega
  simpa using p _ w

include d per
theorem extend_labels (w : ZMod N → ι) (j : ι) (start : w 0 = j)
    (h : ∀ v, moment β Y v ≤ moment β Y w) (k : ℕ) (hk : k ≤ B) :
    ∃ u, moment β Y u = moment β Y w ∧ u 0 = j ∧ ∀ i : ℕ, i < k → u i = j := by
  induction k with
  | zero => exact ⟨w,rfl,start,fun i hi => by omega⟩
  | succ k ih =>
    obtain ⟨v,e,a,b⟩ := ih (by omega)
    let u := joinLabels v v B
    have r : moment β Y u = moment β Y w :=
      (fold_max β Y v d per (fun x => (h x).trans_eq e.symm)).trans e
    have w₀ : u (0 + -1) = j := by
      simpa only [u,Nat.cast_zero,neg_zero,sub_eq_add_neg] using
        (labels_back v v per (k:=0) (by omega)).trans (show v (↑(0:ℕ)) = j by simpa using a)
    refine ⟨fun t => u (t + -1),(moment_shift β Y u d (-1)).trans r,w₀,?_⟩
    intro i hi
    cases i with
    | zero => simpa only [Nat.cast_zero] using w₀
    | succ i =>
      simp only [Nat.cast_succ,add_neg_cancel_right]
      exact (labels_first v v per (k:=i) (by omega)).trans (b i (by omega))

theorem label_bound [Fintype ι] (v : ZMod N → ι)
    (h : ∀ i : ι, moment β Y (fun _ => i) ≤ 1) : moment β Y v ≤ 1 := by
  classical
  obtain ⟨w,_,r⟩ := exists_max_image univ (moment β Y) ⟨v,mem_univ _⟩
  have m (x) := r x (mem_univ x)
  obtain ⟨u,e,_,a⟩ := extend_labels β Y d per w _ rfl m B le_rfl
  have z := fold_max β Y u d per (fun x => (m x).trans_eq e.symm)
  rw [fill_labels _ _ per a] at z
  exact ((m v).trans_eq (z.trans e).symm).trans (h _)

#print axioms fill_labels
#print axioms extend_labels
#print axioms label_bound
end Board
end ObliqueWilson.Time.Staple.Radius
