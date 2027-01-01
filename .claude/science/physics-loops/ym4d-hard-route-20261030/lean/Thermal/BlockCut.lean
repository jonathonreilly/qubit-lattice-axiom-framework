import Thermal.StarCut

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box} {I : Type*} [Fintype I] [DecidableEq I]
variable {p : Edge R → I} {c : I → I → ℝ} {F : Slice R → ℝ} {β : ℝ}

/-- Only a single central flip on the first block is needed. -/
def cutCosts (p : Edge R → I) (F : Slice R → ℝ) (c : I → I → ℝ) :=
  ∀ i a, a ≠ p i → ∀ w v : Slice R, (∀ j, p j ≠ a → w j = v j) →
    F (turn i (dark R) w) - F w - (F (turn i (dark R) v) - F v) ≤ 4*c (p i) a

theorem cut_telescope (h : cutCosts p F c) (i : Edge R) (w : Slice R)
    (hw : ∀ j, p j = p i → w j = 1) :
    F (turn i (dark R) w) - F w - (F (turn i (dark R) 1) - F 1) ≤
      4 * ∑ a ∈ Finset.univ.erase (p i), c (p i) a := by
  suffices he : ∀ s : Finset I, p i ∉ s → ∀ y : Slice R, (∀ j, p j ∉ s → y j = 1) →
      F (turn i (dark R) y) - F y - (F (turn i (dark R) 1) - F 1) ≤
        4 * ∑ a ∈ s, c (p i) a by
    exact he _ (by simp) w (fun j hj => hw j (by simpa using hj))
  intro s
  induction s using Finset.induction_on with
  | empty =>
    intro _ y hy
    rw [show y = 1 by funext j; exact hy j (by simp)]
    simp
  | @insert a s ha ih =>
    intro hi y hy
    have hi' : p i ≠ a ∧ p i ∉ s := by simpa using hi
    let v : Slice R := fun j => if p j = a then 1 else y j
    have hv (j : Edge R) (hj : p j ∉ s) : v j = 1 := by
      by_cases he : p j = a
      · simp [v,he]
      exact (if_neg he).trans (hy j (by simp [he,hj]))
    have hm := h i a hi'.1.symm y v (fun j hj => (if_neg hj).symm)
    rw [Finset.sum_insert ha]
    linarith only [hm,ih hi'.2 v hv]

def isolatedEnd (p : Edge R → I) (i : Edge R) :=
  ∀ j, j ≠ i → touches (spatialStep i.1 i.2) j → p j ≠ p i

theorem cut_row (hv : R.Valid) (hb : 0 ≤ β) (s t : ℕ) (x z : Slice R)
    (h : cutCosts p (sliceBridge β s t x z) c) (i : Edge R) (hi : isolatedEnd p i) :
    2*β ≤ ∑ a ∈ Finset.univ.erase (p i), c (p i) a := by
  have hh := cut_telescope h i (otherSpokes i) (fun j hj => by
    by_contra hn
    obtain ⟨hne,ht⟩ := spokes_support hv i j hn
    exact hi j hne ht hj)
  have ht (v : Slice R) (j : Edge R) (hj : j ≠ i) : turn i (dark R) v j = v j :=
    turn_other _ _ _ hj
  have ha := sharp_bridge hb s t i x z (turn i (dark R) 1) 1
    (fun j hj => (ht 1 j hj).symm)
  have hd := sharp_bridge hb s t i x z (otherSpokes i) (turn i (dark R) (otherSpokes i))
    (ht _)
  linarith only [hh,ha,hd,congrArg (fun a : ℝ => β*a) (star_cost hv i)]

#print axioms cut_telescope
#print axioms cut_row
end
end GapChain.Thermal
