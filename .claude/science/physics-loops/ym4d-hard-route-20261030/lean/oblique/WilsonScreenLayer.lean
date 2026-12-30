import WilsonScreenBessel
import WilsonPropagation

/-!
Apply the responses to the actual predicted mark. In computing
the loss at depth t we can even keep all the inner layers.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable (d : Depth N)

def skip (t k : ℕ) := decide (k ≠ t)

def onLayer (t : ℕ) (D : Finset (Face N)) :=
  spaced D ∧ ∀ p ∈ D, d.r p.val.1 = t

def gain (t : ℕ) (D : Finset (Face N)) :=
  ∑ A ∈ D.powerset.erase ∅,
    let h := read β d (skip t) A (Wave.probe d ct β t)
    test (law G N β) h h / 2^A.card

theorem gain_nn (t : ℕ) (D : Finset (Face N)) : 0 ≤ gain β d t D :=
  sum_nonneg fun _ _ => div_nonneg ((Wave.square _).pos _) (by positivity)

theorem retained {t z : ℕ} (lt : t < z) :
    let μ := law G N β
    let u := read β d (skip t) ∅ (Wave.probe d ct β t)
    powerAt d β G z ≤ test μ u u := by
  let g := Wave.probe d ct β z
  have keep : Kept d (tailMask z) g := predict_keep d β z
  have h : Kept d (tailMask t) g := by
    apply Kept.mono d keep
    simp only [tailMask,decide_eq_true_eq]
    exact fun _ k => lt.le.trans k
  have k : Kept d (skip t) g := by
    apply Kept.mono d keep
    simp only [tailMask,skip,decide_eq_true_eq]
    omega
  have e : powerAt d β G z = (Wave.square (law G N β)).q g := by
    simp only [powerAt,sq]
    rfl
  dsimp only
  rw [e,read,mixed,prod_empty,one_mul]
  apply min_square _ _ g
  rw [project_test _ _ _ _ _ g k]
  change (∫ U, predict d β t U * predict d β z U ∂law G N β) =
    ∫ U, predict d β z U * predict d β z U ∂law G N β
  rw [← test_prediction d ct β t (predict_cont d ct β z) h,
    test_prediction d ct β z (predict_cont d ct β z) keep]

theorem layer (hn : 2 ≤ N) {t z : ℕ} (lt : t < z)
    {D : Finset (Face N)} (h : onLayer d t D) :
    powerAt d β G z + gain β d t D ≤ powerAt d β G t := by
  have a := bessel β d (skip t) hn h.1 (fun p hp => by simp [skip,h.2 p hp])
    (Wave.probe d ct β t)
  rw [powerSum,← sum_erase_add _ _ (mem_powerset.mpr (empty_subset D)),add_comm,
    card_empty,pow_zero,div_one] at a
  apply (add_le_add_left (retained β d lt) (gain β d t D)).trans
  simp only [powerAt,sq]
  exact a

#print axioms gain_nn
#print axioms retained
#print axioms layer
end ObliqueWilson.Response.Screen
