import Thermal.WordTests
import Thermal.InvariantFamily
import Thermal.QuadraticGap

/-! Numerical constants for the first Wilson excitation. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly
noncomputable section

theorem word_price {L : ℕ} (hL : 3 ≤ L) {β q : ℝ} (hb : 0 < β) (hu : q < 1)
    {u : C(Slice (cube L), ℝ)} (hh : OddBound β q u) :
    β * (1-q) ≤ 576 * (L:ℝ)^2 := by
  let R := cube L
  let F (i : Vertex R × WordIndex) := wordTest i.2 i.1
  have hv : Fintype.card (Vertex R) = L^3 := by
    have he (i) : spatialSides R i = L := by fin_cases i <;> rfl
    unfold Vertex
    rw [Fintype.card_pi]
    simp [he,pow_succ]
  have hE : Fintype.card (Edge R) = L^3 * 3 := by simp only [Edge,Fintype.card_prod,hv,Fintype.card_fin]
  have hm (x : Slice R) : (L:ℝ)^3 * 5 ≤ ∑ i, F i x ^ 2 := by
    have he := Finset.sum_le_sum (s := Finset.univ) fun y _ => word_mass (windingData y x)
    rw [Finset.sum_const,Finset.card_univ,hv,nsmul_eq_mul,Nat.cast_pow] at he
    rw [Fintype.sum_prod_type]
    exact he
  have hj (x y : Slice R) :
      ∑ i, (F i x - F i y)^2 ≤ 480 * (L:ℝ)^2 * temporalAction (x,y) := by
    rw [Fintype.sum_prod_type]
    have he := Finset.sum_le_sum (s := Finset.univ) fun z _ => word_step (windingData z x) (windingData z y)
    refine he.trans ?_
    simp_rw [fun z => sep_flip (windingData z x) (windingData z y)]
    rw [← Finset.mul_sum,mul_assoc]
    exact mul_le_mul_of_nonneg_left (all_lines x y L) (by norm_num)
  have hs (i : Vertex R × WordIndex) : ∃ b, ∀ x, F i (seam R b * x) = -F i x := by
    obtain ⟨k,hk⟩ := word_shift i.2 i.1
    exact ⟨axisFlip k,hk⟩
  have he := invariant_price (R := R) hb hu hh (by positivity) Finset.univ F
    hs (fun i => word_gauge i.2 i.1) hm hj
  rw [hE,Nat.cast_mul,Nat.cast_pow] at he
  norm_num only [Nat.cast_ofNat] at he
  have hp : (0:ℝ) < L := by exact_mod_cast (by omega : 0 < L)
  apply le_of_mul_le_mul_right _ (pow_pos hp 3)
  linarith only [he]

theorem ratio_of_price {L : ℕ} (hL : 3 ≤ L) {β : ℝ} (hb : 0 < β) {r : ℝ} (hr : 0 < r)
    {bound : ℝ} (hk : bound * (1+r) ≤ β*r)
    (hp : ∀ q : ℝ, q < 1 → ∀ u : C(Slice (cube L),ℝ), OddBound β q u → β * (1-q) ≤ bound) :
    ∃ i, Real.exp (-r) < ((torusData β hb).spectrum (cube L)).ratio i := by
  have hq : Real.exp (-r) < 1 := Real.exp_lt_one_iff.mpr (by linarith)
  have he : r < (1-Real.exp (-r))*(1+r) := by
    have hx := mul_lt_mul_of_pos_right (Real.add_one_lt_exp hr.ne') (Real.exp_pos (-r))
    rw [← Real.exp_add,add_neg_cancel,Real.exp_zero] at hx
    linarith only [hx]
  by_contra! hf
  obtain ⟨u,hw⟩ := odd_bound hb (show (cube L).Valid from ⟨hL,hL,hL⟩) (Real.exp_pos _).le hq hf
  linarith only [mul_le_mul_of_nonneg_right (hp _ hq _ hw) (by positivity : 0 ≤ 1+r),
    hk,mul_lt_mul_of_pos_left he hb]

theorem concrete_ratio {L : ℕ} (hL : 3 ≤ L) {β : ℝ} (hb : 0 < β) {r : ℝ} (hr : 0 < r)
    (hk : 576 * (L:ℝ)^2 * (1+r) ≤ β*r) :
    ∃ i, Real.exp (-r) < ((torusData β hb).spectrum (cube L)).ratio i :=
  ratio_of_price hL hb hr hk (fun _ hq _ => word_price hL hb hq)

theorem concrete_gap {L : ℕ} (hL : 3 ≤ L) {β : ℝ} (hb : 0 < β) {r : ℝ} (hr : 0 < r)
    (hk : 576 * (L:ℝ)^2 * (1+r) ≤ β*r) :
    0 < ((torusData β hb).spectrum (cube L)).gap ∧
      ((torusData β hb).spectrum (cube L)).gap < (r:EReal) :=
  gap_of_ratio ⟨hL,hL,hL⟩ hb (concrete_ratio hL hb hr hk)

#print axioms word_price
#print axioms ratio_of_price
#print axioms concrete_ratio
#print axioms concrete_gap
end
end GapChain.Thermal
