import Thermal.RoomMove

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} {k r d : ℕ} {o : Fin (N 0)}
variable {C : Rooms N ι k} {X Y : Config N}
variable [Fintype ι] [DecidableEq ι]

omit [Fintype ι] [DecidableEq ι] in
theorem room_outside {e : Link N} (h : e ∉ roomFree C o r d) :
    r ≤ ribbonHeight o e.1 ∧ ribbonHeight o e.1 ≤ r+d ∧
      (C.rank e.1 = 0 ∨ e.2 = 1) := by
  simp only [roomFree,Finset.mem_filter,Finset.mem_univ,true_and,not_or,not_lt] at h
  exact ⟨h.1,h.2.1,by tauto⟩

def roomDouble (C : Rooms N ι k) (β : ℝ) (o : Fin (N 0)) (r l d : ℕ)
    (H : Config N × Config N → ℝ) :=
  roomFirst β (roomFree C o l d) (roomFirst β (roomFree C o r d) H ∘ Prod.swap) ∘ Prod.swap

theorem room_two {β w : ℝ} {l : ℕ} (hb : 0 < β) (hw : 0 ≤ w) (hN : ∀ i, 2 ≤ N i)
    (hs : roomFits C o r d w) (hs' : roomFits C o l d w) (hg : r+d < l)
    {H : Config N × Config N → ℝ} (ht : roomTest H)
    (hr : roomReads (fun e => ribbonHeight o e.1 ≤ r) (fun e => l+d ≤ ribbonHeight o e.1) H) :
    let G := roomDouble C β o r l d H
    roomTest G ∧ roomReads (fun e => e ∉ roomFree C o r d) (fun e => e ∉ roomFree C o l d) G ∧
      roomBias β H ≤ roomBias β G + 2 * roomError ι k d w := by
  let P := roomFirst β (roomFree C o r d) H
  let Q := roomFirst β (roomFree C o l d) (P ∘ Prod.swap)
  have cp : roomTest P := room_first_test β _ ht
  have cf : roomTest (P ∘ Prod.swap) := ⟨cp.1.comp continuous_swap,fun z => cp.2 z.swap⟩
  have cq : roomTest Q := room_first_test β _ cf
  have rp := room_first_reads β (roomFree C o r d) hr
  have rf : roomReads (fun e => l+d ≤ ribbonHeight o e.1) (fun e => e ∉ roomFree C o r d)
      (P ∘ Prod.swap) := fun _ _ _ _ h1 h2 => rp _ _ _ _ h2 h1
  have rq := room_first_reads β (roomFree C o l d) rf
  refine ⟨⟨cq.1.comp continuous_swap,fun z => cq.2 z.swap⟩,fun _ _ _ _ h1 h2 =>
    rq _ _ _ _ h2 h1,?_⟩
  have h1 : roomBias β H ≤ roomBias β P + roomError ι k d w :=
    room_move hb hw hN hs ht <| Or.inl fun _ _ _ _ hu hv => hr _ _ _ _ hu fun e he => hv e (by omega)
  have h2 : roomBias β (P ∘ Prod.swap) ≤ roomBias β Q + roomError ι k d w :=
    room_move hb hw hN hs' cf <| Or.inr fun _ _ _ _ hu hv =>
      rf _ _ _ _ hu fun e he => hv e ((room_outside he).2.1.trans hg.le)
  change roomBias β H ≤ roomBias β (Q ∘ Prod.swap) + _
  rw [room_bias_swap β cq.1]
  rw [room_bias_swap β cp.1] at h2
  linarith only [h1,h2]

#print axioms room_outside
#print axioms room_two
end
end GapChain.Thermal
