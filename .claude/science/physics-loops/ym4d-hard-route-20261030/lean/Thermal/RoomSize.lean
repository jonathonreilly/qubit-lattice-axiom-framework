import Thermal.RoomGrid

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides}

def roomAxis {n : ℕ} (b : Fin n) (k : ℕ) : Finset (Fin n) :=
  Finset.univ.filter fun u => roomBase k u = b

theorem room_axis_card {n : ℕ} (b : Fin n) (k : ℕ) : (roomAxis b k).card ≤ k+1 := by
  have hi : Set.InjOn (fun x : Fin n => x.val % (k+1)) (roomAxis b k : Set (Fin n)) := by
    intro x hx y hy he
    have ha := congrArg Fin.val ((Finset.mem_filter.mp hx).2.trans (Finset.mem_filter.mp hy).2.symm)
    have hl := Nat.mod_le x.val (k+1)
    have hr := Nat.mod_le y.val (k+1)
    simp only [roomBase] at ha
    exact Fin.ext (by dsimp at he; omega)
  rw [← Finset.card_image_of_injOn hi]
  conv_rhs => rw [← Finset.card_range (k+1)]
  refine Finset.card_le_card fun _ hh => ?_
  obtain ⟨x,_,rfl⟩ := Finset.mem_image.mp hh
  exact Finset.mem_range.mpr (Nat.mod_lt _ (Nat.succ_pos k))

def roomWidth (k : ℕ) : ℝ := 4 * (k+1)^3 * Fintype.card Plane

theorem room_width_nn (k : ℕ) : 0 ≤ roomWidth k := by unfold roomWidth; positivity

theorem room_fits (k : ℕ) (o : Fin (N 0)) (r : ℕ) {d : ℕ} (hd : 0 < d) :
    roomFits (roomGrid N k) o r d (roomWidth k) := by
  intro b
  let B := roomAxis b.1 k ×ˢ roomAxis b.2.1 k ×ˢ roomAxis b.2.2 k
  have hb : B.card ≤ (k+1)^3 := by
    simp only [B,Finset.card_product,pow_succ,pow_zero,one_mul,mul_assoc]
    exact Nat.mul_le_mul (room_axis_card ..) (Nat.mul_le_mul (room_axis_card ..) (room_axis_card ..))
  have hs : roomSites (roomGrid N k) o r d b ⊆
      B.biUnion (fun c => collar o r d (stripColumn c)) := by
    intro x hx
    obtain ⟨he,ha⟩ := room_sites.mp hx
    change roomKey k x = b at he
    refine Finset.mem_biUnion.mpr ⟨stripKey x,?_,
      (collar_mem _).mpr ⟨(strip_column_mem ..).mpr rfl,ha⟩⟩
    simp [B,← he,roomKey,stripKey,roomAxis]
  have hu := (Finset.card_le_card hs).trans (Finset.card_biUnion_le.trans
    (Finset.sum_le_sum (fun c _ => strip_column_size o r d c)))
  rw [Finset.sum_const,smul_eq_mul] at hu
  have hm := hu.trans (Nat.mul_le_mul hb (show 2*(d+1) ≤ d*4 by omega))
  rw [roomPatch,Finset.card_product,Finset.card_univ]
  unfold roomWidth
  push_cast
  have hl : ((roomSites (roomGrid N k) o r d b).card : ℝ) ≤ (k+1:ℝ)^3 * (d*4) := by
    exact_mod_cast hm
  exact (mul_le_mul_of_nonneg_right hl (Nat.cast_nonneg _)).trans_eq (by ring)

#print axioms room_axis_card
#print axioms room_width_nn
#print axioms room_fits
end
end GapChain.Thermal
