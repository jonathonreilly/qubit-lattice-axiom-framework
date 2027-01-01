import Thermal.RoomTail

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} {k r d : ℕ} {o : Fin (N 0)}
variable {C : Rooms N ι k} {X Y : Config N}
variable [DecidableEq ι]

theorem room_complement (E : Finset (Link N)) (z : Config N × Config N) :
    roomSwap Eᶜ z = (roomSwap E z).swap := by
  ext1 <;> funext e <;> simp [roomSwap,roomFill,ite_not]

theorem room_jumps_back (C : Rooms N ι k) (β : ℝ) (o : Fin (N 0)) (r d : ℕ)
    (U : Config N) (z : Config N × Config N) (b : ι) (i : Fin d) :
    roomJumps C β o r d U z.swap b i = roomJumps C β o r d U z b i := by
  have hh (V W : Config N) (x : Site N) (p : Plane) :
      roomDelta V W x p = roomDelta W V x p := by unfold roomDelta; ring
  have hr (V W : Config N) : roomRise C o b (r+i.val) V W = roomRise C o b (r+i.val) W V := by
    unfold roomRise
    refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun p _ => ?_
    split
    · exact hh V W x p
    rfl
  exact congrArg (β * ·) (hr (roomFill (roomFree C o r d) U z.2)
    (roomFill (roomFree C o r d) U z.1))

variable [Fintype ι]

theorem room_switch_far (C : Rooms N ι k) (β : ℝ) (o : Fin (N 0)) (r : ℕ) (U : Config N)
    {H : Config N × Config N → ℝ}
    (hr : roomReads (fun e => r+d ≤ ribbonHeight o e.1) (fun e => ribbonHeight o e.1 ≤ r) H)
    (f : ι → Fin d) (z : Config N × Config N) :
    roomDiff β (roomFree C o r d) H U (roomSwap (roomCut C o r f)ᶜ z) =
      -(roomDiff β (roomFree C o r d) H U z *
        Real.exp (-(∑ b, roomJumps C β o r d U z b (f b)))) := by
  let X := roomFill (roomFree C o r d) U z.1
  let Y := roomFill (roomFree C o r d) U z.2
  let A := roomFill (roomCut C o r f) X Y
  let B := roomFill (roomCut C o r f) Y X
  have ha (e : Link N) (he : r+d ≤ ribbonHeight o e.1) : B e = Y e := by
    unfold B
    rw [room_cut_apply,if_neg (by omega)]
  have hb (e : Link N) (he : r+d ≤ ribbonHeight o e.1) : A e = X e := by
    unfold A
    rw [room_cut_apply,if_neg (by omega)]
  have hc (e : Link N) (he : ribbonHeight o e.1 ≤ r) : B e = X e := by
    unfold B
    rw [room_cut_apply,if_pos (by omega)]
  have hd : density β A * density β B = density β X * density β Y *
      Real.exp (-(∑ b, roomJumps C β o r d U z b (f b))) := by
    have he : (∑ b, roomJumps C β o r d U z b (f b)) =
        β * (action A + action B - (action X + action Y)) := by
      rw [show action A + action B - (action X + action Y) = _ from
        room_action (room_agree_fill C o r d U z.1 z.2) f,Finset.mul_sum]
      rfl
    rw [he]
    simp only [density,← Real.exp_add]
    ring_nf
  rw [room_complement]
  simp only [Prod.swap_prod_mk,roomDiff,roomSwap,room_recut (roomFree C o r d) (roomCut C o r f)]
  change density β B * density β A * (H (B,B) - H (A,B)) =
    -(density β X * density β Y * (H (X,X) - H (Y,X)) * _)
  rw [hr _ _ _ _ ha hc,hr _ _ _ _ hb hc,mul_comm (density β B),hd]
  ring

theorem room_switch_either (C : Rooms N ι k) (β : ℝ) (o : Fin (N 0)) (r : ℕ) (U : Config N)
    {H : Config N × Config N → ℝ}
    (hr : roomReads (fun e => ribbonHeight o e.1 ≤ r) (fun e => r+d ≤ ribbonHeight o e.1) H ∨
      roomReads (fun e => r+d ≤ ribbonHeight o e.1) (fun e => ribbonHeight o e.1 ≤ r) H) :
    let D := roomJumps C β o r d U
    let G := roomDiff β (roomFree C o r d) H U
    ∃ S : (ι → Fin d) → Finset (Link N),
      (∀ f z, G (roomSwap (S f) z) = -(G z * Real.exp (-(∑ b, D z b (f b))))) ∧
      (∀ f z b i, D (roomSwap (S f) z) b i = if i = f b then -D z b i else D z b i) := by
  dsimp only
  rcases hr with h|h
  · exact ⟨roomCut C o r,room_switch C β o r U h,room_jumps_flip C β o r U⟩
  refine ⟨fun f => (roomCut C o r f)ᶜ,room_switch_far C β o r U h,?_⟩
  intro f z b i
  rw [room_complement,room_jumps_back,room_jumps_flip]

#print axioms room_complement
#print axioms room_jumps_back
#print axioms room_switch_far
#print axioms room_switch_either
end
end GapChain.Thermal
