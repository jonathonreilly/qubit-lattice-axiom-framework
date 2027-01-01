import Thermal.RibbonFaces

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {U V : Config N}

def seamRise (o : Fin (N 0)) (i : ℕ) (U V : Config N) :=
  ∑ x, if ribbonCross o i x then ribbonDelta U V x else 0

theorem ribbon_mates_symm (hm : mates U V) : mates V U := fun x j hj => (hm x j hj).symm

theorem ribbon_cross_delta (S : Finset (Site N)) (hm : mates U V) (x : Site N) :
    let P := refit S U V
    let Q := refit S V U
    let y := step x 0
    (ribbonFace P x ribbonTime + ribbonFace Q x ribbonTime -
      (ribbonFace U x ribbonTime + ribbonFace V x ribbonTime) =
        if x ∈ S ↔ y ∈ S then 0 else ribbonDelta U V x) ∧
     (ribbonDelta P Q x = if x ∈ S ↔ y ∈ S then ribbonDelta U V x else -ribbonDelta U V x) := by
  have h (z : Site N) : U (z,0) = V (z,0) := hm z 0 (by decide)
  dsimp only
  by_cases hx : x ∈ S <;> by_cases hy : step x 0 ∈ S <;>
    simp [ribbon_time_loss,ribbonDelta,refit,hx,hy,h] <;>
    (try constructor) <;> ring

theorem ribbon_action (o : Fin (N 0)) (i : ℕ) (hm : mates U V) :
    action (refit (ribbonCut o i) U V) + action (refit (ribbonCut o i) V U) -
      (action U + action V) = seamRise o i U V := by
  let S := ribbonCut o i
  let D (x : Site N) (p : Plane) :=
    ribbonFace (refit S U V) x p + ribbonFace (refit S V U) x p -
      (ribbonFace U x p + ribbonFace V x p)
  simp only [action_eq_geometric,← Finset.sum_add_distrib,← Finset.sum_sub_distrib,seamRise]
  refine Finset.sum_congr rfl fun x _ => ?_
  change ∑ p, D x p = _
  rw [Finset.sum_eq_single_of_mem ribbonTime (Finset.mem_univ _)]
  · unfold D
    rw [(ribbon_cross_delta S hm x).1]
    simp only [ribbon_cut_iff,S,ite_not]
  intro p _ hp
  dsimp only [D,S]
  rw [ribbon_spatial o i hm x p hp,ribbon_spatial o i (ribbon_mates_symm hm) x p hp]
  split <;> ring

theorem seam_toggle (o : Fin (N 0)) (i j : ℕ) (hm : mates U V) :
    seamRise o j (refit (ribbonCut o i) U V) (refit (ribbonCut o i) V U) =
      if j = i then -seamRise o j U V else seamRise o j U V := by
  unfold seamRise
  by_cases he : j = i
  · subst j
    rw [if_pos rfl,← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun x _ => ?_
    rw [(ribbon_cross_delta _ hm x).2]
    split
    · rename_i h
      rw [if_neg ((ribbon_cut_iff ..).mp h)]
    simp
  rw [if_neg he]
  refine Finset.sum_congr rfl fun x _ => ?_
  by_cases h : ribbonCross o j x
  · have hl : ¬ribbonCross o i x := fun t => he (h.1.symm.trans t.1)
    rw [(ribbon_cross_delta _ hm x).2,if_pos (not_not.mp (mt (ribbon_cut_iff ..).mpr hl))]
  simp only [if_neg h]

theorem seam_cont (o : Fin (N 0)) (i : ℕ) :
    Continuous (fun z : Config N × Config N => seamRise o i z.1 z.2) := by
  unfold seamRise
  apply continuous_finsetSum
  intro x _
  split
  · unfold ribbonDelta loss
    have := continuous_halfTrace
    fun_prop
  exact continuous_const

#print axioms ribbon_mates_symm
#print axioms ribbon_cross_delta
#print axioms ribbon_action
#print axioms seam_toggle
#print axioms seam_cont
end
end GapChain.Thermal
