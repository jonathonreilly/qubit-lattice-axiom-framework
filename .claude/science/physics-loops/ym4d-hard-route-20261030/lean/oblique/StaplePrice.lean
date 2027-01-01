import StapleFinite
import StapleLags

/-! A limitation of the two explicit certificates. Even if
the exponent is optimized over the available return distance,
these constants alone do not verify the matched test. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear Shear.Ward Shear.Ward.Arm
attribute [local instance] Response.countable Response.prob
open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery
variable (L : Mesh)
namespace Strip
open Shear.Ward.Arm.Distant
variable {q : ℝ}

def explicit (N s : ℕ) (β : ℝ) :=
  if |β| ≤ 1/64000 then rate s^2 else 1 - fraction β N

theorem certified (N : ℕ) [NeZero N] (s : ℕ) (β : ℝ) :
    Window β N s (explicit N s β) := by
  unfold explicit
  split
  next h => exact small_window β _ _ h
  exact finite_window β _ _

theorem large_price {N m : ℕ} {β : ℝ} (size : 100 ≤ N)
    (b : 1/64000 < |β|) (h : m ≤ N) (a : 1 - fraction β N ≤ q) (u : q ≤ 1) :
    1/2 ≤ double q ^ m := by
  have : NeZero N := ⟨by omega⟩
  have z : (100:ℝ) ≤ N := by exact_mod_cast size
  have e : (m:ℝ) ≤ N := by exact_mod_cast h
  have c : (100:ℝ)^2 ≤ (N:ℝ)^2 := pow_le_pow_left₀ (by norm_num) z _
  have d := mul_le_mul b.le c (by norm_num) (abs_nonneg _)
  have g : 2*(m:ℝ) ≤ Real.exp (160 * |β| * (N:ℝ)^3) := by
    linarith only [e,z,mul_le_mul_of_nonneg_right d (Nat.cast_nonneg (α:=ℝ) N),
      Real.add_one_le_exp (160 * |β| * (N:ℝ)^3)]
  have f : (m:ℝ) * fraction β N ≤ 1/2 := by
    rw [fraction,Real.exp_neg,← div_eq_mul_inv,div_le_iff₀ (Real.exp_pos _)]
    linarith only [g]
  have p := (strict β N).1.trans a
  have le : 1-fraction β N ≤ double q := a.trans
    (le_add_of_nonneg_right (mul_nonneg (sub_nonneg.mpr u) p))
  have r (k : ℕ) : 1-(k:ℝ)*fraction β N ≤ double q^k := by
    induction k with
    | zero => simp
    | succ k ih =>
      have v := mul_le_mul ih le (strict β N).1
        (pow_nonneg ((strict β N).1.trans le) k)
      rw [pow_succ,Nat.cast_succ]
      linarith only [v,mul_nonneg (Nat.cast_nonneg (α:=ℝ) k) (sq_nonneg (fraction β N))]
  linarith only [r m,f]

theorem small_price {s m b : ℕ} (a : rate s^2 ≤ q) (u : q ≤ 1) (h : 2*(m*s) ≤ b+1) :
    1 ≤ (2:ℝ)^b * (2 * double q ^ m) := by
  have p := (sq_nonneg _).trans a
  have le : rate s^2 ≤ double q := a.trans
    (le_add_of_nonneg_right (mul_nonneg (sub_nonneg.mpr u) p))
  have r := pow_le_pow_left₀ (sq_nonneg _) le m
  rw [← pow_mul,rate,div_pow,one_pow,← pow_mul] at r
  have t := (div_le_iff₀ (by positivity : (0:ℝ) < 2^(s*(2*m)))).mp r
  have v := pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2)
    (show s*(2*m) ≤ b+1 by rwa [show s*(2*m) = 2*(m*s) by ring])
  rw [pow_succ] at v
  linarith only [t,mul_le_mul_of_nonneg_left v (pow_nonneg ((sq_nonneg _).trans le) m)]

#print axioms certified
#print axioms large_price
#print axioms small_price
end Strip
end ObliqueWilson.Time.Staple
