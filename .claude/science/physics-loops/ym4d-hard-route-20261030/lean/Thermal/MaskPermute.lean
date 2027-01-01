import Thermal.OddMask

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {β u : ℝ}

def pullMarks (P : FaceMask N) (σ : Equiv.Perm Dir) : FaceMask (N ∘ σ) :=
  fun z i j => P (siteEquiv N σ z) (σ i) (σ j)

def pushMarks (N : Sides) (σ : Equiv.Perm Dir) (P : FaceMask (N ∘ σ)) : FaceMask N :=
  fun z i j => P ((siteEquiv N σ).symm z) (σ.symm i) (σ.symm j)

theorem pull_push (N : Sides) (σ : Equiv.Perm Dir) (P : FaceMask (N ∘ σ)) :
    pullMarks (pushMarks N σ P) σ = P := by
  funext z i j
  simp [pullMarks,pushMarks]

theorem ordered_log (β u : ℝ) {P : FaceMask N} (hp : maskSymm P) (U : Config N) :
    (∑ p : Face N, faceLog β u (P p.1 p.2.val.1 p.2.val.2) (1-faceTrace U p)) =
      2 * maskLog β u P U := by
  rw [Fintype.sum_prod_type,maskLog,Finset.mul_sum]
  refine Finset.sum_congr rfl fun z _ => ?_
  let a (p : OrderedPlane) := faceLog β u (P z p.val.1 p.val.2) (1-faceTrace U (z,p))
  change (∑ p, a p) = _
  rw [← orientations.sum_comp a,Fintype.sum_sum_type,two_mul]
  refine congrArg₂ (· + ·) rfl (Finset.sum_congr rfl fun p _ => ?_)
  change faceLog β u (P z p.val.2 p.val.1)
    (1 - halfTrace (transport U z p.val.2 p.val.1)) = _
  rw [hp,halfTrace_reverse U z p.val.1 p.val.2]

theorem mark_permute (β u : ℝ) {P : FaceMask N} (hp : maskSymm P) (σ : Equiv.Perm Dir) :
    maskMean β u (pullMarks P σ) = maskMean β u P := by
  let Q := pullMarks P σ
  have hq : maskSymm Q := fun _ _ _ => hp _ _ _
  unfold maskMean
  rw [← (measurePreserving_relabel N σ).integral_comp'
    (fun U => density β U * Real.exp (maskLog β u Q U))]
  refine integral_congr_ae (ae_of_all _ fun U => ?_)
  have he : maskLog β u Q (relabel N σ U) = maskLog β u P U := by
    apply mul_left_cancel₀ (by norm_num : (2:ℝ) ≠ 0)
    rw [← ordered_log β u hq,← ordered_log β u hp]
    refine Eq.trans ?_ ((faceEquiv N σ).sum_comp (fun p =>
      faceLog β u (P p.1 p.2.val.1 p.2.val.2) (1-faceTrace U p)))
    refine Finset.sum_congr rfl fun p _ => ?_
    rw [faceTrace_relabel]
    rfl
  simp only [density,action_relabel,he]

theorem remove_first_axis (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1)
    (h2 : 2 ≤ N 0) {P : FaceMask N} (hp : maskSymm P) :
    ∃ Q : FaceMask N, maskSymm Q ∧ maskMean β u P ≤ maskMean β u Q ∧
      ∀ i, i = 0 ∨ unmarked P i → unmarked Q i := by
  by_cases hn : Even (N 0)
  case neg =>
    obtain ⟨k,hk⟩ := (Nat.even_or_odd (N 0)).resolve_left hn
    obtain ⟨m,hm⟩ : ∃ m, N 0 = m+1+(m+1)+1 := ⟨k-1,by omega⟩
    obtain ⟨B,rfl⟩ : ∃ B : Box, N = sides (m+1+(m+1)+1) B := by
      refine ⟨⟨N 1,N 2,N 3⟩,?_⟩
      funext i
      fin_cases i
      · exact hm
      all_goals rfl
    exact odd_zero hb hu h1 hp
  obtain ⟨k,hk⟩ := hn
  obtain ⟨m,hm⟩ : ∃ m, N 0 = m+1+(m+1) := ⟨k-1,by omega⟩
  obtain ⟨B,rfl⟩ : ∃ B : Box, N = sides (m+1+(m+1)) B := by
    refine ⟨⟨N 1,N 2,N 3⟩,?_⟩
    funext i
    fin_cases i
    · exact hm
    all_goals rfl
  exact remove_zero hb hu h1 hp

theorem remove_axis (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1)
    (i : Dir) (h2 : 2 ≤ N i) {P : FaceMask N} (hp : maskSymm P) :
    ∃ Q : FaceMask N, maskSymm Q ∧ maskMean β u P ≤ maskMean β u Q ∧
      ∀ j, j = i ∨ unmarked P j → unmarked Q j := by
  let σ := Equiv.swap (0:Dir) i
  have hi : σ 0 = i := Equiv.swap_apply_left _ _
  have h0 : (N ∘ σ) 0 = N i := congrArg N hi
  have hP : maskSymm (pullMarks P σ) := fun _ _ _ => hp _ _ _
  obtain ⟨Q,hq,hle,hU⟩ := remove_first_axis hb hu h1 (h0.symm ▸ h2) hP
  have hs : maskSymm (pushMarks N σ Q) := fun _ _ _ => hq _ _ _
  refine ⟨_,hs,?_,?_⟩
  · rw [← mark_permute β u hp σ,← mark_permute β u hs σ,pull_push]
    exact hle
  intro j hj z k
  refine hU (σ.symm j) ?_ ((siteEquiv N σ).symm z) (σ.symm k)
  rcases hj with rfl|hj
  · left
    exact σ.symm_apply_eq.mpr hi.symm
  right
  intro x l
  unfold pullMarks
  rw [σ.apply_symm_apply]
  exact hj _ _

#print axioms pull_push
#print axioms ordered_log
#print axioms mark_permute
#print axioms remove_first_axis
#print axioms remove_axis
end
end GapChain.Thermal
