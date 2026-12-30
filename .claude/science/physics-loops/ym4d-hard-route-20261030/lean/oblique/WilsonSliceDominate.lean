import WilsonSliceCount
import WilsonSliceBlocks

/-!
Transfer the counting estimate to Wilson predictions. The loaded
product is tested against the unmarked short piece.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time
open Fold Wave Split
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

include ct in
theorem predict_abs (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (d : Depth N) (r : ℕ)
    (U : Field G N) : |predict d β r U| ≤ 4 := by
  let X : Field G N → Field G N := sew d (tailMask r) U
  have c : Continuous X := (sew_cont d _).comp (continuous_const.prodMk continuous_id)
  have i := Information.integrable (base G N) ((weight_cont ct β).comp c)
  have j := Information.integrable (base G N) (((weight_cont ct β).mul (mark_cont ct 0)).comp c)
  have p := marginal_pos d (tailMask r) (weight_cont ct β) (fun _ => Real.exp_pos _) U
  rw [predict,abs_div,abs_of_pos p,div_le_iff₀ p]
  unfold marginal
  rw [← integral_const_mul]
  refine abs_integral_le_integral_abs.trans (integral_mono j.abs (i.const_mul 4) ?_)
  intro V
  change |weight β (X V) * mark G 0 (X V)| ≤ 4 * weight β (X V)
  have t : 0 < weight β (X V) := Real.exp_pos _
  rw [abs_mul,abs_of_pos t,mul_comm 4]
  exact mul_le_mul_of_nonneg_left (Local.mark_max tr _ _) t.le

namespace Split
variable {A D : Module.End ℝ (Obs G N)} {L S : ℕ → Obs G N}

theorem monotone {g : Obs G N} (h : 0 ≤ g) : Monotone (dot β g) := by
  intro x y e
  have z : 0 ≤ Z G N β := integral_nonneg fun _ => (Real.exp_pos _).le
  exact mul_le_mul_of_nonneg_left
    (integral_mono (mul_int (base G N) x g) (mul_int (base G N) y g)
      (fun U => mul_le_mul_of_nonneg_right (e U) (h U))) (inv_nonneg.mpr z)

theorem dominate (c : Chain A D L S) (n d : ℕ) (z : ℝ) (hz : 1 ≤ z)
    {v : Obs G N} (bd : ∀ U, |v U| ≤ 4) :
    z^d * (((n:ℝ)-d+1)*dot β (S n*v) (L n*v) - n*second β (S n) v) ≤
      (n+1:ℝ)*16*dot β (S n) (Chain.loaded A D L z n) := by
  let h := Chain.loaded A D L z n
  have pos : 0 ≤ h := (c.pos n).trans (c.major z hz n)
  have lo : 0 ≤ S n*v*v := by
    intro U
    change 0 ≤ S n U*v U*v U
    rw [mul_assoc]
    exact mul_nonneg (c.nonneg n U) (mul_self_nonneg _)
  have hi : S n*v*v ≤ (16:ℝ) • S n := by
    intro U
    change S n U*v U*v U ≤ 16*S n U
    rw [mul_assoc,mul_comm 16,← sq]
    apply mul_le_mul_of_nonneg_left _ (c.nonneg n U)
    have a := pow_le_pow_left₀ (abs_nonneg _) (bd U) 2
    rwa [sq_abs,show (4:ℝ)^2=16 by norm_num] at a
  have b := c.count z hz n d _ (monotone β lo)
  have e := monotone β pos hi
  rw [map_smul,smul_eq_mul,sym β h,sym β h] at e
  rw [carry β (S n*v) (L n) v,carry β (S n*v) (S n) v] at b
  unfold second mass
  exact b.trans ((mul_le_mul_of_nonneg_left e (by positivity : 0 ≤ (n:ℝ)+1)).trans_eq
    (mul_assoc _ _ _).symm)

#print axioms predict_abs
#print axioms monotone
#print axioms dominate
end Split
end ObliqueWilson.Time
