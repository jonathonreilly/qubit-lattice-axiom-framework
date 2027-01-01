import Thermal.RoomWalls

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic Wilson.Assembly ShortSteps
variable {R : Box} {β : ℝ} {t : ℕ} {k : PairFn (Slice R)}

def roomPanel (k t r d : ℕ) := roomData (roomGrid (RoomBox t) k) (pinMid t t) r d

theorem room_on_walls (hb : 0 < β) (k : ℕ) {r l d : ℕ} (hd : 0 < d) (hg : r+d < l)
    (hs : l+d ≤ t+1) (U V : Config (RoomBox t)) :
    roomWitness β k t r l d (roomPanel k t r d U,roomPanel k t l d V) =
      roomWitness β k t r l d (U,V) := by
  let C := roomGrid (RoomBox t) k
  have hh := (room_transfer hb k hd hg hs).2.1
  exact (hh _ _ _ _ (room_data_matches C _ _ _ U) (room_data_matches C _ _ _ V)).trans
    (room_witness_gauge β k t r l d (roomTree C U) (roomTree C V) U V)

/-- The bias is a difference of expectations of the same continuous
test on two sparse arrays of original wall links. -/
theorem room_wall_test (hb : 0 < β) (k : ℕ) {r l d : ℕ} (hd : 0 < d) (hg : r+d < l)
    (hs : l+d ≤ t+1) :
    ∃ H : Config (RoomBox t) × Config (RoomBox t) → ℝ, roomTest H ∧
      roomValue β k t r l d =
        roomBias β (fun z => H (roomPanel k t r d z.1,roomPanel k t l d z.2)) := by
  refine ⟨_,(room_transfer hb k hd hg hs).1,?_⟩
  unfold roomValue
  exact congrArg (roomBias β) (funext fun z => (room_on_walls hb k hd hg hs z.1 z.2).symm)

#print axioms room_on_walls
#print axioms room_wall_test
end
end GapChain.Thermal
