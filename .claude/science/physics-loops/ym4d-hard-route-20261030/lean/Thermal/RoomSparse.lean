import Thermal.RoomBorders

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides}

theorem room_sparse (N : Sides) {k : ℕ} (h : ∀ i : Dir, i ≠ 0 → k+1 ≤ N i) :
    (k+1) * (roomWalls N k).card ≤ 15 * Fintype.card (StripKey N) := by
  unfold roomWalls
  refine (Nat.mul_le_mul_left _ ((Finset.card_union_le ..).trans
    (Nat.add_le_add_right (Finset.card_union_le ..) _))).trans ?_
  simp only [Finset.card_product,Finset.card_univ,Fintype.card_fin,StripKey,Fintype.card_prod]
  have ha := Nat.mul_le_mul_right (N 2 * N 3) (room_border_card (h 1 (by decide)))
  have hb := Nat.mul_le_mul_right (N 1 * N 3) (room_border_card (h 2 (by decide)))
  have hc := Nat.mul_le_mul_right (N 1 * N 2) (room_border_card (h 3 (by decide)))
  linarith only [ha,hb,hc]

theorem room_data_support (N : Sides) (k : ℕ) (o : Fin (N 0)) (r d : ℕ)
    (U : Config N) (e : Link N) (he : roomData (roomGrid N k) o r d U e ≠ 1) :
    stripKey e.1 ∈ roomWalls N k ∧ r ≤ ribbonHeight o e.1 ∧ ribbonHeight o e.1 ≤ r+d := by
  unfold roomData at he
  split at he
  · rename_i h
    exact ⟨Classical.byContradiction fun hn => room_dark hn h.2.2.1,h.1,h.2.1⟩
  exact (he rfl).elim

/-- Both endpoints are wall sites. Values are original link
variables with no dependence on any omitted link. -/
theorem room_data_raw (N : Sides) (k : ℕ) (o : Fin (N 0)) (r d : ℕ)
    (U : Config N) (e : Link N) (he : roomData (roomGrid N k) o r d U e ≠ 1) :
    roomData (roomGrid N k) o r d U e = U e ∧ stripKey e.1 ∈ roomWalls N k ∧
      stripKey (step e.1 e.2) ∈ roomWalls N k ∧ r ≤ ribbonHeight o e.1 ∧ ribbonHeight o e.1 ≤ r+d := by
  unfold roomData at he ⊢
  split
  · rename_i h
    exact ⟨rfl,Classical.byContradiction fun hn => room_dark hn h.2.2.1,
      Classical.byContradiction fun hn => room_dark hn h.2.2.2,h.1,h.2.1⟩
  rename_i h
  exact (he (if_neg h)).elim

#print axioms room_data_raw
#print axioms room_sparse
#print axioms room_data_support
end
end GapChain.Thermal
