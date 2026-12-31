import WilsonPlaneCompact

/-! Coefficients in the centered moment expansion on a fixed
finite collection of lifted cells. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (L K m : ℕ) [NeZero L] (β : ℝ)

def evaluate {k : ℕ} (f : Fin k → Point → ℝ) (D : Finset Cell) (d : Tuple → ℝ) :=
  ∑ y : Fin k → ↥D, d ⟨k,fun i => y i⟩ * ∏ i, f i (bary L K (y i))

include ct

theorem centered_sum (f : Point → ℝ) (D : Finset Cell) (h : covers L K f D)
    (U : Field G (siteCount L m K)) :
    smear G L m K f U - (∫ V, smear G L m K f V ∂law G (siteCount L m K) β) =
      ∑ v : D, fluctuation G β v U * f (bary L K v) := by
  let := probability (N:=siteCount L m K) G ct β
  have a (v : Cell) (_ : v ∈ D) :
      Integrable (fun V => YangMills.Wilson.energy G V (torus (siteCount L m K) v) *
        f (bary L K v)) (law G (siteCount L m K) β) :=
    Information.integrable _ ((face_cont _ ct _).mul continuous_const)
  simp_rw [unfold_smear L K m G f D h]
  rw [integral_finsetSum D a,← sum_sub_distrib,← sum_attach]
  apply sum_congr rfl
  intro v _
  rw [integral_mul_const,fluctuation,sub_mul]

theorem product_integrable {k : ℕ} (x : Fin k → Cell) (c : ℝ) :
    Integrable (fun U => (∏ i, fluctuation G β (x i) U) * c) (law G (siteCount L m K) β) := by
  let := probability (N:=siteCount L m K) G ct β
  exact Information.integrable _
    ((continuous_finsetProd _ (fun _ _ => fluctuation_cont ct β _)).mul continuous_const)

#print axioms centered_sum
#print axioms product_integrable
end ObliqueWilson.Time.Smeared
