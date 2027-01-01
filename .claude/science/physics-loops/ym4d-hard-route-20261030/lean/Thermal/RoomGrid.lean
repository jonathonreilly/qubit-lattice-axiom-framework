import Thermal.RoomTwo
import Thermal.StripColumn

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides}

def roomBase (k : ℕ) {n : ℕ} (u : Fin n) : Fin n :=
  ⟨u.val - u.val % (k+1), (Nat.sub_le ..).trans_lt u.isLt⟩

def roomKey (k : ℕ) (x : Site N) : StripKey N :=
  (roomBase k (x 1),roomBase k (x 2),roomBase k (x 3))

abbrev roomOpen (k : ℕ) (x : Site N) :=
  ∀ i : Dir, i ≠ 0 → 0 < (x i).val % (k+1) ∧ (x i).val % (k+1) < k ∧ (x i).val+1 < N i

def roomRank (k : ℕ) (x : Site N) :=
  if roomOpen k x then k - (x 1).val % (k+1) else 0

theorem room_rank_pos {k : ℕ} {x : Site N} :
    roomRank k x ≠ 0 ↔ roomOpen k x := by
  unfold roomRank
  split
  · rename_i h
    exact iff_of_true (Nat.sub_pos_of_lt (h 1 (by decide)).2.1).ne' h
  simp_all

theorem room_rem_step (k : ℕ) (x : Site N) (i : Dir) :
    ((step x i i).val = (x i).val + 1 ∧
      (step x i i).val % (k+1) = (x i).val % (k+1) + 1) ∨
    (step x i i).val % (k+1) = 0 := by
  simp only [step,if_true,Stage4.finRotate_val_if]
  split
  · rw [← Nat.mod_add_mod (x i).val (k+1) 1]
    have hl := Nat.mod_lt (x i).val (show 0 < k+1 by omega)
    by_cases h : (x i).val % (k+1) + 1 < k+1
    · exact Or.inl ⟨rfl,Nat.mod_eq_of_lt h⟩
    right
    rw [show (x i).val % (k+1)+1 = k+1 by omega,Nat.mod_self]
  simp

theorem room_key_step (k : ℕ) (x : Site N) (i : Dir)
    (h : i ≠ 0 → (step x i i).val % (k+1) ≠ 0) :
    roomKey k (step x i) = roomKey k x := by
  have he (j : Dir) (hj : j ≠ 0) : roomBase k (step x i j) = roomBase k (x j) := by
    by_cases ha : j = i
    · subst j
      obtain ⟨hl,hr⟩ := (room_rem_step k x i).resolve_right (h hj)
      apply Fin.ext
      simp only [roomBase]
      rw [hr,hl,Nat.add_sub_add_right]
    simp [step,ha]
  exact Prod.ext (he 1 (by decide)) (Prod.ext (he 2 (by decide)) (he 3 (by decide)))

def roomLive (k : ℕ) (x : Site N) (i : Dir) :=
  0 < (x i).val % (k+1) ∧ (x i).val % (k+1) < k ∧ (x i).val+1 < N i

def roomSteps (k : ℕ) (x : Site N) (i : Dir) :=
  k - (x i).val % (k+1)

theorem room_live_other {x : Site N} {k : ℕ} {i j : Dir} (hi : i ≠ j) :
    roomLive k (step x j) i ↔ roomLive k x i := by simp [roomLive,step,hi]

theorem room_live_active {x : Site N} {k : ℕ} {i j : Dir}
    (h : roomActive (roomRank k) x j) (hi : i ≠ 0) (hne : i ≠ j) :
    roomLive k x i := by
  rcases h with h|h
  · exact room_rank_pos.mp h.1 i hi
  exact (room_live_other hne).mp (room_rank_pos.mp h.2 i hi)

theorem room_live_fixed {x : Site N} {k : ℕ} {i : Dir} (hi : roomLive k x i)
    (hz : roomRank k x = 0) : ¬ roomActive (roomRank k) x i := by
  intro h
  refine (room_rank_pos.mpr ?_) hz
  intro j hj
  by_cases he : j = i
  · subst j; exact hi
  exact room_live_active h hj he

theorem room_walk {k : ℕ} {x : Site N} {i : Dir} (h : roomLive k x i) :
    roomKey k (step x i) = roomKey k x ∧ roomSteps k (step x i) i < roomSteps k x i := by
  obtain ⟨_,hs,hn⟩ := h
  have he : (step x i i).val % (k+1) = (x i).val % (k+1)+1 := by
    simp only [step,if_true,Stage4.finRotate_val_if,if_pos hn]
    rw [← Nat.mod_add_mod (x i).val (k+1) 1,Nat.mod_eq_of_lt (by omega : (x i).val % (k+1)+1 < k+1)]
  exact ⟨room_key_step k x i (fun _ => by omega),by unfold roomSteps; omega⟩

def roomGrid (N : Sides) (k : ℕ) : Rooms N (StripKey N) k where
  key := roomKey k
  rank := roomRank k
  bound := by intro x; unfold roomRank; split <;> omega
  time x := room_key_step k x 0 fun h => (h rfl).elim
  ahead x h := by
    have ha := room_rank_pos.mp h
    obtain ⟨he,hd⟩ := room_walk (i := 1) (show roomLive k x 1 from ha 1 (by decide))
    refine ⟨he,?_⟩
    unfold roomSteps at hd
    unfold roomRank
    rw [if_pos ha]
    split <;> omega
  corner x i j hij h := room_key_step k x i (fun hi =>
    (room_live_active h hi hij).1.ne')
  depth := roomSteps k
  small := by intro x i; unfold roomSteps; omega
  across x j hj h := by
    have ha := room_live_active h (i := 1) (by decide) hj.ne
    obtain ⟨he,hd⟩ := room_walk ha
    refine ⟨he,hd,?_,?_⟩
    · by_cases hz : roomRank k x = 0
      · exact room_live_fixed ha hz
      simp [roomActive,hz]
    by_cases hz : roomRank k (step x j) = 0
    · exact room_live_fixed ((room_live_other hj.ne).mpr ha) hz
    simp [roomActive,hz]
  along x h := by
    have ha := room_live_active h (i := 2) (by decide) (by decide)
    obtain ⟨he,hd⟩ := room_walk ha
    have hp := h.resolve_left (fun hn => hn.2 rfl)
    exact ⟨he,hd,room_key_step k x 1 (fun hi => (room_rank_pos.mp hp.2 1 hi).1.ne'),
      room_live_fixed ha hp.1⟩

#print axioms room_live_other
#print axioms room_live_active
#print axioms room_live_fixed
#print axioms room_walk
#print axioms room_rank_pos
#print axioms room_rem_step
#print axioms room_key_step
end
end GapChain.Thermal
