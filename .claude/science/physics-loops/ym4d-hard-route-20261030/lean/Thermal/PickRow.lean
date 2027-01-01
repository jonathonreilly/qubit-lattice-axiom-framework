import Thermal.EntropyTrace

/-! Use the averaged determinant to choose a single row and column. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}

def together (R : Box) : C(Four (Slice R),Four (Slice R)) :=
  ⟨fun z => ((z.1.1,z.2.1),(z.1.2,z.2.2)),by fun_prop⟩

theorem shuffle_four (f : C(Four (Slice R),ℝ)) :
    (∫ z, f (together R z) ∂fourLaw (sliceHaar R)) = ∫ z, f z ∂fourLaw (sliceHaar R) := by
  let μ := sliceHaar R
  have hu (g : C(Four (Slice R),ℝ)) :
      (∫ z, g z ∂fourLaw μ) = ∫ x, ∫ y, ∫ u, ∫ v, g ((x,y),(u,v)) ∂μ ∂μ ∂μ ∂μ := by
    have hi := g.continuous.integrable_of_hasCompactSupport
      (μ := fourLaw μ) (HasCompactSupport.of_compactSpace _)
    rw [integral_prod _ hi,integral_prod _ hi.integral_prod_left]
    exact integral_congr_ae (ae_of_all _ fun x => integral_congr_ae (ae_of_all _ fun y =>
      integral_prod _ (Continuous.integrable_of_hasCompactSupport (by fun_prop)
        (HasCompactSupport.of_compactSpace _))))
  change (∫ z, (f.comp (together R)) z ∂fourLaw μ) = _
  rw [hu,hu]
  refine integral_congr_ae (ae_of_all _ fun x => ?_)
  let g : C((Slice R × Slice R) × Slice R,ℝ) :=
    ⟨fun z => f ((x,z.1.2),(z.1.1,z.2)),by fun_prop⟩
  have hi := g.continuous.integrable_of_hasCompactSupport
    (μ := (μ.prod μ).prod μ) (HasCompactSupport.of_compactSpace _)
  exact integral_integral_swap (f := fun y u => ∫ v, g ((y,u),v) ∂μ) hi.integral_prod_left

def rowError (k : PairFn (Slice R)) : PairFn (Slice R) :=
  average (boundaryLaw R) (together R) ((direct k - crossed k)^2)

theorem row_error (k : PairFn (Slice R)) :
    (∫ z, rowError k z ∂boundaryLaw R) =
      2 * (costMass k ^ 2 - mass2 (sliceHaar R) (overlap (sliceHaar R) k)) := by
  let f := (direct k - crossed k)^2
  have h := shuffle_four f
  rw [integral_prod _ (Continuous.integrable_of_hasCompactSupport (by fun_prop)
    (HasCompactSupport.of_compactSpace _))] at h
  exact h.trans (swap_mass (sliceHaar R) k)

theorem pick_row (k : PairFn (Slice R)) {A C : ℝ}
    (h : C * (2 * (costMass k ^ 2 - mass2 (sliceHaar R) (overlap (sliceHaar R) k))) ≤
      A * costMass k) :
    ∃ p, C * rowError k p ≤ A * k p^2 := by
  let f := fun z => A*k z^2 - C*rowError k z
  have hi : Integrable (fun z => A*k z^2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z => C*rowError k z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  obtain ⟨p,hp⟩ := mean_le_value (boundaryLaw R) (f := f) (by unfold f; fun_prop)
  unfold f at hp
  rw [integral_sub hi hj,integral_const_mul,integral_const_mul,row_error] at hp
  exact ⟨p,sub_nonneg.mp ((sub_nonneg.mpr h).trans hp)⟩

#print axioms shuffle_four
#print axioms row_error
#print axioms pick_row
end
end GapChain.Thermal
