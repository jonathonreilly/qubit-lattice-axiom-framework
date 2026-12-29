import Pack

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}

set_option maxHeartbeats 1600000 in
theorem product_seq {C : SystemsWithFiveBounds.LimitConstants}
    {τ : ℕ → TupleFunctional} {b : ∀ n, IsPosSemidef (reflectionForm (τ n))}
    (hr : HasReconstruction σ p) (hr' : ∀ n, HasReconstruction (τ n) (b n))
    (hs : ∀ n, (τ n).IsPermInvariant)
    (hc : ∀ n, SystemsWithFiveBounds.InverseSquareClustering C (τ n))
    (ht : ∀ W : SepTuple, Tendsto (fun n => τ n W) atTop (𝓝 (σ W)))
    {m : ℕ → ℕ} (hm : Tendsto m atTop atTop)
    (t : ℝ≥0) (X Y U V : PositiveSpan) :
    Tendsto (fun n => elem (τ n) (b n) t (times (space (m n)) X Y) (times (space (m n)) U V)) atTop
      (𝓝 (elem σ p t X U * elem σ p t Y V)) := by
  induction X using span_rule with
  | hx X =>
      induction U using span_rule with
      | hx U =>
          induction Y using span_rule with
          | hx Y =>
              induction V using span_rule with
              | hx V => exact packed_seq hr hr' hs hc ht hm t X Y U V
              | hz => simp [elem]
              | ha A B hA hB =>
                simp only [elem,map_add,inner_add_right,mul_add]
                exact hA.add hB
              | hs c A hA =>
                simp only [elem,map_smul,inner_smul_right,mul_left_comm _ c _]
                exact hA.const_mul c
          | hz => simp [elem]
          | ha A B hA hB =>
            simp only [elem,map_add,inner_add_left,mul_add]
            exact hA.add hB
          | hs c A hA =>
            simp only [elem,map_smul,inner_smul_left,mul_left_comm _ (starRingEnd ℂ c) _]
            exact hA.const_mul (starRingEnd ℂ c)
      | hz => simp [elem]
      | ha A B hA hB =>
        simp only [elem,map_add,LinearMap.add_apply,inner_add_right,add_mul]
        exact hA.add hB
      | hs c A hA =>
        simp only [elem,map_smul,LinearMap.smul_apply,inner_smul_right,mul_assoc]
        exact hA.const_mul c
  | hz => simp [elem]
  | ha A B hA hB =>
    simp only [elem,map_add,LinearMap.add_apply,inner_add_left,add_mul]
    exact hA.add hB
  | hs c A hA =>
    simp only [elem,map_smul,LinearMap.smul_apply,inner_smul_left,mul_assoc]
    exact hA.const_mul (starRingEnd ℂ c)

theorem product_limit {C : SystemsWithFiveBounds.LimitConstants}
    (hr : HasReconstruction σ p) (hs : σ.IsPermInvariant)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (t : ℝ≥0) (X Y U V : PositiveSpan) :
    Tendsto (fun n => elem σ p t (times (space n) X Y) (times (space n) U V)) atTop
      (𝓝 (elem σ p t X U * elem σ p t Y V)) := by
  exact product_seq (τ := fun _ => σ) (b := fun _ => p) hr (fun _ => hr) (fun _ => hs)
    (fun _ => hc) (fun _ => tendsto_const_nhds) tendsto_id t X Y U V

def energy (σ : TupleFunctional) (Z : PositiveSpan) (k : ℕ) :=
  (σ.spanExtension (pair Z k)).re

theorem elem_square (hr : HasReconstruction σ p) (Z : PositiveSpan) (k : ℕ) :
    elem σ p (k+k) Z Z = (energy σ Z k : ℂ) := by
  rw [elem,(dynamics hr).add,← (dynamics hr).symm,inner_self_eq_norm_sq_to_K,
    energy,pairing hr,orbit,Complex.ofReal_pow]
  rfl

theorem energy_product {C : SystemsWithFiveBounds.LimitConstants}
    (hr : HasReconstruction σ p) (hs : σ.IsPermInvariant)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (X Y : PositiveSpan) (k : ℕ) :
    Tendsto (fun n => energy σ (times (space n) X Y) k) atTop
      (𝓝 (energy σ X k * energy σ Y k)) := by
  have ht := product_limit hr hs hc (k+k) X Y X Y
  simp_rw [elem_square hr,← Complex.ofReal_mul] at ht
  exact (Complex.continuous_re.tendsto _).comp ht

#print axioms product_seq
#print axioms product_limit
#print axioms elem_square
#print axioms energy_product
end
end Phase
