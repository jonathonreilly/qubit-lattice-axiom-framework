import Thermal.RoomRail

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} {k r d : ℕ} {o : Fin (N 0)}
variable {C : Rooms N ι k} {X Y : Config N}
variable [DecidableEq ι]

theorem room_hit_sites {b : ι} {i : Fin d} {x : Site N} {p : Plane}
    (h : roomHit C o b (r+i.val) x p) :
    x ∈ roomSites C o r d b ∧ step x 0 ∈ roomSites C o r d b := by
  have hs : ribbonHeight o (step x 0) ≤ ribbonHeight o x + 1 ∧
      ribbonHeight o x ≤ ribbonHeight o (step x 0) + 1 := by
    simpa [ribbonHeight,step] using cyclic_next o (x 0)
  rw [room_sites,room_sites,C.time,h.1]
  have hm : min (ribbonHeight o x) (ribbonHeight o (step x 0)) = r+i.val := h.2.2.1
  exact ⟨⟨rfl,by omega,by omega⟩,⟨rfl,by omega,by omega⟩⟩

theorem room_hit_sum (C : Rooms N ι k) (o : Fin (N 0)) (r d : ℕ) (b : ι)
    (X Y : Config N) (x : Site N) (p : Plane) :
    (∑ i : Fin d, if roomHit C o b (r+i.val) x p then max (roomDelta X Y x p) 0 else 0) ≤
      (if x ∈ roomSites C o r d b then roomPay X Y x else 0) +
      4 * (if step x 0 ∈ roomSites C o r d b then roomDist X Y p.val.2 (step x 0) else 0) := by
  have hn : 0 ≤ (if x ∈ roomSites C o r d b then roomPay X Y x else 0) +
      4 * (if step x 0 ∈ roomSites C o r d b then roomDist X Y p.val.2 (step x 0) else 0) := by
    exact add_nonneg (ite_nonneg (room_pay_nn ..) le_rfl)
      (mul_nonneg (by norm_num) (ite_nonneg (room_dist_nn ..) le_rfl))
  by_cases he : ∃ i : Fin d, roomHit C o b (r+i.val) x p
  · obtain ⟨i,hi⟩ := he
    rw [Finset.sum_eq_single_of_mem i (Finset.mem_univ _),if_pos hi]
    · refine max_le ?_ hn
      rw [if_pos (room_hit_sites hi).1,if_pos (room_hit_sites hi).2]
      have hh := room_face_delta X Y x p
      rw [hi.2.1] at hh
      exact hh.trans (add_le_add (room_pay_face ..) le_rfl)
    exact fun j _ hj => if_neg fun hu => hj
      (Fin.ext (Nat.add_left_cancel (hu.2.2.1.symm.trans hi.2.2.1)))
  push Not at he
  simp only [he,if_false,Finset.sum_const_zero]
  exact hn

def roomPrice (k : ℕ) := (Fintype.card Plane:ℝ) * (1+4*roomAllowance k)

theorem room_charge (h : roomAgree C o r d X Y) (b : ι) :
    (∑ i : Fin d, max (roomRise C o b (r+i.val) X Y) 0) ≤
      roomPrice k * ∑ x ∈ roomSites C o r d b, roomPay X Y x := by
  let A := roomSites C o r d b
  let F (i : Fin d) (x : Site N) (p : Plane) :=
    if roomHit C o b (r+i.val) x p then max (roomDelta X Y x p) 0 else 0
  have hu (i : Fin d) : max (roomRise C o b (r+i.val) X Y) 0 ≤ ∑ p, ∑ x, F i x p := by
    rw [Finset.sum_comm]
    apply max_le
    · refine Finset.sum_le_sum fun x _ => Finset.sum_le_sum fun p _ => ?_
      unfold F
      split
      · exact le_max_left ..
      exact le_rfl
    exact Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ =>
      ite_nonneg (le_max_right ..) le_rfl
  refine (Finset.sum_le_sum (s := Finset.univ) fun i _ => hu i).trans ?_
  rw [Finset.sum_comm,roomPrice,mul_assoc,← nsmul_eq_mul,← Finset.card_univ,← Finset.sum_const]
  refine Finset.sum_le_sum fun p _ => ?_
  rw [Finset.sum_comm]
  refine (Finset.sum_le_sum (fun x _ => room_hit_sum C o r d b X Y x p)).trans ?_
  rw [Finset.sum_add_distrib,← Finset.mul_sum]
  have he : ∑ x, (if step x 0 ∈ A then roomDist X Y p.val.2 (step x 0) else 0) =
      ∑ x ∈ A, roomDist X Y p.val.2 x := by
    have hx := Equiv.sum_comp (stepBijection N 0) (fun x => if x ∈ A then roomDist X Y p.val.2 x else 0)
    exact hx.trans (by rw [Finset.sum_ite_mem,Finset.univ_inter])
  rw [he,Finset.sum_ite_mem,Finset.univ_inter,add_mul,one_mul,mul_assoc]
  exact add_le_add le_rfl (mul_le_mul_of_nonneg_left
    (room_all_dist h b (lt_of_le_of_lt (Fin.zero_le _) p.property)) (by norm_num))

#print axioms room_hit_sites
#print axioms room_hit_sum
#print axioms room_charge
end
end GapChain.Thermal
