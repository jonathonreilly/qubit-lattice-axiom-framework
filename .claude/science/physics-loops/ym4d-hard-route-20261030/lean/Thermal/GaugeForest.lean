import Thermal.LinkFrame

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

/-- Each visible edge points to a lower level and there is at most one
outgoing visible edge per vertex. Entries in s have been integrated. -/
def pointsDown (s : List (Edge R)) :=
  ∃ r : Vertex R → ℕ,
    (∀ x d, (x,d) ∉ s → r (spatialStep x d) < r x) ∧
    (∀ x d j, (x,d) ∉ s → (x,j) ∉ s → d = j)

theorem forest_gauge {s : List (Edge R)} (hs : pointsDown s) (y : Slice R) :
    ∃ g : Gauges R, ∀ j, j ∉ s → gaugeAction R (y,g) j = 1 := by
  classical
  obtain ⟨r,hr,hu⟩ := hs
  suffices ht : ∀ n : ℕ, ∃ g : Gauges R, ∀ x d, (x,d) ∉ s → r x < n →
      g x * y (x,d) = g (spatialStep x d) by
    obtain ⟨g,hg⟩ := ht ((Finset.univ.sup r)+1)
    refine ⟨g,?_⟩
    rintro ⟨x,d⟩ hj
    change g x * y (x,d) * (g (spatialStep x d))⁻¹ = 1
    rw [hg x d hj (Nat.lt_succ_of_le (Finset.le_sup (f := r) (Finset.mem_univ _))),
      mul_inv_cancel]
  intro n
  induction n with
  | zero => exact ⟨1,fun _ _ _ h => by omega⟩
  | succ n ih =>
    obtain ⟨g,hg⟩ := ih
    let f (x : Vertex R) := if h : ∃ d, (x,d) ∉ s then
      g (spatialStep x h.choose) * (y (x,h.choose))⁻¹ else 1
    let u : Gauges R := fun x => if r x = n then f x else g x
    refine ⟨u,?_⟩
    intro x d hd hx
    have hl : r (spatialStep x d) < n := (hr x d hd).trans_le (Nat.le_of_lt_succ hx)
    simp only [u,if_neg hl.ne]
    split
    · have h : ∃ a, (x,a) ∉ s := ⟨d,hd⟩
      rw [show f x = g (spatialStep x h.choose) * (y (x,h.choose))⁻¹ from dif_pos h,
        hu x _ _ h.choose_spec hd,inv_mul_cancel_right]
    · exact hg x d hd (by omega)

theorem hidden_agree (s : List (Edge R)) (k : PairFn (Slice R))
    (x y : Slice R) (hy : ∀ j, j ∉ s → y j = 1) :
    hideAll s k (x,y) = hideAll s k (x,1) := by
  suffices he : ∀ A : Finset (Edge R), (∀ i ∈ A, i ∈ s) → ∀ z : Slice R,
      (∀ i, i ∉ A → z i = 1) → hideAll s k (x,z) = hideAll s k (x,1) by
    exact he s.toFinset (by simp) y (by simpa using hy)
  intro A
  induction A using Finset.induction_on with
  | empty =>
    intro _ z hz
    rw [show z = 1 by funext i; exact hz i (by simp)]
  | @insert e A he ih =>
    intro ha z hz
    have hu := hide_fixed (ha e (Finset.mem_insert_self ..)) k (z e) (x,z)
    refine hu.symm.trans (ih (fun i hi => ha i (Finset.mem_insert_of_mem hi))
      ((rotateLink e (z e))⁻¹*z) ?_)
    intro i hi
    by_cases h : i = e
    · subst i; simp [rotateLink]
    · simp [rotateLink,h,hz i (by simp [h,hi])]

theorem forest_constant {s : List (Edge R)} (hs : pointsDown s)
    {k : PairFn (Slice R)} (hk : endGauge k) (x y : Slice R) :
    hideAll s k (x,y) = hideAll s k (x,1) := by
  obtain ⟨g,hg⟩ := forest_gauge hs y
  exact (hide_endGauge hk s x y g).symm.trans (hidden_agree s k x _ hg)

#print axioms forest_gauge
#print axioms hidden_agree
#print axioms forest_constant
end
end GapChain.Thermal
