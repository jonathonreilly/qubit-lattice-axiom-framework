import Thermal.TurnTop
import Thermal.FaceCount

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

def localOrder (hv : R.Valid) :=
  (faceOrder hv).filter fun e => decide (e.1 ≠ highSite hv)

def topOrder (hv : R.Valid) :=
  (faceOrder hv).filter fun e => decide (e.1 = highSite hv)

theorem order_split (hv : R.Valid) : faceOrder hv = localOrder hv ++ topOrder hv := by
  suffices hs : ∀ l : List (Edge R), l.Pairwise (fun e f => facePriority hv f ≤ facePriority hv e) →
      l = (l.filter fun e => decide (e.1 ≠ highSite hv)) ++
        (l.filter fun e => decide (e.1 = highSite hv)) from hs _ (face_sorted hv)
  intro l
  induction l with
  | nil => intro; rfl
  | cons e l ih =>
    intro hp
    obtain ⟨ha,hb⟩ := List.pairwise_cons.mp hp
    by_cases he : e.1 = highSite hv
    · have ht (f) (hf : f ∈ l) : f.1 = highSite hv := by
        by_contra hn
        have := ha f hf
        simp [facePriority,he,hn] at this
      have hz : (l.filter fun e => decide (e.1 ≠ highSite hv)) = [] :=
        List.filter_eq_nil_iff.mpr fun f hf => by simp [ht f hf]
      have hw : (l.filter fun e => decide (e.1 = highSite hv)) = l :=
        List.filter_eq_self.mpr fun f hf => by simp [ht f hf]
      simp only [List.filter_cons,hz,hw]
      simp [he]
    simp only [List.filter_cons]
    simpa [he] using ih hb

theorem hide_compare (s : List (Edge R)) (k : PairFn (Slice R))
    (x y v : Slice R) (hy : ∀ j, j ∉ s → y j = v j) :
    hideAll s k (x,y) = hideAll s k (x,v) := by
  suffices he : ∀ A : Finset (Edge R), (∀ i ∈ A, i ∈ s) → ∀ z : Slice R,
      (∀ i, i ∉ A → z i = v i) → hideAll s k (x,z) = hideAll s k (x,v) by
    exact he s.toFinset (by simp) y (by simpa using hy)
  intro A
  induction A using Finset.induction_on with
  | empty =>
    intro _ z hz
    rw [show z = v by funext i; exact hz i (by simp)]
  | @insert e A he ih =>
    intro ha z hz
    have hu := hide_fixed (ha e (Finset.mem_insert_self ..)) k (z e * (v e)⁻¹) (x,z)
    refine hu.symm.trans (ih (fun i hi => ha i (Finset.mem_insert_of_mem hi))
      ((rotateLink e (z e * (v e)⁻¹))⁻¹*z) ?_)
    intro i hi
    by_cases h : i = e
    · subst i; simp [rotateLink]
    · simp [rotateLink,h,hz i (by simp [h,hi])]

theorem top_compare {hv : R.Valid} (k : PairFn (Slice R)) (x : Slice R) {y v : Slice R}
    (hy : treeUnit hv y) (hv' : treeUnit hv v)
    (he : ∀ i, y (highSite hv,i) = v (highSite hv,i)) :
    hideAll (localOrder hv) k (x,y) = hideAll (localOrder hv) k (x,v) := by
  apply hide_compare
  rintro ⟨z,i⟩ hz
  by_cases hx : z = highSite hv
  · subst z; exact he i
  have hn : (z,i) ∉ faceOrder hv := fun h => hz (List.mem_filter.mpr ⟨h,by simp [hx]⟩)
  rw [hy _ hn,hv' _ hn]

#print axioms order_split
#print axioms hide_compare
#print axioms top_compare
end
end GapChain.Thermal
