import Thermal.RoomBound
import Thermal.RibbonFaces

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} {k r d : ℕ} {o : Fin (N 0)}

/-- Sites with rank zero are walls. Inside a block the rank decreases
on the way to the wall along direction 1. -/
structure Rooms (N : Sides) (ι : Type) (k : ℕ) where
  key : Site N → ι
  rank : Site N → ℕ
  bound : ∀ x, rank x ≤ k
  time : ∀ x, key (step x 0) = key x
  inside : ∀ x j, rank (step x j) ≠ 0 → key (step x j) = key x
  ahead : ∀ x, rank x ≠ 0 → key (step x 1) = key x ∧ rank (step x 1) < rank x

variable (C : Rooms N ι k)

def roomFree (o : Fin (N 0)) (r d : ℕ) : Finset (Link N) :=
  Finset.univ.filter fun e => ribbonHeight o e.1 < r ∨ r+d < ribbonHeight o e.1 ∨
    (C.rank e.1 ≠ 0 ∧ e.2 ≠ 1)

def roomCut (o : Fin (N 0)) (r : ℕ) (p : ι → Fin d) : Finset (Link N) :=
  Finset.univ.filter fun e => ribbonHeight o e.1 ≤ r + (p (C.key e.1)).val

def roomAgree (o : Fin (N 0)) (r d : ℕ) (X Y : Config N) :=
  ∀ e, e ∉ roomFree C o r d → X e = Y e

theorem room_agree_fill (o : Fin (N 0)) (r d : ℕ) (U X Y : Config N) :
    roomAgree C o r d (roomFill (roomFree C o r d) U X) (roomFill (roomFree C o r d) U Y) :=
  fun _ he => by simp [roomFill,he]

theorem room_agree_symm {X Y : Config N} (h : roomAgree C o r d X Y) :
    roomAgree C o r d Y X := fun e he => (h e he).symm

theorem room_cut_apply (o : Fin (N 0)) (r : ℕ) (p : ι → Fin d) (X Y : Config N) (e : Link N) :
    roomFill (roomCut C o r p) X Y e =
      if ribbonHeight o e.1 ≤ r + (p (C.key e.1)).val then Y e else X e := by
  simp [roomFill,roomCut]

theorem room_corner {X Y : Config N} (h : roomAgree C o r d X Y)
    (p : ι → Fin d) (x : Site N) (i j : Dir) :
    roomFill (roomCut C o r p) X Y (step x i,j) =
      if ribbonHeight o (step x i) ≤ r + (p (C.key x)).val then Y (step x i,j)
      else X (step x i,j) := by
  rw [room_cut_apply]
  dsimp only
  by_cases he : C.key (step x i) = C.key x
  · rw [he]
  by_cases hl : ribbonHeight o (step x i) < r
  · rw [if_pos (by omega),if_pos (by omega)]
  by_cases hh : r+d < ribbonHeight o (step x i)
  · rw [if_neg (by omega),if_neg (by omega)]
  have hz := not_not.mp (mt (C.inside x i) he)
  rw [h (step x i,j) (by simp [roomFree,hl,hh,hz])]
  simp

theorem room_recut (E S : Finset (Link N)) (U X Y : Config N) :
    roomFill E U (roomFill S X Y) = roomFill S (roomFill E U X) (roomFill E U Y) := by
  funext e
  simp only [roomFill]
  split <;> split <;> rfl

#print axioms room_agree_fill
#print axioms room_agree_symm
#print axioms room_cut_apply
#print axioms room_corner
#print axioms room_recut
end
end GapChain.Thermal
