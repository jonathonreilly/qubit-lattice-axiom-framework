import Interior

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- Difference from the affine lower bound on a single phase. -/
def surplus (σ : TupleFunctional) (s : ℝ) (Z : PositiveSpan) :=
  penalty (obs σ Z 0) (obs σ Z 1) - (4*s - 4*s^2 - 2*s^2 * firstCost σ Z)

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}

theorem surplus_nonneg (h : HasUniqueVacuum σ) (s : ℝ) (Z : PositiveSpan) :
    0 ≤ surplus σ s Z := sub_nonneg.mpr (affine_bound h Z s)

theorem surplus_zero (h : HasUniqueVacuum σ) (s : ℝ) :
    surplus σ s 0 = (1-2*s)^2 := by
  obtain ⟨_,hr,_⟩ := h
  simp only [surplus,penalty,firstCost,readout hr,map_sub,Complex.sub_re,pairing hr,orbit,
    map_zero,norm_zero]
  ring

theorem surplus_cont {A : DecompositionData} (ha : A.IsCanonical σ) (s : ℝ) (Z : PositiveSpan) :
    Continuous fun x => surplus (A.comp x) s Z := by
  have h₀ := (average ha Z 0).1
  have h₁ := (average ha Z 1).1
  have hc := (barycenter ha (pair Z 0 - pair Z 1)).1
  unfold surplus penalty firstCost
  fun_prop

theorem first_eq (hr : HasReconstruction σ p) (Z : PositiveSpan) :
    firstCost σ Z = ‖posClass σ p Z‖^2 - ‖timeShift σ p 1 (posClass σ p Z)‖^2 := by
  rw [firstCost,map_sub,Complex.sub_re,pairing hr,pairing hr,orbit,orbit,Nat.cast_zero,
    (dynamics hr).zero,Nat.cast_one]

theorem surplus_limit (hr : HasReconstruction σ p) (s : ℝ) {Z : ℕ → PositiveSpan}
    {W : PositiveSpan} (h : Tendsto (fun n => posClass σ p (Z n)) atTop (𝓝 (posClass σ p W))) :
    Tendsto (fun n => surplus σ s (Z n)) atTop (𝓝 (surplus σ s W)) := by
  let T := timeShift σ p
  let F (x : PhysicalSpace σ p) := penalty (orbit T (move T x) 0) (orbit T (move T x) 1) -
    (4*s - 4*s^2 - 2*s^2 * (‖x‖^2 - ‖T 1 x‖^2))
  have hc : Continuous F := by unfold F orbit penalty; fun_prop
  simp only [surplus,readout hr,first_eq hr]
  exact (hc.tendsto _).comp h

theorem surplus_scaled (hr : HasReconstruction σ p) (s t : ℝ) (Z : PositiveSpan) :
    surplus σ s ((t:ℂ) • Z) =
      (t^2 * obs σ Z 0 - (1-2*s))^2 + 2*t^2 *
        (s^2 * firstCost σ Z + (obs σ Z 0 - obs σ Z 1) - 2*s * obs σ Z 0) := by
  simp only [surplus,penalty,first_eq hr,readout hr,orbit,map_smul,norm_smul,mul_pow,
    Complex.norm_real,Real.norm_eq_abs,sq_abs]
  ring

#print axioms surplus_nonneg
#print axioms surplus_zero
#print axioms surplus_cont
#print axioms first_eq
#print axioms surplus_limit
#print axioms surplus_scaled
end
end Phase
