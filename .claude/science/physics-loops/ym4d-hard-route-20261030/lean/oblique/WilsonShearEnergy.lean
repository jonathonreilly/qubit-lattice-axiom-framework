import WilsonShearComponents

/-! Second moment of the shear with the bare coefficient β.
The four oriented squares are those in Shear.clover. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

open Overlap.Two Wall
variable {B : ℕ} (per : N = 2*B) {i : Fin 4}

omit [NeZero N] in
theorem reverse_square (U : Field G N) (a b : Fin 4) (s t : Bool) :
    plaquette U a b s t = (plaquette U b a t s)⁻¹ := by
  unfold plaquette
  group

theorem reverse_dot (x y : SU) : Tangent.contraction x⁻¹ y⁻¹ = Tangent.contraction x y := by
  have a (r : SU) : τ r⁻¹ = τ r := su_symm 2 (by decide) _
  unfold Tangent.contraction
  rw [inv_inv,a x,a y,← a (x * y⁻¹),mul_inv_rev,inv_inv,cyc]

omit [NeZero N] in
theorem expand_term (U : Field G N) (i : Fin 4) :
    term U i = ∑ j : Fin 3, Wall.component j 2 i U * Wall.component j 0 i U := by
  have h (s t u v) :
      Tangent.contraction (plaquette U 2 i s t) (plaquette U 0 i u v) =
      ∑ j : Fin 3, coord (plaquette U i 2 t s) j.succ * coord (plaquette U i 0 v u) j.succ := by
    rw [reverse_square U 2,reverse_square U 0]
    exact (reverse_dot (plaquette U i 2 t s) (plaquette U i 0 v u)).trans (Tangent.three _ _)
  simp only [term,h,alt,← sum_sub_distrib,sum_div]
  apply sum_congr rfl
  intro j _
  unfold Wall.component impulse
  ring

theorem three_bound (x y : Fin 3 → ℝ) :
    β^2 * (∑ j, x j * y j)^2 ≤ ∑ j, (3/2) * (β^2 * x j ^ 4 + β^2 * y j ^ 4) := by
  have r := sum_mul_sq_le_sq_mul_sq univ (fun _ : Fin 3 => (1:ℝ)) (fun j => x j * y j)
  simp only [one_mul,one_pow,sum_const,card_univ,Fintype.card_fin,nsmul_eq_mul,
    Nat.cast_ofNat,mul_one] at r
  apply (mul_le_mul_of_nonneg_left r (sq_nonneg β)).trans
  rw [mul_sum,mul_sum]
  apply sum_le_sum
  intro j _
  linarith only [sq_nonneg (β*(x j ^ 2 - y j ^ 2))]

include per
theorem term_bound (hi : i = 1 ∨ i = 3) (bp : 1 ≤ β) :
    (∫ U : Field G N, β^2 * (term U i)^2 ∂law G N β) ≤ 1036800 := by
  let f (a : Fin 4) (j : Fin 3) (U : Field G N) := β^2 * Wall.component j a i U ^ 4
  let g (j : Fin 3) (U : Field G N) := (3/2) * (f 2 j U + f 0 j U)
  have h (a j) : Integrable (f a j) (law G N β) := int4 β (component_cont j a i)
  have c (j) (_ : j ∈ univ) : Integrable (g j) (law G N β) :=
    ((h 2 j).add (h 0 j)).const_mul _
  have k : Integrable (fun U => β^2 * (term U i)^2) (law G N β) :=
    (continuous_const.mul ((term_cont i).pow 2)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have a (U : Field G N) : β^2 * (term U i)^2 ≤ ∑ j, g j U := by
    rw [expand_term]
    exact three_bound β (fun j => Wall.component j 2 i U) (fun j => Wall.component j 0 i U)
  have e (j : Fin 3) (_ : j ∈ univ) : (∫ U, g j U ∂law G N β) ≤ 345600 := by
    unfold g
    rw [integral_const_mul,integral_add (h 2 j) (h 0 j)]
    have p (a) (ha : a = 0 ∨ a = 2) : (∫ U, f a j U ∂law G N β) ≤ 115200 :=
      component_bound β j per ha hi bp
    linarith only [p 0 (Or.inl rfl),p 2 (Or.inr rfl)]
  apply (integral_mono k (integrable_finsetSum _ c) a).trans
  rw [integral_finsetSum _ c]
  apply (sum_le_sum e).trans
  norm_num

theorem coupling_bound (bp : 0 ≤ β) :
    β^2 * Q β (clover N) ≤ 4147200 := by
  by_cases l : 1 ≤ β
  · have h (i) : Integrable (fun U => β^2 * (term U i)^2) (law G N β) :=
      (continuous_const.mul ((term_cont i).pow 2)).integrable_of_hasCompactSupport
        (HasCompactSupport.of_compactSpace _)
    have k := (mul_int (law G N β) (clover N) (clover N)).const_mul (β^2)
    have v := integral_mono k (((h 1).add (h 3)).const_mul 2) (fun U => by
      change β^2 * ((term U 1 + term U 3) * (term U 1 + term U 3)) ≤
        2*(β^2 * (term U 1)^2 + β^2 * (term U 3)^2)
      linarith only [sq_nonneg (β*(term U 1 - term U 3))])
    simp only [Pi.add_apply] at v
    rw [integral_const_mul,integral_const_mul,integral_add (h 1) (h 3)] at v
    have r := term_bound β per (i:=1) (Or.inl rfl) l
    have s := term_bound β per (i:=3) (Or.inr rfl) l
    exact v.trans (by linarith only [r,s])
  apply (mul_le_mul_of_nonneg_left (moment β N) (sq_nonneg β)).trans
  nlinarith only [bp,not_le.mp l]

#print axioms expand_term
#print axioms term_bound
#print axioms coupling_bound
end ObliqueWilson.Time.Shear
