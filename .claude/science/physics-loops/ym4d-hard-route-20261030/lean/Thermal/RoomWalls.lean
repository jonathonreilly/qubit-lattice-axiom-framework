import Thermal.RoomEndpoints

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} {k r d : ℕ} {o : Fin (N 0)}
variable {C : Rooms N ι k} {X Y : Config N}

/-- Follow the positive axial direction up to the wall. -/
def roomTree (C : Rooms N ι k) (U : Config N) (x : Site N) : SU2 :=
  if _h : C.rank x = 0 then 1 else roomTree C U (step x 1) * (U (x,1))⁻¹
termination_by C.rank x
decreasing_by exact (C.ahead x _h).2

theorem room_tree_link (C : Rooms N ι k) (X : Config N) (x : Site N) (h : C.rank x ≠ 0) :
    siteGauge (roomTree C X) X (x,1) = 1 := by
  unfold siteGauge
  dsimp only
  rw [roomTree,dif_neg h]
  group

theorem room_tree_cont (C : Rooms N ι k) (x : Site N) :
    Continuous (fun X => roomTree C X x) := by
  suffices ∀ n : ℕ, ∀ y, C.rank y ≤ n → Continuous (fun X => roomTree C X y) from
    this k x (C.bound x)
  intro n
  induction n with
  | zero =>
    intro y hy
    have hz : C.rank y = 0 := by omega
    simp only [show ∀ X, roomTree C X y = 1 from fun X => by rw [roomTree,dif_pos hz]]
    exact continuous_const
  | succ n ih =>
    intro y hy
    by_cases hz : C.rank y = 0
    · simp only [show ∀ X, roomTree C X y = 1 from fun X => by rw [roomTree,dif_pos hz]]
      exact continuous_const
    simp only [show ∀ X, roomTree C X y = roomTree C X (step y 1) * (X (y,1))⁻¹ from
      fun X => by rw [roomTree,dif_neg hz]]
    exact (ih (step y 1) (Nat.le_of_lt_succ ((C.ahead _ hz).2.trans_le hy))).mul
      (continuous_apply _).inv

def roomWall (C : Rooms N ι k) (o : Fin (N 0)) (r d : ℕ) (e : Link N) :=
  r ≤ ribbonHeight o e.1 ∧ ribbonHeight o e.1 ≤ r+d ∧ C.rank e.1 = 0 ∧ C.rank (step e.1 e.2) = 0

def roomData (C : Rooms N ι k) (o : Fin (N 0)) (r d : ℕ) (X : Config N) : Config N := by
  classical
  exact fun e => if roomWall C o r d e then X e else 1

theorem room_data_cont (C : Rooms N ι k) (o : Fin (N 0)) (r d : ℕ) :
    Continuous (roomData C o r d) := by
  refine continuous_pi fun e => ?_
  unfold roomData
  split
  · exact continuous_apply _
  exact continuous_const

theorem room_data_matches (C : Rooms N ι k) (o : Fin (N 0)) (r d : ℕ) (X : Config N)
    (e : Link N) (he : e ∉ roomFree C o r d) :
    roomData C o r d X e = siteGauge (roomTree C X) X e := by
  obtain ⟨ha,hb,hc⟩ := room_outside he
  have hz : C.rank e.1 = 0 → C.rank (step e.1 e.2) = 0 := by
    intro hs
    by_contra hn
    exact he (Finset.mem_filter.mpr ⟨Finset.mem_univ _,Or.inr (Or.inr (Or.inr ⟨hs,hn⟩))⟩)
  unfold roomData
  split
  · rename_i h
    have hu : roomTree C X e.1 = 1 := by rw [roomTree,dif_pos h.2.2.1]
    have hv : roomTree C X (step e.1 e.2) = 1 := by rw [roomTree,dif_pos h.2.2.2]
    simp only [siteGauge,hu,hv,inv_one,one_mul,mul_one]
  rename_i h
  have hn : C.rank e.1 ≠ 0 := fun hs => h ⟨ha,hb,hs,hz hs⟩
  obtain ⟨x,j⟩ := e
  have hj : j = 1 := hc.resolve_left hn
  subst j
  exact (room_tree_link C X x hn).symm

#print axioms room_tree_link
#print axioms room_tree_cont
#print axioms room_data_cont
#print axioms room_data_matches
end
end GapChain.Thermal
