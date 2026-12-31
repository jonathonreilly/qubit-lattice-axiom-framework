import WilsonShearAligned

/-! One late drop controls a short signed test without requiring
identification of the late Wilson pair. All comparisons are relative. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

variable (L : Mesh) (X : Block L)

open Moments
variable {κ C : ℝ}

theorem margin (h : 0 < κ) (u : κ < 1) (C : ℝ) :
    ∀ᶠ j in atTop, R j ^ 11 * (κ^(2^j:ℕ) + fee j*C) ≤ 1 := by
  have r : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  have t (d y : ℝ) (a : 0 < d) :
      Tendsto (fun j => R j ^ 11 * (exp (-(d*R j))*y)) atTop (𝓝 0) := by
    have v := ((Real.tendsto_pow_mul_exp_neg_atTop_nhds_zero 11).comp
      (r.const_mul_atTop a)).mul_const (y/d^11)
    rw [zero_mul] at v
    apply v.congr'
    exact .of_forall fun j => by simp only [Function.comp_apply]; field_simp
  have b := (t (-log κ) 1 (neg_pos.mpr (log_neg h u))).add (t (1/2) C (by norm_num))
  rw [zero_add] at b
  filter_upwards [b.eventually (gt_mem_nhds one_pos)] with j q
  have w := Real.exp_nat_mul (log κ) (2^j)
  rw [Real.exp_log h] at w
  rw [fee,← w,mul_add]
  simp only [R,Nat.cast_pow,Nat.cast_ofNat,neg_mul,neg_neg,mul_one] at q ⊢
  simpa only [mul_comm (log κ)] using q.le

def relative (n m : ℕ) (κ C : ℝ) : Prop :=
  room L X n m ∧ half L X n ≤ C * lag L X n 1 ∧ pass L X n m κ (lag L X n 1)

theorem reaches {j m n : ℕ} (h : 0 < κ) (ok : aligned L n j)
    (lo : 8 ≤ step L n) (nn : 0 ≤ lag L X n 1)
    (fit : room L X n (2^j)) (le : 2^j+1 ≤ m)
    (q : relative L X n m κ C)
    (b : R j ^ 11 * (κ^(2^j:ℕ) + fee j*C) ≤ 1) : wins L X j n := by
  have a := chain L X (by omega : 4 ≤ step L n) h (le_refl (lag L X n 1))
    q.1 q.2.2 (Nat.le_add_left 1 (2^j)) le
  rw [Nat.add_sub_cancel] at a
  have v : test L X n j ≤ (κ^(2^j:ℕ) + fee j*C) * lag L X n 1 := by
    rw [add_mul,mul_assoc]
    exact (ordinary L X ok lo fit).trans
      (add_le_add a (mul_le_mul_of_nonneg_left q.2.1 (exp_pos _).le))
  exact (mul_le_mul_of_nonneg_left v (pow_pos (R_pos j) 11).le).trans
    (by rw [← mul_assoc]; exact mul_le_of_le_one_left nn b)

#print axioms margin
#print axioms reaches
end ObliqueWilson.Time.Shear.Probe.LocalTime
