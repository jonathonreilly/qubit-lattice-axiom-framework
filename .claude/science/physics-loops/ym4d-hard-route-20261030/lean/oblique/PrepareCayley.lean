import Mathlib

/-! Polarization for a local Cayley transform. The transform is specified
on one vector. No domain for an unbounded generator is needed. -/

noncomputable section
open Filter Topology
open scoped InnerProductSpace
namespace StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

abbrev Op (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] := H →L[ℂ] H
def Herm (A : Op H) := ∀ x y : H, ⟪A x,y⟫_ℂ = ⟪x,A y⟫_ℂ
def reading (B : Op H) (x : H) := (⟪x,B x⟫_ℂ).re
def spin (a : ℝ) (A : Op H) (y : H) := (a * Complex.I) • A y

variable {A B : Op H} {a : ℝ}

theorem polarized (a : ℝ) (A : Op H) (U : Op H) (y : H) :
    ⟪y + spin a A y, U (y + spin a A y)⟫_ℂ -
      ⟪y - spin a A y, U (y - spin a A y)⟫_ℂ =
      2 * (a:ℂ) * Complex.I * (⟪y, U (A y)⟫_ℂ - ⟪A y, U y⟫_ℂ) := by
  simp only [spin,map_add,map_sub,map_smul,inner_add_left,inner_add_right,
    inner_sub_left,inner_sub_right,inner_smul_left,inner_smul_right,map_mul,
    Complex.conj_ofReal,Complex.conj_I]
  ring

theorem unchanged (h : Herm A) (c : ∀ x, B (A x) = A (B x)) (a : ℝ) (y : H) :
    ⟪y + spin a A y, B (y + spin a A y)⟫_ℂ =
    ⟪y - spin a A y, B (y - spin a A y)⟫_ℂ := by
  apply sub_eq_zero.mp
  rw [polarized,c,h,sub_self,mul_zero]

theorem same_norm (h : Herm A) (a : ℝ) (y : H) :
    ‖y + spin a A y‖ = ‖y - spin a A y‖ := by
  have e := unchanged h (B := 1) (fun _ => rfl) a y
  simp only [one_apply_eq_self,inner_self_eq_norm_sq_to_K] at e
  have d := congrArg norm e
  simp only [norm_pow, RCLike.norm_ofReal, abs_of_nonneg (norm_nonneg _)] at d
  exact (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp d

theorem solve [CompleteSpace H] (b : ‖A‖ ≤ 1) (p : |a| < 1) (v : H) :
    ∃ y, v = y - spin a A y := by
  have m : ‖((a:ℂ)*Complex.I) • A‖ < 1 := by
    rw [norm_smul,norm_mul,Complex.norm_I,mul_one,Complex.norm_real,Real.norm_eq_abs]
    exact lt_of_le_of_lt (mul_le_of_le_one_right (abs_nonneg _) b) p
  obtain ⟨U,hU⟩ := isUnit_one_sub_of_norm_lt_one m
  refine ⟨(↑U⁻¹ : Op H) v,?_⟩
  have e := congrArg (fun C : Op H => C v) (Units.mul_inv U)
  rw [hU] at e
  exact e.symm

theorem near (h : Herm A) (b : ‖A‖ ≤ 1) {v y : H} (hv : ‖v‖ = 1)
    (q : v = y - spin a A y) : ‖y‖ ≤ 1 ∧ ‖y-v‖ ≤ |a| := by
  have k := same_norm h a y
  rw [← q,hv] at k
  have n : ‖y‖ ≤ 1 := by
    have f := norm_add_le (y + spin a A y) (y - spin a A y)
    rw [k,← q,hv, show y + spin a A y + v = (2:ℝ) • y by rw [q,two_smul]; abel,
      norm_smul] at f
    norm_num at f
    linarith
  have f : ‖A y‖ ≤ 1 := (A.le_opNorm y).trans
    (mul_le_one₀ b (norm_nonneg _) n)
  refine ⟨n,?_⟩
  rw [q,sub_sub_cancel,spin,norm_smul,norm_mul,Complex.norm_I,mul_one,
    Complex.norm_real,Real.norm_eq_abs]
  exact mul_le_of_le_one_right (abs_nonneg _) f

theorem read_bound (B : Op H) {v : H} (h : ‖v‖ = 1) : |reading B v| ≤ ‖B‖ := by
  unfold reading
  refine (Complex.abs_re_le_norm _).trans ((norm_inner_le_norm _ _).trans ?_)
  simpa only [h,one_mul,mul_one] using B.le_opNorm v

theorem read_diff {v y : H} (hv : ‖v‖ = 1) (hy : ‖y‖ ≤ 1) (ub : ‖B‖ ≤ 2) :
    |reading B y - reading B v| ≤ 4 * ‖y-v‖ := by
  have e : reading B y - reading B v = (⟪y-v,B y⟫_ℂ + ⟪v,B (y-v)⟫_ℂ).re := by
    simp only [reading,map_sub,inner_sub_left,inner_sub_right,Complex.add_re, Complex.sub_re]
    ring
  rw [e]
  refine (Complex.abs_re_le_norm _).trans ((norm_add_le _ _).trans
    ((add_le_add (norm_inner_le_norm _ _) (norm_inner_le_norm _ _)).trans ?_))
  have b : ‖B y‖ ≤ 2 := (B.le_opNorm y).trans
    ((mul_le_of_le_one_right (norm_nonneg _) hy).trans ub)
  rw [hv,one_mul]
  linarith only [mul_le_mul_of_nonneg_left b (norm_nonneg (y-v)), B.le_opNorm (y-v),
    mul_le_mul_of_nonneg_right ub (norm_nonneg (y-v))]

#print axioms polarized
#print axioms unchanged
#print axioms same_norm
#print axioms solve
#print axioms near
#print axioms read_diff
end StressCharge.Preparation
