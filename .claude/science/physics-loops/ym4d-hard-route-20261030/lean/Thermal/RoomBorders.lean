import Thermal.RoomStatistic

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides}

/-- Two boundary residues in a full interval, plus the end of
the final interval when the lattice period is not divisible. -/
def roomBorder (n k : ℕ) :=
  (Finset.univ : Finset (Fin n)).filter fun a =>
    ¬(0 < a.val % (k+1) ∧ a.val % (k+1) < k ∧ a.val+1 < n)

theorem room_border_card {n k : ℕ} (h : k+1 ≤ n) :
    (k+1) * (roomBorder n k).card ≤ 5*n := by
  let s := Finset.range (n/(k+1)+1)
  let a := fun q => q*(k+1)
  let b := fun q => q*(k+1)+k
  have hs : (roomBorder n k).image Fin.val ⊆ s.image a ∪ s.image b ∪ {n-1} := by
    intro _ hx
    obtain ⟨u,hu,rfl⟩ := Finset.mem_image.mp hx
    have hh := (Finset.mem_filter.mp hu).2
    have hq : u.val/(k+1) ∈ s :=
      Finset.mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right u.isLt.le))
    have he := Nat.div_add_mod u.val (k+1)
    rw [mul_comm] at he
    have hv := Nat.mod_lt u.val (show 0 < k+1 by omega)
    by_cases ht : u.val+1 < n
    · apply Finset.mem_union_left
      by_cases hz : 0 < u.val % (k+1)
      · exact Finset.mem_union_right _ (Finset.mem_image.mpr ⟨_,hq,by unfold b; omega⟩)
      exact Finset.mem_union_left _ (Finset.mem_image.mpr ⟨_,hq,by unfold a; omega⟩)
    exact Finset.mem_union_right _ (Finset.mem_singleton.mpr (by omega))
  have ha := (Finset.card_le_card hs).trans ((Finset.card_union_le ..).trans
    (Nat.add_le_add_right ((Finset.card_union_le ..).trans
      (Nat.add_le_add Finset.card_image_le Finset.card_image_le)) _))
  rw [Finset.card_image_of_injective _ Fin.val_injective,Finset.card_singleton] at ha
  unfold s at ha
  rw [Finset.card_range] at ha
  have hl := Nat.mul_div_le n (k+1)
  exact (Nat.mul_le_mul_left _ ha).trans (by nlinarith only [hl,h])

def roomWalls (N : Sides) (k : ℕ) : Finset (StripKey N) :=
  (roomBorder (N 1) k ×ˢ Finset.univ ×ˢ Finset.univ) ∪
  (Finset.univ ×ˢ roomBorder (N 2) k ×ˢ Finset.univ) ∪
  (Finset.univ ×ˢ Finset.univ ×ˢ roomBorder (N 3) k)

theorem room_dark {k : ℕ} {x : Site N} (hx : stripKey x ∉ roomWalls N k) :
    roomRank k x ≠ 0 := by
  simp [roomWalls,stripKey,roomBorder] at hx
  rw [room_rank_pos]
  intro i hi
  fin_cases i
  · contradiction
  · exact hx.1
  · exact hx.2.1
  exact hx.2.2

#print axioms room_border_card
#print axioms room_dark
end
end GapChain.Thermal
