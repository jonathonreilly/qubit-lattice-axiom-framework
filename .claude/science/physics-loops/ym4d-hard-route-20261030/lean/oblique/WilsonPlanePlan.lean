import WilsonPlaneJensen

/-! The entropy allowance is fixed at that of the original law. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable [IsProbabilityMeasure (law G N β)]

def wt : Obs G N := ⟨weight β,weight_cont ct β⟩

def expect := test (law G N β) (1 : Obs G N)

theorem integral_eq (f : Obs G N) :
    expect (G:=G) β f = ∫ U, f U ∂law G N β := by
  change (∫ U, f U * 1 ∂law G N β) = _
  simp only [mul_one]

theorem unit_mass : expect (G:=G) (N:=N) β 1 = 1 := by rw [integral_eq]; simp

structure Plan (ct : Continuous G.normalizedRealTrace) (N : ℕ) [NeZero N] (β : ℝ)
    [IsProbabilityMeasure (law G N β)] where
  val : Obs G N →ₗ[ℝ] ℝ
  order : ∀ {f g : Obs G N}, (∀ U, f U ≤ g U) → val f ≤ val g
  mass : val 1 = 1
  price : ∀ f : Obs G N, ∀ p : ∀ U, 0 < f U,
    (∫ U, f U ∂base G N) = Split.Z G N β →
    val (logs f p) ≤ expect β (logs (wt (N:=N) ct β) (fun _ => Real.exp_pos _))

def original : Plan ct N β where
  val := expect β
  order h := by
    rw [integral_eq,integral_eq]
    exact integral_mono (integrable _ (ContinuousMap.continuous _))
      (integrable _ (ContinuousMap.continuous _)) h
  mass := unit_mass β
  price f p a := by
    let w := wt (N:=N) ct β
    have pw (U) : 0 < w U := Real.exp_pos _
    let g : Obs G N := ⟨fun U => f U / w U,
      f.continuous.div w.continuous (fun U => (pw U).ne')⟩
    have c : expect β g = 1 := by
      rw [integral_eq,law_int ct]
      simp only [g,ContinuousMap.coe_mk,show ∀ U, weight β U * (f U / w U) = f U from
        fun U => mul_div_cancel₀ _ (pw U).ne',a]
      exact div_self (Z_pos G ct N β).ne'
    have d : expect β (logs f p - logs w pw) ≤ expect β (g-1) := by
      rw [integral_eq,integral_eq]
      refine integral_mono (integrable _ (logs f p - logs w pw).continuous)
        (integrable _ (g-1).continuous) (fun U => ?_)
      change Real.log (f U) - Real.log (w U) ≤ f U / w U - 1
      rw [← Real.log_div (p U).ne' (pw U).ne']
      exact Real.log_le_sub_one_of_pos (div_pos (p U) (pw U))
    rw [map_sub,map_sub,c,unit_mass,sub_self] at d
    exact sub_nonpos.mp d

#print axioms original
end ObliqueWilson.Time.Information.Patch
