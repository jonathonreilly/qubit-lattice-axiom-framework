import Thermal.RoomSize
import Thermal.RoomPass

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic Wilson.Assembly ShortSteps
variable {R : Box} {β : ℝ} {t : ℕ} {k : PairFn (Slice R)}

abbrev RoomBox (t : ℕ) := sides (t+t+2) (testCube t)

def roomCost (k t d : ℕ) := 2 * roomError (StripKey (RoomBox t)) k d (roomWidth k)

def roomWitness (β : ℝ) (k t r l d : ℕ) :=
  roomDouble (roomGrid (RoomBox t) k) β (pinMid t t) r l d (roomProbe β (testCube t) t)

def roomValue (β : ℝ) (k t r l d : ℕ) :=
  roomBias β (roomWitness β k t r l d)

/-- Only one continuous bounded test of the retained data is needed. -/
theorem room_transfer (hb : 0 < β) (k : ℕ) {r l d : ℕ} (hd : 0 < d) (hg : r+d < l)
    (hs : l+d ≤ t+1) :
    let C := roomGrid (RoomBox t) k
    let o := pinMid t t
    let H := roomWitness β k t r l d
    roomTest H ∧ roomReads (fun e => e ∉ roomFree C o r d) (fun e => e ∉ roomFree C o l d) H ∧
      roomBias β (roomProbe β (testCube t) t) ≤ roomValue β k t r l d + roomCost k t d := by
  have hn : 3 ≤ 2*period t := by unfold period; omega
  have hv : (testCube t).Valid := ⟨hn,hn,hn⟩
  exact room_two hb (room_width_nn k) (spatial_period hv t)
    (room_fits k _ r hd) (room_fits k _ l hd) hg (room_probe_test ..) (room_lift_reads hs _)

theorem room_value_pass (hb : 0 < β) {k r l d : ℕ} (hn : 3 ≤ period t) (hd : 0 < d)
    (hg : r+d < l) (hs : l+d ≤ t+1) {m : ℝ} (hm : 0 < m)
    (hh : roomValue β k t r l d + roomCost k t d ≤ slack m (period t)/100) :
    passesAt β m (period t) :=
  room_pass hb hn hm ((room_transfer hb k hd hg hs).2.2.trans hh)

#print axioms room_transfer
#print axioms room_value_pass
end
end GapChain.Thermal
