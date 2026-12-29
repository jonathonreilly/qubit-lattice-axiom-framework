import Separate

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

theorem square_estimate {a b c d g δ B D : ℝ}
    (hb : |g| ≤ B) (ha : |a| ≤ D)
    (h₁ : |c - a * d| < δ) (h₂ : |b - a * g| < δ) (h₃ : |d - g^2| < δ) :
    g^2 * a - 2 * (g * b) + c < (1 + 2*B + D) * δ := by
  have h₄ : |g * (b - a*g)| ≤ B * δ := by
    rw [abs_mul]
    exact mul_le_mul hb h₂.le (abs_nonneg _) ((abs_nonneg _).trans hb)
  have h₅ : |a * (d - g^2)| ≤ D * δ := by
    rw [abs_mul]
    exact mul_le_mul ha h₃.le (abs_nonneg _) ((abs_nonneg _).trans ha)
  linarith only [(abs_lt.mp h₁).2,(abs_le.mp h₄).1,(abs_le.mp h₅).2]

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}

theorem norm_doublet (hr : HasReconstruction σ p) (X : Upper) :
    ‖posClass σ p (posTupleVec X)‖^2 = σ (doublet X) := by
  rw [← inner_self_eq_norm_sq (𝕜 := ℂ),at_zero hr]
  rfl

theorem norm_join (hr : HasReconstruction σ p) (hs : σ.IsPermInvariant)
    (X W : Upper) (h : X.val.Composable W.val) (h' : (doublet X).Composable (doublet W))
    (h'' : (doublet X).Composable W.val) (g : ℝ) :
    ‖posClass σ p (posTupleVec (attachTuple X W h)) - (g : ℂ) • posClass σ p (posTupleVec X)‖^2 =
    g^2 * σ (doublet X) - 2 * (g * σ ((doublet X).juxt W.val)) +
      σ ((doublet X).juxt (doublet W)) := by
  rw [norm_sub_rev, norm_sub_sq (𝕜 := ℂ),norm_smul,mul_pow,Complex.norm_real,Real.norm_eq_abs,
    sq_abs,norm_doublet hr,norm_doublet hr,inner_smul_left,at_zero hr,
    doublet_join hs X W h h',cross_join X W h h'']
  simp

#print axioms square_estimate
#print axioms norm_doublet
#print axioms norm_join
end
end Phase
