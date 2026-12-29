import Combine
import Final

/-! Either one phase passes all the inequalities, or one test
violates the inequality with a fixed margin in every phase. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {σ : TupleFunctional} {A : DecompositionData} {m : ℝ}

theorem step_iff (hs : HasUniqueVacuum σ) (hm : 0 < m) :
    HasMassGap σ m ↔ ∀ Z, defect σ (Real.exp (-m)^2) Z 0 ≤ 0 := by
  constructor
  · intro h Z
    simpa only [defect,zero_add,pow_one,sub_nonpos] using exp_readout h Z 1
  · intro h
    obtain ⟨hp,hr,hu⟩ := hs
    have hd : DenseRange (posClass σ hp) :=
      ReflectionPositivity.ReconstructionComplements.dense_range_posClass
        hilbertSpace_basic_facts.2.2.2.2.2.1
    refine ⟨hp,hr,from_moved (dynamics hr) hu hd hm (fun Z => ?_)⟩
    rw [← readout hr, ← readout hr]
    exact sub_nonpos.mp (h Z)

theorem continuous_defect (ha : A.IsCanonical σ) (r : ℝ) (Z : PositiveSpan) (k : ℕ) :
    Continuous fun x => defect (A.comp x) r Z k :=
  (average ha Z (k+1)).1.sub (continuous_const.mul (average ha Z k).1)

theorem obs_curved (hs : HasUniqueVacuum σ) (Z : PositiveSpan) (r : ℝ) :
    Curvature (obs σ Z) r := by
  obtain ⟨hp,hr,_⟩ := hs
  let T := timeShift σ hp
  have he : obs σ Z = orbit T (move T (posClass σ hp Z)) := funext (readout hr Z)
  rw [he]
  exact curved (dynamics hr) _ _

theorem witness {C : SystemsWithFiveBounds.LimitConstants}
    (ha : A.IsCanonical σ) (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ))
    (hc : ∀ ξ, SystemsWithFiveBounds.InverseSquareClustering C (A.comp ξ))
    (hm : 0 < m) (bad : ¬ ∃ ξ, HasMassGap (A.comp ξ) m) :
    ∃ (Z : PositiveSpan) (δ : ℝ), 0 < δ ∧ ∀ ξ,
      δ ≤ defect (A.comp ξ) (Real.exp (-m)^2) Z 0 := by
  classical
  have := ha.compact
  have := ha.isProb
  have : Nonempty A.space := by
    have h : ∀ᵐ _ ∂A.law, True := Eventually.of_forall fun _ => trivial
    exact ⟨h.exists.choose⟩
  let r := Real.exp (-m)^2
  let a (Z : PositiveSpan) (x : A.space) := obs (A.comp x) Z
  have hb (x) : ∃ Z, r * a Z x 0 < a Z x 1 := by
    by_contra! h
    exact bad ⟨x,(step_iff (hs x) hm).mpr fun Z => sub_nonpos.mpr (h Z)⟩
  have hn (Z x k) : 0 ≤ a Z x k := by
    obtain ⟨_,hr,_⟩ := hs x
    unfold a
    rw [readout hr,orbit]
    exact sq_nonneg _
  have ht (Z x) : Curvature (a Z x) r := obs_curved (hs x) Z r
  obtain ⟨s,k,hk⟩ := amplify (r := r) (by unfold r; positivity) a
    (fun Z i => (average ha Z i).1) hn ht hb
  let f (x : A.space) := ∑ Z ∈ s, defect (A.comp x) r Z k
  have hf : Continuous f := continuous_finsetSum _ fun Z _ => continuous_defect ha r Z k
  obtain ⟨x,_,hx⟩ := isCompact_univ.exists_isMinOn Set.univ_nonempty hf.continuousOn
  have hδ : 0 < f x / 2 := half_pos (hk x)
  obtain ⟨Y,hY⟩ := combine hs hc r k s _ hδ
  obtain ⟨Z,hZ⟩ := age r k Y
  refine ⟨Z,_,hδ,fun ξ => ?_⟩
  rw [hZ (A.comp ξ) (hs ξ)]
  have he : f x ≤ f ξ := hx (Set.mem_univ ξ)
  have he' : f ξ < defect (A.comp ξ) r Y k + f x / 2 := hY ξ
  change f x / 2 ≤ defect (A.comp ξ) r Y k
  linarith only [he,he']

theorem select {S : CumulantFamily} (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (hm : 0 < m) :
    (∃ ξ, HasMassGap (A.comp ξ) m) ↔
    ∀ Z, ∃ ξ, defect (A.comp ξ) (Real.exp (-m)^2) Z 0 ≤ 0 := by
  have hs := Excitation.unique h A ha
  constructor
  · rintro ⟨ξ,hξ⟩ Z
    exact ⟨ξ,(step_iff (hs ξ) hm).mp hξ Z⟩
  · intro hz
    by_contra bad
    obtain ⟨_,_,hc⟩ := h.2.2
    obtain ⟨_,_,_,_,_,hp⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
    obtain ⟨Z,δ,hδ,hZ⟩ := witness ha hs (fun ξ => (hp A ha ξ).clustering) hm bad
    obtain ⟨ξ,hξ⟩ := hz Z
    exact hδ.not_ge ((hZ ξ).trans hξ)

#print axioms step_iff
#print axioms continuous_defect
#print axioms obs_curved
#print axioms witness
#print axioms select
end
end Phase
