import Thermal.CollarEnds

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d i : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

theorem collar_jumps (ha : anchored (collar o r d E)) (hb : 0 < β) (U X Y : Config N) :
    (∑ j : Fin d, max (β * seamRise o (r+j.val) (refit E U X) (refit E U Y)) 0) ≤
      4 * β * (totalLoss (anchorSet (collar o r d E)) (refit E U X) +
        totalLoss (anchorSet (collar o r d E)) (refit E U Y)) := by
  let A := collar o r d E
  let ι (j : Fin d) : Fin (r+d) := ⟨r+j.val, by omega⟩
  let F (i : Fin (r+d)) := max (β * seamRise o i.val (refit A U X) (refit A U Y)) 0
  have hj : Function.Injective ι := by
    intro x y he
    have he' := congrArg Fin.val he
    dsimp [ι] at he'
    exact Fin.ext (Nat.add_left_cancel he')
  have ht (Z : Config N) : totalLoss (anchorSet A) (refit A U Z) =
      totalLoss (anchorSet A) (refit E U Z) := by
    rw [anchor_sum,anchor_sum]
    refine Finset.sum_congr rfl fun x hx => ?_
    have he : x ∈ E := ((collar_mem x).mp hx).1
    have hy : step x 2 ∉ E := by
      intro h
      apply ha x hx
      rw [collar_mem,ribbon_height_space o x 2 (by decide)]
      exact ⟨h,((collar_mem x).mp hx).2⟩
    simp [ribbon_side_loss,refit,hx,he,ha x hx,hy,A]
  have h := ribbon_charge o (r+d) ha hb U X Y
  dsimp only at h
  rw [ht X,ht Y] at h
  refine le_trans ?_ h
  change _ ≤ ∑ i, F i
  refine le_trans ?_ (Finset.sum_le_sum_of_subset_of_nonneg
    (Finset.subset_univ (Finset.univ.image ι)) (fun i _ _ => le_max_right _ _))
  rw [Finset.sum_image hj.injOn]
  refine le_of_eq (Finset.sum_congr rfl fun j _ => ?_)
  rw [collar_seam (Nat.le_add_right r j.val) (by omega : r+j.val < r+d)]

theorem collar_sieve (β : ℝ) (U : Config N)
    (hf : ribbonReads E (fun x => ribbonHeight o x ≤ r) f)
    (hg : ribbonReads E (fun x => r+d ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) :
    (∫ z, ribbonTest β E U f g z ∂twinHaar N) =
      ∫ z, ribbonTest β E U f g z *
        ∏ j : Fin d, unpaired (β * seamRise o (r+j.val)
          (refit E U z.1) (refit E U z.2)) ∂twinHaar N := by
  let S (j : Fin d) := ribbonCut o (r+j.val)
  let ι (j : Fin d) : Fin (r+d) := ⟨r+j.val, by omega⟩
  let D (j : Fin d) := ribbonJump β E U o (ι j)
  refine ribbon_sieve S D (ribbon_test_cont β E U cf cg) (fun j => ribbon_jump_cont ..)
    ?_ ?_ Finset.univ
  · intro j z
    have hi : r ≤ r+j.val := by omega
    have hj : r+j.val < r+d := by omega
    have he : density β (refit E U (refit (S j) z.1 z.2)) *
          density β (refit E U (refit (S j) z.2 z.1)) =
        density β (refit E U z.1) * density β (refit E U z.2) * Real.exp (-D j z) := by
      rw [refit_exchange _ E U z.1 z.2,refit_exchange _ E U z.2 z.1]
      simp only [density,← Real.exp_add,D,ribbonJump,ι,
        ← ribbon_action o (r+j.val) (refit_mates E U z.1 z.2),S]
      congr 1
      ring
    unfold ribbonTest exchange
    dsimp only
    rw [he,collar_before hf hi,collar_before hf hi,collar_after hg hj]
    ring
  · intro i j z
    simpa only [ι,Fin.mk.injEq, Nat.add_left_cancel_iff,Fin.val_inj] using
      ribbon_jump_exchange (E := E) β U o (ι i) (ι j) z

#print axioms collar_jumps
#print axioms collar_sieve
end
end GapChain.Thermal
