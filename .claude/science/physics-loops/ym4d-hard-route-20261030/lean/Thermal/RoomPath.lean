import Thermal.RoomSwitch
import Thermal.RibbonAnchor

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} {k r d : ℕ} {o : Fin (N 0)}
variable {C : Rooms N ι k} {X Y : Config N}

def roomDist (X Y : Config N) (j : Dir) (x : Site N) := loss (X (x,j)) (Y (x,j))

theorem room_dist_nn (X Y : Config N) (j : Dir) (x : Site N) : 0 ≤ roomDist X Y j x :=
  sub_nonneg.mpr (halfTrace_le_one _)

theorem room_face_nn (X : Config N) (x : Site N) (p : Plane) : 0 ≤ ribbonFace X x p :=
  sub_nonneg.mpr (halfTrace_le_one _)

theorem room_left (a b c : SU2) : loss (a*b) (a*c) = loss b c := by
  rw [loss,mul_inv_rev,← mul_assoc,mul_assoc a b,halfTrace_conjugate]
  rfl

theorem room_face_delta (X Y : Config N) (x : Site N) (p : Plane) :
    roomDelta X Y x p ≤ ribbonFace X x p + ribbonFace Y x p +
      4 * roomDist X Y p.val.2 (step x p.val.1) := by
  have h (U V : Config N) : roomFace U V x p ≤
      2 * (roomDist V U p.val.2 (step x p.val.1) + roomFace U U x p) := by
    unfold roomFace roomDist
    have ht := loss_path 1 (U (x,p.val.1) * V (step x p.val.1,p.val.2))
      (U (x,p.val.1) * U (step x p.val.1,p.val.2))
      (U (x,p.val.2) * U (step x p.val.2,p.val.1))
    rw [room_left] at ht
    linarith only [ht]
  have he := h X Y
  rw [show roomDist Y X p.val.2 (step x p.val.1) =
    roomDist X Y p.val.2 (step x p.val.1) from loss_swap ..] at he
  rw [roomDelta,← room_face_self,← room_face_self Y]
  linarith only [he,h Y X]

theorem room_detour (t : ℝ) (ht : 0 ≤ t) (x : Site N) {j : Dir} (hj : 1 < j)
    (hx : X (x,1) = Y (x,1)) (hy : X (step x j,1) = Y (step x j,1)) :
    t * roomDist X Y j x ≤ (t+1) * roomDist X Y j (step x 1) +
      2*t*(t+1)*(ribbonFace X x ⟨(1,j),hj⟩ + ribbonFace Y x ⟨(1,j),hj⟩) := by
  let a := X (x,1) * X (step x 1,j)
  let b := X (x,j) * X (step x j,1)
  let c := Y (x,1) * Y (step x 1,j)
  let e := Y (x,j) * Y (step x j,1)
  have hab : loss a b = ribbonFace X x ⟨(1,j),hj⟩ := room_face_self X x ⟨(1,j),hj⟩
  have hce : loss c e = ribbonFace Y x ⟨(1,j),hj⟩ := room_face_self Y x ⟨(1,j),hj⟩
  have hac : loss a c = roomDist X Y j (step x 1) := by
    unfold a c
    rw [hx,room_left]
    rfl
  have hbe : loss b e = roomDist X Y j x := by simp [b,e,hy,loss,roomDist,mul_assoc]
  have hb := loss_path (2*t+1) e a b
  have hd := loss_path (2*t) a c e
  rw [loss_swap e b,loss_swap e a,hab,hbe] at hb
  rw [hce,hac] at hd
  apply le_of_mul_le_mul_left _ (show 0 < 2*t+1 by positivity)
  linarith only [mul_le_mul_of_nonneg_left hb ht,mul_le_mul_of_nonneg_left hd
    (show 0 ≤ t+1 by positivity)]

#print axioms room_dist_nn
#print axioms room_face_nn
#print axioms room_left
#print axioms room_face_delta
#print axioms room_detour
end
end GapChain.Thermal
