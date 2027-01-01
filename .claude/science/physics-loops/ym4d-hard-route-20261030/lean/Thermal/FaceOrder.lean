import Thermal.TreeOrder

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

/- A seam crossing can increase the distance to the top. List
these crossings first, reserving the three top edges for last. -/
open Classical in
def facePriority (hv : R.Valid) (e : Edge R) : ℕ :=
  if e.1 = highSite hv then 0 else
    topDistance e.1 + 1 +
      if canRise e.1 e.2 then 0 else Finset.univ.sup (topDistance (R := R)) + 1

def faceOrder (hv : R.Valid) : List (Edge R) :=
  (chordList hv).mergeSort fun e f => decide (facePriority hv f ≤ facePriority hv e)

theorem face_perm (hv : R.Valid) : (faceOrder hv).Perm (chordList hv) :=
  List.mergeSort_perm _ _

theorem face_down (hv : R.Valid) : pointsDown (faceOrder hv) := by
  have h := chord_down hv
  unfold pointsDown at *
  simpa only [(face_perm hv).mem_iff] using h

theorem face_sorted (hv : R.Valid) :
    (faceOrder hv).Pairwise (fun e f => facePriority hv f ≤ facePriority hv e) := by
  exact (List.pairwise_mergeSort
    (le := fun e f => decide (facePriority hv f ≤ facePriority hv e))
    (fun _ _ _ h k => decide_eq_true (Nat.le_trans (of_decide_eq_true k) (of_decide_eq_true h)))
    (fun a b => by
      rcases le_total (facePriority hv a) (facePriority hv b) with h|h <;> simp [h])
    (chordList hv)).imp (fun h => of_decide_eq_true h)

theorem face_earlier {hv : R.Valid} {u v : List (Edge R)} {e : Edge R}
    (h : faceOrder hv = u ++ e :: v) {f : Edge R} (hf : f ∈ u) :
    facePriority hv e ≤ facePriority hv f := by
  have hs := face_sorted hv
  rw [h] at hs
  exact (List.pairwise_append.mp hs).2.2 f hf e (List.mem_cons_self ..)

theorem face_top_tail {hv : R.Valid} {u v : List (Edge R)} {d : Fin 3}
    (h : faceOrder hv = u ++ (highSite hv,d) :: v) {e : Edge R} (he : e ∈ v) :
    e.1 = highSite hv := by
  have hs := face_sorted hv
  rw [h] at hs
  have hk := (List.pairwise_cons.mp (List.pairwise_append.mp hs).2.1).1 e he
  by_contra hn
  simp [facePriority,hn] at hk

#print axioms face_perm
#print axioms face_down
#print axioms face_sorted
#print axioms face_earlier
#print axioms face_top_tail
end
end GapChain.Thermal
