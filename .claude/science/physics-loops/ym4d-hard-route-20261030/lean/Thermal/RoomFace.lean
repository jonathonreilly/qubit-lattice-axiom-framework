import Thermal.RoomCut

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} {k r d : ℕ} {o : Fin (N 0)}
variable {C : Rooms N ι k} {X Y : Config N}

/-- Take only the shifted j-link from the other copy. -/
def roomFace (X Y : Config N) (x : Site N) (p : Plane) :=
  loss (X (x,p.val.1) * Y (step x p.val.1,p.val.2))
    (X (x,p.val.2) * X (step x p.val.2,p.val.1))

def roomDelta (X Y : Config N) (x : Site N) (p : Plane) :=
  roomFace X Y x p + roomFace Y X x p - (roomFace X X x p + roomFace Y Y x p)

theorem room_face_self (X : Config N) (x : Site N) (p : Plane) :
    roomFace X X x p = ribbonFace X x p := by
  simp [roomFace,ribbonFace,loss,transport,mul_assoc]

theorem room_face_switch (h : roomAgree C o r d X Y)
    (f : ι → Fin d) (x : Site N) (p : Plane) :
    let V := roomFill (roomCut C o r f) X Y
    let W := roomFill (roomCut C o r f) Y X
    let t := r + (f (C.key x)).val
    let hit := p.val.1 = 0 ∧ ribbonCross o t x
    (ribbonFace V x p + ribbonFace W x p - (ribbonFace X x p + ribbonFace Y x p) =
      if hit then roomDelta X Y x p else 0) ∧
     roomDelta V W x p = if hit then -roomDelta X Y x p else roomDelta X Y x p := by
  obtain ⟨⟨a,b⟩,hab⟩ := p
  change a < b at hab
  have hb : b ≠ 0 := ne_of_gt (lt_of_le_of_lt (Fin.zero_le a) hab)
  have hc := room_agree_symm C h
  dsimp only
  simp only [← room_face_self,roomDelta,roomFace,room_corner C h f x a b hab.ne,
    room_corner C h f x b a hab.ne',room_corner C hc f x a b hab.ne,
    room_corner C hc f x b a hab.ne',
    room_cut_apply,ribbon_height_space o x b hb]
  by_cases ha : a = 0
  · subst a
    simp only [true_and,ribbon_cut_iff,ribbon_cut_mem]
    by_cases h1 : ribbonHeight o x ≤ r + (f (C.key x)).val <;>
      by_cases h2 : ribbonHeight o (step x 0) ≤ r + (f (C.key x)).val <;>
      simp [h1,h2] <;> (try constructor) <;> ring
  simp only [ha,false_and,if_false,ribbon_height_space o x a ha]
  split <;> constructor <;> ring

variable [DecidableEq ι]

abbrev roomHit (C : Rooms N ι k) (o : Fin (N 0)) (b : ι) (t : ℕ) (x : Site N) (p : Plane) :=
  C.key x = b ∧ p.val.1 = 0 ∧ ribbonCross o t x

def roomRise (C : Rooms N ι k) (o : Fin (N 0)) (b : ι) (t : ℕ) (X Y : Config N) :=
  ∑ x, ∑ p, if roomHit C o b t x p then roomDelta X Y x p else 0

theorem room_rise_cont (C : Rooms N ι k) (o : Fin (N 0)) (b : ι) (t : ℕ) :
    Continuous (fun z : Config N × Config N => roomRise C o b t z.1 z.2) := by
  refine continuous_finsetSum _ fun x _ => continuous_finsetSum _ fun p _ => ?_
  split
  · unfold roomDelta roomFace loss
    have := continuous_halfTrace
    fun_prop
  exact continuous_const

#print axioms room_face_self
#print axioms room_face_switch
#print axioms room_rise_cont
end
end GapChain.Thermal
