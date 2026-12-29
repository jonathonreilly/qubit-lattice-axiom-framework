import OffsetCost

/-!
A telescoping upper bound on an ordinary integer sum. In particular
no quadrature error over an infinite interval has to be assumed.
-/
noncomputable section
open MeasureTheory Real FaceRay Finset Filter
namespace Offset

variable {j d : ℝ}

theorem distance (hd : 0 < d) (hj : 7 ≤ j) :
    rad d 1 j ≤ (j+1)*(rad d 1 j - rad d 1 (j-1)) := by
  let x := rad d 1 (j-1)
  let y := rad d 1 j
  have xx : x^2 = d^2*((j-1)^2+3) := by
    unfold x rad
    rw [mul_pow,sq_sqrt (by positivity),one_pow,mul_one]
  have yy : y^2 = d^2*(j^2+3) := by
    unfold y rad
    rw [mul_pow,sq_sqrt (by positivity),one_pow,mul_one]
  have yp : 0 < y := rad_pos hd 1 (by linarith)
  apply le_of_mul_le_mul_left _ yp
  linarith only [mul_nonneg (show 0 ≤ j+1 by linarith) (sq_nonneg (y-x)),
    congrArg (fun a => (j+1)*a) xx,congrArg (fun a => (j+1)*a) yy,yy,
    mul_le_mul_of_nonneg_right hj (sq_nonneg d)]

theorem weight (hj : 7 ≤ j) :
    (j+16)^8 - (j+15)^8 ≤ 8*(j+16)^7 ∧
    (j+16)^7*(1+24/j^2)*(j+1) ≤ (j+15)^8 := by
  have p : 0 < j := by linarith
  have b : (j+16)^8 - (j+15)^8 ≤ 8*(j+16)^7 := by
    linarith only [p, sq_nonneg j, pow_pos p 3, pow_pos p 4,pow_pos p 5,pow_pos p 6]
  have a : (1+24/j^2)*(j+1) ≤ j+8 := by
    field_simp
    nlinarith
  exact ⟨b,by linarith only [mul_le_mul_of_nonneg_left a (show 0 ≤ (j+16)^7 by positivity),b]⟩

variable {α : Type*} [MeasurableSpace α] (p : Data α)

theorem pay (ch : Channels p) (hd : 0 < d) (hj : 7 ≤ j) :
    (j+16)^7*(score p d j + 12/7*(p.u (rad d 1 j)).H) ≤
    (j+15)^8 * W (p.u (rad d 1 (j-1))) - (j+16)^8 * W (p.u (rad d 1 j)) := by
  let x := rad d 1 (j-1)
  let y := rad d 1 j
  have jp : 0 < j := by linarith
  have xp : 0 < x := rad_pos hd 1 (by linarith)
  have yp : 0 < y := rad_pos hd 1 jp
  have r : y ≤ (j+1)*(y-x) := distance hd hj
  have m : x ≤ y := sub_nonneg.mp (nonneg_of_mul_nonneg_right (yp.le.trans r) (by positivity))
  obtain ⟨wn,dn,_⟩ := positive (p.u y)
  have k : DW (p.u y) ≤ (j+1)*(W (p.u x)-W (p.u y)) := by
    apply le_of_mul_le_mul_left _ yp
    linarith only [mul_le_mul_of_nonneg_right r dn,
      mul_le_mul_of_nonneg_left (ch.support x y xp m) (show 0 ≤ j+1 by positivity)]
  have b : 0 ≤ W (p.u x)-W (p.u y) :=
    nonneg_of_mul_nonneg_right (dn.trans k) (by positivity)
  obtain ⟨a,w⟩ := weight hj
  linarith only [mul_le_mul_of_nonneg_right a wn, mul_le_mul_of_nonneg_right w b,
    mul_le_mul_of_nonneg_left k (show 0 ≤ (j+16)^7*(1+24/j^2) by positivity),
    mul_le_mul_of_nonneg_left (cost p ch hd jp) (show 0 ≤ (j+16)^7 by positivity)]

def reserve (d : ℝ) (n : ℕ) := ((n:ℝ)+16)^8 * W (p.u (rad d 1 n))
def debit (d : ℝ) (n : ℕ) := ((n:ℝ)+16)^7 * (p.u (rad d 1 n)).H
def total (d : ℝ) (n : ℕ) := ∑ i ∈ Ico 7 (n+1), ((i:ℝ)+16)^7 * score p d i

theorem debit_nn (d : ℝ) (n : ℕ) : 0 ≤ debit p d n :=
  mul_nonneg (by positivity) (p.u _).bounds.2.2.1

theorem ledger (ch : Channels p) (hd : 0 < d) {n : ℕ} (hn : 6 ≤ n) :
    total p d n + 12/7*(∑ i ∈ Ico 7 (n+1), debit p d i) + reserve p d n ≤
      reserve p d 6 := by
  induction n, hn using Nat.le_induction with
  | base => simp [total]
  | succ n h ih =>
    have a := pay p ch hd (j := (n:ℝ)+1) (by exact_mod_cast (by omega : 7 ≤ n+1))
    rw [add_sub_cancel_right] at a
    unfold total at ih ⊢
    rw [sum_Ico_succ_top (by omega : 7 ≤ n+1), sum_Ico_succ_top (by omega : 7 ≤ n+1),
      Nat.cast_add, Nat.cast_one, debit, reserve, Nat.cast_add,Nat.cast_one]
    unfold reserve at ih ⊢
    linarith only [a,ih]

/-- Bounded loss is only needed along a subsequence. The positive
weighted curl series converges on the entire integer sequence. -/
theorem summable (ch : Channels p) (hd : 0 < d) {B : ℝ}
    (good : ∃ᶠ n in atTop, B ≤ total p d n) : Summable (debit p d) := by
  apply summable_of_sum_range_le (debit_nn p d)
    (c := (∑ i ∈ range 7, debit p d i) + 7/12*(reserve p d 6 - B))
  intro n
  obtain ⟨k,hk,lo,hi⟩ :=
    (good.and_eventually ((eventually_ge_atTop 6).and (eventually_ge_atTop n))).exists
  refine le_trans (sum_le_sum_of_subset_of_nonneg
    (range_mono (show n ≤ k+1 by omega)) (fun i _ _ => debit_nn p d i)) ?_
  rw [← sum_range_add_sum_Ico _ (show 7 ≤ k+1 by omega)]
  have r : 0 ≤ reserve p d k := mul_nonneg (by positivity) (positive _).1
  linarith only [ledger p ch hd lo,hk,r]

#print axioms distance
#print axioms weight
#print axioms pay
#print axioms ledger
#print axioms summable
end Offset
