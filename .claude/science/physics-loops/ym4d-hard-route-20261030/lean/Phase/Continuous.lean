import Multiply

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {σ : TupleFunctional} {A : DecompositionData}

def factors (A : DecompositionData) [CompactSpace A.space] : Subalgebra ℝ C(A.space,ℝ) where
  carrier := {g | Multiplies A g}
  mul_mem' := by
    intro f g hf hg
    exact multiplies_mul (f := f) (g := g) hf hg
      (add_pos_of_nonneg_of_pos (norm_nonneg f) zero_lt_one)
      (fun ξ => by
        rw [← Real.norm_eq_abs]
        exact (f.norm_coe_le_norm ξ).trans (le_add_of_nonneg_right zero_le_one))
  add_mem' := by
    intro f g hf hg
    exact multiplies_add (f := f) (g := g) hf hg
  algebraMap_mem' c := multiplies_const A c

theorem all_factors (ha : A.IsCanonical σ) (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ))
    (h : ∀ X : SepTuple, Multiplies A (fun ξ => A.comp ξ X))
    {f : A.space → ℝ} (hf : Continuous f) : Multiplies A f := by
  have := ha.compact
  let F : C(A.space,ℝ) := ⟨f,hf⟩
  have sep : (factors A).SeparatesPoints := by
    intro x y hxy
    by_contra! hn
    apply hxy
    apply ha.comp_injective
    have inj : Function.Injective TupleFunctional.toFun := by
      rintro ⟨a,ha'⟩ ⟨b,hb'⟩ he
      change a = b at he
      subst b
      rfl
    apply inj
    funext X
    let Y : C(A.space,ℝ) := ⟨fun ξ => A.comp ξ X,ha.continuous_comp X⟩
    exact hn Y ⟨Y,h X,rfl⟩
  have hd : F ∈ closure (factors A : Set C(A.space,ℝ)) := by
    change F ∈ (factors A).topologicalClosure
    rw [ContinuousMap.subalgebra_topologicalClosure_eq_top_of_separatesPoints _ sep]
    trivial
  intro Z ε he
  obtain ⟨B,hb,hu⟩ := class_bound ha hs Z
  obtain ⟨G,hg,hdg⟩ := Metric.mem_closure_iff.mp hd _ (div_pos (half_pos he) hb)
  obtain ⟨W,hw⟩ := (show Multiplies A G from hg) Z _ (half_pos he)
  refine ⟨W,fun ξ p => ?_⟩
  let T := posClass (A.comp ξ) p
  rw [← sub_add_sub_cancel _ ((G ξ : ℂ) • T Z),← sub_smul,← Complex.ofReal_sub]
  apply lt_of_le_of_lt (norm_add_le _ _)
  refine (add_lt_add (hw ξ p) ?_).trans_eq (add_halves ε)
  rw [norm_smul,Complex.norm_real,← dist_eq_norm,dist_comm]
  exact (mul_le_mul_of_nonneg_left (hu ξ p) dist_nonneg).trans_lt
    ((lt_div_iff₀ hb).mp ((ContinuousMap.dist_apply_le_dist ξ).trans_lt hdg))

#print axioms all_factors
end
end Phase
