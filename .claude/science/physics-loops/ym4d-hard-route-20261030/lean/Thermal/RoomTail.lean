import Thermal.RoomCharge
import Thermal.RibbonMixing

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} {k r d : ℕ} {o : Fin (N 0)}
variable {C : Rooms N ι k} {X Y : Config N}
variable [DecidableEq ι]

def roomPatch (C : Rooms N ι k) (o : Fin (N 0)) (r d : ℕ) (b : ι) : Plaquettes N :=
  (roomSites C o r d b) ×ˢ Finset.univ

def roomRate (k : ℕ) (w : ℝ) := Real.exp (-(roomPrice k * (8*w+4)))

def roomToll (β w : ℝ) (k d : ℕ) (s : Plaquettes N) (X : Config N) :=
  Real.exp (-(d * roomRate k w)) + Real.exp (-(d:ℝ)) * scorePatch β (1/2) s X

theorem room_price_nn (k : ℕ) : 0 ≤ roomPrice k := by
  unfold roomPrice roomAllowance roomFactor
  positivity

theorem room_tail {β w : ℝ} (hb : 0 < β) (h : roomAgree C o r d X Y)
    (b : ι) (hs : ((roomPatch C o r d b).card:ℝ) ≤ d*w) :
    (∏ i : Fin d, unpaired (β * roomRise C o b (r+i.val) X Y)) ≤
      roomToll β w k d (roomPatch C o r d b) X + roomToll β w k d (roomPatch C o r d b) Y := by
  let s := roomPatch C o r d b
  let D (i : Fin d) := β * roomRise C o b (r+i.val) X Y
  have hu := mul_nonneg (Real.exp_pos (-(d:ℝ))).le (ribbon_score_nonneg β s X)
  have hv := mul_nonneg (Real.exp_pos (-(d:ℝ))).le (ribbon_score_nonneg β s Y)
  have he := Real.exp_pos (-(d * roomRate k w))
  unfold roomToll
  by_cases ha : ∑ i, max (D i) 0 ≤ d*(roomPrice k * (8*w+4))
  · exact (unpaired_prod D ha).trans ((le_add_of_nonneg_right hu).trans
      (le_add_of_nonneg_right (add_nonneg he.le hv)))
  refine (Finset.prod_le_one (fun _ _ => (unpaired_range _).1)
    (fun _ _ => (unpaired_range _).2)).trans ?_
  have ht := room_charge h b
  rw [room_pay_sum] at ht
  have hc : ∑ i, max (D i) 0 ≤ roomPrice k * (β*totalLoss s X + β*totalLoss s Y) := by
    simp only [D,show ∀ a : ℝ, max (β*a) 0 = β * max a 0 from
      fun a => by rw [mul_max_of_nonneg _ _ hb.le,mul_zero],← Finset.mul_sum]
    refine (mul_le_mul_of_nonneg_left ht hb.le).trans_eq ?_
    unfold s roomPatch
    ring
  by_cases hx : (d:ℝ)*(4*w+2) ≤ β*totalLoss s X
  · exact ((ribbon_large hs hx).trans (le_add_of_nonneg_left he.le)).trans
      (le_add_of_nonneg_right (add_nonneg he.le hv))
  have hy : (d:ℝ)*(4*w+2) ≤ β*totalLoss s Y := by
    by_contra! hh
    have hl := mul_le_mul_of_nonneg_left (add_le_add (not_le.mp hx).le hh.le) (room_price_nn k)
    apply ha
    exact hc.trans (hl.trans_eq (by ring))
  exact ((ribbon_large hs hy).trans (le_add_of_nonneg_left he.le)).trans
    (le_add_of_nonneg_left (add_nonneg he.le hu))

theorem room_toll_cont (β w : ℝ) (k d : ℕ) (s : Plaquettes N) :
    Continuous (roomToll β w k d s) :=
  continuous_const.add (continuous_const.mul (scorePatch_cont ..))

theorem room_toll_mean {β w : ℝ} (hb : 0 < β) (hw : 0 ≤ w)
    (hN : ∀ i, 2 ≤ N i) (k d : ℕ) (s : Plaquettes N) :
    wilsonMean β (roomToll β w k d s) ≤ 2 * Real.exp (-(d * roomRate k w)) := by
  unfold roomToll
  rw [ribbon_affine β _ _ (scorePatch_cont ..)]
  have hr : roomRate k w ≤ 1 := Real.exp_le_one_iff.mpr
    (neg_nonpos.mpr (mul_nonneg (room_price_nn _) (by positivity)))
  have he : Real.exp (-(d:ℝ)) ≤ Real.exp (-(d * roomRate k w)) :=
    Real.exp_le_exp.mpr (neg_le_neg (mul_le_of_le_one_right (Nat.cast_nonneg d) hr))
  have hs := ribbon_score_mean hb (fun i _ _ => Or.inl (hN i)) s
  linarith only [he,mul_le_mul_of_nonneg_left hs (Real.exp_pos (-(d:ℝ))).le]

#print axioms room_price_nn
#print axioms room_tail
#print axioms room_toll_cont
#print axioms room_toll_mean
end
end GapChain.Thermal
