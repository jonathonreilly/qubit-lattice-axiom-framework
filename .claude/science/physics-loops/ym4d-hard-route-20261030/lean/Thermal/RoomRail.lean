import Thermal.RoomSum

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} {k r d : ℕ} {o : Fin (N 0)}
variable {C : Rooms N ι k} {X Y : Config N}
variable [DecidableEq ι]

def roomAllowance (k : ℕ) := 2*roomFactor k*(1 + roomFactor k)

theorem room_rail (h : roomAgree C o r d X Y) (b : ι) :
    ∑ x ∈ roomSites C o r d b, roomDist X Y 1 x ≤
      roomAllowance k * ∑ x ∈ roomSites C o r d b, roomPay X Y x := by
  let A := roomSites C o r d b
  let W (x : Site N) := if x ∈ A then roomDist X Y 2 x else 0
  let G (x : Site N) := 2 * (roomPay X Y x + W (step x 1))
  have hw (x) : 0 ≤ W x := ite_nonneg (room_dist_nn ..) le_rfl
  have hg (x) : 0 ≤ G x :=
    mul_nonneg (by norm_num) (add_nonneg (room_pay_nn ..) (hw _))
  have hm : ∑ x ∈ A, roomDist X Y 1 x ≤ roomFactor k * ∑ x ∈ A, G x := by
    refine room_stack (i := 2) (u := fun x => C.depth x 2) (P := fun x => roomActive C.rank x 1)
      hg (fun _ hx => room_zero h hx) ?_ ?_ k _ (Finset.Subset.refl _) (fun x _ => C.small x 2)
    · intro x hx hp
      obtain ⟨he,hr,_⟩ := C.along x hp
      exact ⟨room_stay hx (by decide) he,hr⟩
    intro x hx hp t ht
    obtain ⟨_,ha,hb⟩ := room_sites.mp hx
    obtain ⟨_,_,he,hz⟩ := C.along x hp
    refine (room_turn t ht x (room_fixed h ha hb hz)).trans ?_
    unfold G W
    rw [if_pos (show step x 1 ∈ A from room_stay hx (by decide) he)]
    linarith only [mul_le_mul_of_nonneg_left (room_pay_face X Y x ⟨(1,2),by decide⟩)
      (show 0 ≤ 4*t*(t+1) by positivity)]
  have hs : ∑ x ∈ A, W (step x 1) ≤ roomFactor k * ∑ x ∈ A, roomPay X Y x := by
    refine le_trans (Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ A)
      (fun x _ _ => hw (step x 1))) ?_
    have he : ∑ x, W (step x 1) = ∑ x, W x := Equiv.sum_comp (stepBijection N 1) W
    rw [he]
    unfold W
    rw [Finset.sum_ite_mem,Finset.univ_inter]
    exact room_transverse h b (j := 2) (by decide)
  unfold G at hm
  rw [← Finset.mul_sum,Finset.sum_add_distrib] at hm
  unfold roomAllowance
  linarith only [hm,mul_le_mul_of_nonneg_left hs (show 0 ≤ roomFactor k by
    unfold roomFactor; positivity)]

theorem room_all_dist (h : roomAgree C o r d X Y) (b : ι) {j : Dir} (hj : 0 < j) :
    ∑ x ∈ roomSites C o r d b, roomDist X Y j x ≤
      roomAllowance k * ∑ x ∈ roomSites C o r d b, roomPay X Y x := by
  by_cases he : j = 1
  · subst j; exact room_rail h b
  refine (room_transverse h b (j := j) (by revert hj he; fin_cases j <;> decide)).trans
    (mul_le_mul_of_nonneg_right ?_ (Finset.sum_nonneg fun _ _ => room_pay_nn ..))
  unfold roomAllowance
  nlinarith only [show 0 ≤ roomFactor k by unfold roomFactor; positivity]

#print axioms room_rail
#print axioms room_all_dist
end
end GapChain.Thermal
