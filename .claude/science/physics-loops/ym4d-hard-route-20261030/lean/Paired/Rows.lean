import Square

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

variable {ι : Type} [Fintype ι] {s : ι → Site}

theorem price_symm (a b : Site) : price (a-b) = price (b-a) := by
  have h : point (a-b) = - point (b-a) := by ext; simp [point]
  rw [price,price,h,norm_neg]

/-- The sum over a cubic array is bounded with no dependence on its cardinality. -/
theorem rows (hi : Function.Injective s) (z : Vec ι) (hz : ‖z‖ = 1) :
    ∑ i, ∑ j, ‖z i‖ * ‖z j‖ * price (s j - s i)^2 ≤ SpatialRank.cost := by
  let F (i j : ι) := ‖z i‖^2 * price (s j - s i)^2
  have hf : ∑ i, ∑ j, F i j ≤ SpatialRank.cost := by
    calc
      _ ≤ ∑ i, ‖z i‖^2 * SpatialRank.cost := by
        refine Finset.sum_le_sum fun i _ => ?_
        unfold F
        rw [← Finset.mul_sum]
        exact mul_le_mul_of_nonneg_left (price_row hi i) (sq_nonneg _)
      _ = _ := by rw [← Finset.sum_mul,← EuclideanSpace.norm_sq_eq,hz,one_pow,one_mul]
  calc
    _ ≤ ∑ i, ∑ j, (F i j + F j i) / 2 := by
      refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
      unfold F
      rw [price_symm (s i) (s j),← add_mul,mul_div_right_comm]
      exact mul_le_mul_of_nonneg_right (by nlinarith [sq_nonneg (‖z i‖ - ‖z j‖)]) (sq_nonneg _)
    _ ≤ _ := by
      simp only [← Finset.sum_div,Finset.sum_add_distrib]
      rw [Finset.sum_comm (f := fun i j => F j i)]
      linarith only [hf]

theorem deviation_sq (hi : Function.Injective s) {a : ι → ι → ℂ} {d c : ℝ}
    (hd : ∀ i, a i i = d)
    (ho : ∀ i j, i ≠ j → ‖a i j‖ ≤ c * price (s j - s i))
    (z : Vec ι) (hz : ‖z‖ = 1) :
    |quad (fun i j => a i j ^ 2) z - d^2| ≤ c^2 * SpatialRank.cost := by
  classical
  let M i j := a i j ^ 2
  have he (i j) : ‖err M (d^2) i j‖ ≤ (c * price (s j - s i))^2 := by
    by_cases h : i = j
    · subst j
      simp only [err,if_true,M,hd,Complex.ofReal_pow,sub_self,norm_zero]
      exact sq_nonneg _
    simp only [err,if_neg h,sub_zero,M,norm_pow]
    exact pow_le_pow_left₀ (norm_nonneg _) (ho i j h) 2
  rw [show quad (fun i j => a i j ^ 2) z - d^2 = quad (err M (d^2)) z by
    rw [centered,hz,one_pow,mul_one]]
  apply (Complex.abs_re_le_norm _).trans
  apply (norm_sum_le _ _).trans
  apply le_trans _ (mul_le_mul_of_nonneg_left (rows hi z hz) (sq_nonneg c))
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun i _ => (norm_sum_le _ _).trans ?_
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun j _ => ?_
  rw [norm_mul,norm_mul,Complex.norm_conj]
  exact (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
    (he i j) (norm_nonneg _)) (norm_nonneg _)).trans_eq (by ring)

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}

theorem entries (C : SystemsWithFiveBounds.LimitConstants) (X : PositiveSpan) :
    ∃ R B : ℝ, ∀ (τ : TupleFunctional) (b : IsPosSemidef (reflectionForm τ)),
      HasReconstruction τ b → SystemsWithFiveBounds.InverseSquareClustering C τ →
      ∀ u v : Point, 0 < ‖v-u‖ → R ≤ ‖v-u‖ → ∀ k,
      ‖τ.spanExtension (raw (translateTest u (moved X)) (translateTest v (moved X)) k)‖ ≤
        B * (‖v-u‖^2)⁻¹ := by
  obtain ⟨R,B,h⟩ := control C (moved X) X
  refine ⟨R,B,fun τ b hr hc u v hp hR k => ?_⟩
  rw [raw_shift hr]
  let t : ℝ≥0 := k+k
  have he : shiftedPair τ b (moved X) (moved X) (v-u) t =
      shiftedPair τ b (moved X) X (v-u) t - shiftedPair τ b (moved X) X (v-u) (t+(1+1)) := by
    unfold shiftedPair
    rw [moved_class hr]
    simp only [move,sub_apply,ContinuousLinearMap.id_apply,map_sub,
      inner_sub_right]
    rw [(dynamics hr).add t (1+1),time_space hr (v-u) (1+1)]
  rw [he]
  exact h τ b hr hc _ hp hR _ _

theorem entry_diag (hr : HasReconstruction σ p) (X : PositiveSpan) (a : Point) (k : ℕ) :
    σ.spanExtension (raw (translateTest a (moved X)) (translateTest a (moved X)) k) =
      (obs σ X k : ℂ) := by
  rw [raw_shift hr,sub_self,shiftedPair,hr.2.2.1.2.2.2.1.map_zero,one_apply_eq_self,
    ← moved_energy hr]
  exact Phase.elem_square hr _ _

#print axioms price_symm
#print axioms rows
#print axioms deviation_sq
#print axioms entries
#print axioms entry_diag
end
end Paired
