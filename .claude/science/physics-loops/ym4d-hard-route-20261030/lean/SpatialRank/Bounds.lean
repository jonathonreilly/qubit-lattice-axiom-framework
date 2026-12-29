import Reading

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {C : SystemsWithFiveBounds.LimitConstants}
    {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}

def Size (C : SystemsWithFiveBounds.LimitConstants) (r : ℝ) (Z : PositiveSpan)
    (R B : ℝ) : Prop :=
  ∀ (τ : TupleFunctional) (q : IsPosSemidef (reflectionForm τ)), HasReconstruction τ q →
    SystemsWithFiveBounds.InverseSquareClustering C τ →
    ∀ a b : Point, 0 < ‖b-a‖ → R ≤ ‖b-a‖ → ∀ k,
    ‖τ.spanExtension (sense r (translateTest a Z) (translateTest b Z) k)‖ ≤ B * (‖b-a‖^2)⁻¹

theorem size_exists (C : SystemsWithFiveBounds.LimitConstants) (r : ℝ) (Z : PositiveSpan) :
    ∃ R B, Size C r Z R B := by
  obtain ⟨R,B,h⟩ := control C Z Z
  refine ⟨R,2*B + |r| * (2*B),?_⟩
  intro τ q hr hc a b hp hR k
  have ha := h τ q hr hc (b-a) hp hR
  let X := translateTest a Z
  let Y := translateTest b Z
  have he (i : ℕ) : ‖τ.spanExtension (second X Y i)‖ ≤ 2*B * (‖b-a‖^2)⁻¹ := by
    let f (i) := τ.spanExtension (raw X Y i)
    have hu (m n) : ‖f m - f n‖ ≤ B * (‖b-a‖^2)⁻¹ := by
      rw [show f m = _ from raw_shift hr a b Z m, show f n = _ from raw_shift hr a b Z n]
      exact ha _ _
    have heq : τ.spanExtension (second X Y i) =
        (f i - f (i+1)) - (f (i+1) - f (i+2)) := by
      simp only [second,f,map_sub,map_add]
      abel
    rw [heq,mul_assoc,two_mul]
    exact (norm_sub_le _ _).trans (add_le_add (hu _ _) (hu _ _))
  rw [sense,map_sub,map_smul,add_mul,mul_assoc |r|]
  apply (norm_sub_le _ _).trans
  rw [norm_smul,Complex.norm_real,Real.norm_eq_abs]
  exact add_le_add (he _) (mul_le_mul_of_nonneg_left (he k) (abs_nonneg _))

variable {ι : Type} [Fintype ι] {s : ι → Site} {D R B r ε δ : ℝ} {Z : PositiveSpan}

theorem phase_bound (hi : Function.Injective s) (hb : Size C r Z R B)
    (hd : 0 < D) (hR : R ≤ D)
    (hD : (B * (D^2)⁻¹)^2 * cost < ε * δ^2)
    (hr : HasReconstruction σ p)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ) (k : ℕ) :
    total (err (matrixAt r (array s D Z) k σ.spanExtension) (Phase.defect σ r Z k)) ≤
      ε * Fintype.card ι * δ^2 := by
  apply grid_total hi (fun i => diagonal hr r Z _ k) _ hD
  intro i j hij
  obtain ⟨hl,he⟩ := apart (hi.ne hij) hd
  have h := hb σ p hr hc _ _ (hd.trans_le hl) (hR.trans hl) k
  rw [he,← mul_assoc] at h
  exact h

#print axioms size_exists
#print axioms phase_bound
end
end SpatialRank
