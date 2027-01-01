import Thermal.StripEntropy
import Thermal.Peak
import Thermal.Tail

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory Filter
noncomputable section

variable {β q r : ℝ}

theorem strip_square (hb : 0 ≤ β) (hq : 0 < q) (t : ℕ) (R : Box)
    (hn : (Fintype.card (Edge R) : ℝ) ≤ 24*(period t : ℝ)^3) :
    stripError β q t R ^ 2 ≤ (96*β/q)^2 * (period t : ℝ)^6 *
      Real.exp (Real.log q * period t) := by
  rw [mul_comm (Real.log q),Real.exp_nat_mul,Real.exp_log hq]
  have he : q ^ period t = (q^t*q)^2 := by
    rw [period,Nat.mul_comm,pow_mul,pow_succ q t]
  rw [he]
  refine (pow_le_pow_left₀ (by unfold stripError; positivity : 0 ≤ stripError β q t R)
    (mul_le_mul_of_nonneg_left hn (show 0 ≤ 4*(β*q^t) by positivity)) 2).trans_eq ?_
  field_simp
  ring

theorem strip_small (hb : 0 < β) (hq : 0 < q) (hr : 0 < r) (hl : r < -Real.log q) :
    ∀ᶠ t : ℕ in atTop, ∀ R : Box, (Fintype.card (Edge R) : ℝ) ≤ 24*(period t : ℝ)^3 →
      stripError β q t R ≤ 1 ∧ 20000 * stripError β q t R ^ 2 ≤ Real.exp (-r*period t) := by
  let C := (96*β/q)^2
  filter_upwards [period_large.eventually (absorb (sub_pos.mpr hl) (2*C) 6)] with t ht
  intro R hn
  have he := mul_le_mul_of_nonneg_right ht (Real.exp_pos (-r*period t)).le
  rw [mul_assoc _ (Real.exp _) (Real.exp _),← Real.exp_add,
    show -(-Real.log q-r)*(period t:ℝ) + -r*period t = Real.log q * period t by ring,one_mul] at he
  have hu : 20000 * stripError β q t R ^ 2 ≤ Real.exp (-r*period t) := by
    have hw := strip_square hb.le hq t R hn
    unfold C at he
    linarith only [hw,he,sq_nonneg (stripError β q t R)]
  have h₁ := Real.exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg
    (neg_nonpos.mpr hr.le) (period_pos t).le)
  exact ⟨by nlinarith only [hu,h₁],hu⟩

theorem strip_cost_bound (hb : 0 < β) (hq : 0 < q) (hr : 0 < r)
    (hl : r < -Real.log q) (h : (β*q+12*β)*q + β ≤ q) :
    ∀ᶠ t : ℕ in atTop, ∀ R : Box, (Fintype.card (Edge R) : ℝ) ≤ 24*(period t : ℝ)^3 →
      BoundaryEstimate β r R t := by
  filter_upwards [strip_small hb hq hr hl] with t ht
  intro R hn
  obtain ⟨h₁,h₂⟩ := ht R hn
  have hk := cylinder_strict β R t
  refine ⟨Finset.univ.toList,by simp,rowAt (cylinder β R t) 1,fun y => hk (1,y),?_⟩
  have hh := strip_product hk (by unfold stripError; positivity) h₁
    (cylinder_mix hb.le hq.le h t) Finset.univ.toList
  have hw : 400*(44*stripError β q t R ^ 2) ≤ Real.exp (-r*period t) := by
    linarith only [h₂,sq_nonneg (stripError β q t R)]
  rw [← cost_eq_Z hb]
  exact (mul_le_mul_of_nonneg_left hh (by norm_num : (0:ℝ) ≤ 400)).trans
    ((mul_assoc _ _ _).symm.trans_le (mul_le_mul_of_nonneg_right hw (cost_pos hk).le))

#print axioms strip_square
#print axioms strip_small
#print axioms strip_cost_bound
end
end GapChain.Thermal
