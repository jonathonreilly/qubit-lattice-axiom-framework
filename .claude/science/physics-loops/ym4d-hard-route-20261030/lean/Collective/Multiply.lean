import Mathlib

/-! Multiplication of relative four-point errors. -/
open MeasureTheory
namespace Collective
noncomputable section

theorem absCross {x y a : ℝ} (ha : 0 ≤ a)
    (h : x ≤ (1+a)*y) (k : y ≤ (1+a)*x) :
    |x-y| ≤ a*x := by
  rw [abs_le]
  constructor
  · linarith
  · rcases le_total x y with e | e
    · linarith
    · linarith [mul_le_mul_of_nonneg_left e ha]

theorem fourPaths {x y u v a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (xy : x ≤ (1+a)*y) (yx : y ≤ (1+a)*x)
    (uv : u ≤ (1+b)*v) (vu : v ≤ (1+b)*u) :
    x*u + y*v ≤ (1+a*b/2)*(x*v + y*u) := by
  have abs1 := absCross ha xy yx
  have abs2 := absCross hb vu uv
  have abs3 := absCross ha yx xy
  have abs4 := absCross hb uv vu
  rw [abs_sub_comm] at abs2 abs3
  have p := mul_le_mul abs1 abs2 (abs_nonneg _) ((abs_nonneg _).trans abs1)
  have r := mul_le_mul abs3 abs4 (abs_nonneg _) ((abs_nonneg _).trans abs3)
  rw [← abs_mul] at p r
  linarith [le_abs_self ((x-y)*(u-v))]

theorem averageFour {X : Type*} [MeasurableSpace X] (μ : Measure X)
    {A B C D : X → ℝ} {r : ℝ}
    (ia : Integrable A μ) (ib : Integrable B μ)
    (ic : Integrable C μ) (id : Integrable D μ)
    (h : ∀ i j, A i * D j + D i * A j ≤ r*(B i * C j + C i * B j)) :
    (∫ i, A i ∂μ)*(∫ j, D j ∂μ) ≤ r*(∫ i, B i ∂μ)*(∫ j, C j ∂μ) := by
  have row (i : X) : A i * (∫ j, D j ∂μ) + D i * (∫ j, A j ∂μ) ≤
      r*(B i * (∫ j, C j ∂μ) + C i * (∫ j, B j ∂μ)) := by
    have q := integral_mono ((id.const_mul (A i)).add (ia.const_mul (D i)))
      (((ic.const_mul (B i)).add (ib.const_mul (C i))).const_mul r) (h i)
    simp only [Pi.add_apply] at q
    rw [integral_add (id.const_mul _) (ia.const_mul _), integral_const_mul,
      integral_const_mul, integral_const_mul, integral_add (ic.const_mul _) (ib.const_mul _),
      integral_const_mul, integral_const_mul] at q
    exact q
  have last := integral_mono ((ia.mul_const (∫ j, D j ∂μ)).add
      (id.mul_const (∫ j, A j ∂μ)))
    (((ib.mul_const (∫ j, C j ∂μ)).add (ic.mul_const (∫ j, B j ∂μ))).const_mul r) row
  simp only [Pi.add_apply] at last
  rw [integral_add (ia.mul_const _) (id.mul_const _), integral_const_mul,
    integral_add (ib.mul_const _) (ic.mul_const _)] at last
  simp only [integral_mul_const] at last
  linarith

/-- The two kernels can be nonhomogeneous. The intermediate
measure absorbs all common one-sided weights. -/
theorem multiply {X Y Z : Type*} [MeasurableSpace Y] (μ : Measure Y)
    (K : X → Y → ℝ) (L : Y → Z → ℝ) {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hK : ∀ x u i j, K x i * K u j ≤ (1+a)*K x j * K u i)
    (hL : ∀ i j y v, L i y * L j v ≤ (1+b)*L i v * L j y)
    (hi : ∀ x y, Integrable (fun i => K x i * L i y) μ)
    (x u : X) (y v : Z) :
    (∫ i, K x i * L i y ∂μ) * (∫ i, K u i * L i v ∂μ) ≤
      (1+a*b/2)*(∫ i, K x i * L i v ∂μ)*(∫ i, K u i * L i y ∂μ) := by
  apply averageFour μ (hi x y) (hi x v) (hi u y) (hi u v)
  intro i j
  have e := fourPaths (x := K x i * K u j) (y := K x j * K u i)
    (u := L i y * L j v) (v := L i v * L j y) ha hb
    (by linarith [hK x u i j]) (by linarith [hK x u j i])
    (by linarith [hL i j y v]) (by linarith [hL i j v y])
  linarith only [e]

#print axioms absCross
#print axioms fourPaths
#print axioms averageFour
#print axioms multiply
end
end Collective
