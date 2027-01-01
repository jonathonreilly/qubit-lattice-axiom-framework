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

def roomGrid (N : Sides) (k : ℕ) : Rooms N (StripKey N) k where
  key := roomKey k
  rank := roomRank k
  bound := by intro x; unfold roomRank; split <;> omega
  time x := room_key_step k x 0 fun h => (h rfl).elim
  inside x i h := room_key_step k x i fun hi => ((room_rank_pos.mp h) i hi).1.ne'
  ahead x h := by
    have ha := room_rank_pos.mp h
    obtain ⟨_,hs,hn⟩ := ha 1 (by decide)
    have he : (step x 1 1).val % (k+1) = (x 1).val % (k+1)+1 := by
      simp only [step,if_true,Stage4.finRotate_val_if,if_pos hn]
      rw [← Nat.mod_add_mod (x 1).val (k+1) 1,Nat.mod_eq_of_lt (by omega : (x 1).val % (k+1)+1 < k+1)]
    refine ⟨room_key_step k x 1 (fun _ => by omega),?_⟩
    unfold roomRank
    rw [if_pos ha,he]
    split <;> omega

#print axioms room_rank_pos
#print axioms room_rem_step
#print axioms room_key_step
end
end GapChain.Thermal
