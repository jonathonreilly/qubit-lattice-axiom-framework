import Thermal.Collar

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d i : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

def collarScore (β : ℝ) (o : Fin (N 0)) (r d : ℕ) (E : Finset (Site N)) :=
  scorePatch β (1/2) (anchorSet (collar o r d E))

theorem collar_score_cont (β : ℝ) (o : Fin (N 0)) (r d : ℕ) (E : Finset (Site N)) :
    Continuous (collarScore β o r d E) := scorePatch_cont ..

theorem collar_score_pos (β : ℝ) (o : Fin (N 0)) (r d : ℕ) (E : Finset (Site N))
    (U : Config N) : 0 < collarScore β o r d E U := by
  unfold collarScore scorePatch
  positivity

theorem collar_change (hb : 0 < β) (hm : ((collar o i 1 E).card:ℝ) ≤ m)
    {V W : Config N}
    (h : ∀ x ∈ collar o r d E, x ∉ collar o i 1 E →
      ribbonFace V x ribbonSide = ribbonFace W x ribbonSide) :
    collarScore β o r d E V ≤ Real.exp (β*m) * collarScore β o r d E W := by
  let S := collar o r d E
  let B := collar o i 1 E
  have hs (x) (hx : x ∈ S) : ribbonFace V x ribbonSide - ribbonFace W x ribbonSide ≤
      if x ∈ B then 2 else 0 := by
    split
    · have he (a : SU2) : -halfTrace a ≤ 1 := by
        rw [← halfTrace_centerMinus]
        exact halfTrace_le_one _
      unfold ribbonFace
      linarith only [he (transport V x ribbonSide.val.1 ribbonSide.val.2),
        halfTrace_le_one (transport W x ribbonSide.val.1 ribbonSide.val.2)]
    · rename_i hn
      rw [h x hx hn, sub_self]
  have hl := Finset.sum_le_sum hs
  rw [Finset.sum_sub_distrib,← Finset.sum_filter,Finset.sum_const,nsmul_eq_mul] at hl
  have hc : ((S.filter (fun x => x ∈ B)).card:ℝ) ≤ m :=
    (Nat.cast_le.mpr (Finset.card_le_card (fun _ hx => (Finset.mem_filter.mp hx).2))).trans hm
  unfold collarScore scorePatch
  rw [anchor_sum,anchor_sum,mul_left_comm (Real.exp _),← Real.exp_add]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  rw [Real.exp_le_exp]
  dsimp only [S] at hl
  linarith only [mul_le_mul_of_nonneg_left hl hb.le,mul_le_mul_of_nonneg_left hc hb.le]

theorem collar_left (hb : 0 < β) (hm : ((collar o r 1 E).card:ℝ) ≤ m)
    (U X Y : Config N) :
    collarScore β o r d E (refit E U X) ≤ Real.exp (β*m) *
      collarScore β o r d E (refit E U (refit (ribbonCut o r) X Y)) := by
  apply collar_change hb hm
  intro x hx hn
  have hl : x ∉ ribbonCut o r := by
    rw [ribbon_cut_mem]
    rw [collar_mem] at hx hn
    simp only [hx.1,true_and] at hn
    omega
  rw [refit_exchange _ E U X Y,ribbon_spatial o r (refit_mates E U X Y) x ribbonSide (by decide),
      if_neg hl]

theorem collar_right (hb : 0 < β) (hd : 0 < d)
    (hm : ((collar o (r+d-1) 1 E).card:ℝ) ≤ m) (U X Y : Config N) :
    collarScore β o r d E (refit E U X) ≤ Real.exp (β*m) *
      collarScore β o r d E (refit E U (refit (ribbonCut o (r+d-1)) Y X)) := by
  apply collar_change hb hm
  intro x hx hn
  have hr : x ∈ ribbonCut o (r+d-1) := by
    rw [ribbon_cut_mem]
    rw [collar_mem] at hx hn
    simp only [hx.1,true_and] at hn
    omega
  rw [refit_exchange _ E U Y X,
      ribbon_spatial o (r+d-1) (refit_mates E U Y X) x ribbonSide (by decide),if_pos hr]

#print axioms collar_score_cont
#print axioms collar_score_pos
#print axioms collar_change
#print axioms collar_left
#print axioms collar_right
end
end GapChain.Thermal
