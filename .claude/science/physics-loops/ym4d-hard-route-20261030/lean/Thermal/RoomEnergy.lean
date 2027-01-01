import Thermal.RoomPath

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} {k r d : ℕ} {o : Fin (N 0)}
variable {C : Rooms N ι k} {X Y : Config N}

def roomPay (X Y : Config N) (x : Site N) :=
  ∑ p, (ribbonFace X x p + ribbonFace Y x p)

theorem room_pay_nn (X Y : Config N) (x : Site N) : 0 ≤ roomPay X Y x :=
  Finset.sum_nonneg fun _ _ => add_nonneg (room_face_nn ..) (room_face_nn ..)

theorem room_pay_face (X Y : Config N) (x : Site N) (p : Plane) :
    ribbonFace X x p + ribbonFace Y x p ≤ roomPay X Y x :=
  Finset.single_le_sum (f := fun p => ribbonFace X x p + ribbonFace Y x p)
    (fun _ _ => add_nonneg (room_face_nn ..) (room_face_nn ..)) (Finset.mem_univ _)

theorem room_pay_sum (X Y : Config N) (s : Finset (Site N)) :
    ∑ x ∈ s, roomPay X Y x =
      totalLoss (s ×ˢ Finset.univ) X + totalLoss (s ×ˢ Finset.univ) Y := by
  simp only [totalLoss,Finset.sum_product,roomPay,Finset.sum_add_distrib,ribbonFace]

variable [DecidableEq ι]

def roomSites (C : Rooms N ι k) (o : Fin (N 0)) (r d : ℕ) (b : ι) : Finset (Site N) :=
  Finset.univ.filter fun x => C.key x = b ∧ r ≤ ribbonHeight o x ∧ ribbonHeight o x ≤ r+d

theorem room_sites {b : ι} {x : Site N} : x ∈ roomSites C o r d b ↔
    C.key x = b ∧ r ≤ ribbonHeight o x ∧ ribbonHeight o x ≤ r+d := by simp [roomSites]

omit [DecidableEq ι] in
theorem room_axial (h : roomAgree C o r d X Y) {x : Site N}
    (hx : r ≤ ribbonHeight o x) (hy : ribbonHeight o x ≤ r+d) :
    X (x,1) = Y (x,1) := h _ (by simp [roomFree,not_lt.mpr hx,not_lt.mpr hy])

omit [DecidableEq ι] in
theorem room_zero (h : roomAgree C o r d X Y) {x : Site N}
    (hx : r ≤ ribbonHeight o x) (hy : ribbonHeight o x ≤ r+d)
    {j : Dir} (hz : C.rank x = 0 ∨ j = 1) :
    roomDist X Y j x = 0 := by
  have he : X (x,j) = Y (x,j) :=
    h _ (by rcases hz with hh|hh <;> simp [roomFree,not_lt.mpr hx,not_lt.mpr hy,hh])
  simp [roomDist,loss,he,show halfTrace 1 = 1 by simpa using align_self 1]

theorem room_next (h : roomAgree C o r d X Y) {x : Site N} {b : ι}
    (hx : x ∈ roomSites C o r d b) {j : Dir} (hj : 1 < j) {t : ℝ} (ht : 0 ≤ t) :
    t * roomDist X Y j x ≤ (t+1) * roomDist X Y j (step x 1) + 2*t*(t+1)*roomPay X Y x := by
  obtain ⟨_,ha,hb⟩ := room_sites.mp hx
  have hs := ribbon_height_space o x j (ne_of_gt (lt_trans (by decide : (0:Dir)<1) hj))
  refine (room_detour t ht x hj (room_axial h ha hb)
    (room_axial h (hs.symm ▸ ha) (hs.symm ▸ hb))).trans ?_
  exact add_le_add le_rfl (mul_le_mul_of_nonneg_left (room_pay_face ..) (by positivity))

#print axioms room_pay_nn
#print axioms room_pay_face
#print axioms room_pay_sum
#print axioms room_sites
#print axioms room_axial
#print axioms room_zero
#print axioms room_next
end
end GapChain.Thermal
