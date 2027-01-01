import Thermal.OddPath

namespace GapChain.Thermal
open Kernel MeasureTheory
noncomputable section
variable {I J X : Type*} {m : ℕ}
variable [TopologicalSpace X] [CompactSpace X] [MeasurableSpace X]
  [BorelSpace X] [SecondCountableTopology X]
variable (μ : Measure X) [IsProbabilityMeasure μ]
variable (K : I → PairFn X) (W : J → C(X,ℝ))

def fixedRing (w : OddIndex m → I) (v : OddIndex m → J) (r : X) :=
  ∫ z, ringProduct K w (Fin.cons r z) * pathWeight W v (Fin.cons r z)
    ∂copies μ (m+1+(m+1))

theorem split_fixed (w : OddIndex m → I) (v : OddIndex m → J) :
    Integrable (fixedRing μ K W w v) μ ∧
      weightedRing μ K W w v = ∫ r, fixedRing μ K W w v r ∂μ := by
  let F (q : OddIndex m → X) := ringProduct K w q * pathWeight W v q
  have hf : Continuous F := by
    refine Continuous.mul ?_ (pathWeight W v).continuous
    exact continuous_finsetProd _ (fun i _ => (K _).continuous.comp
      ((continuous_apply i).prodMk (continuous_apply _)))
  have hp := prepend_preserving (μ := μ) (m+1+(m+1))
  have hi : Integrable (fun p => F (prepend (m+1+(m+1)) p)) (μ.prod (copies μ (m+1+(m+1)))) :=
    hp.integrable_comp_of_integrable
      (hf.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
  have he : fixedRing μ K W w v = fun r =>
      ∫ z, F (prepend (m+1+(m+1)) (r,z)) ∂copies μ (m+1+(m+1)) := by
    funext r
    simp only [prepend_apply,F,fixedRing]
  rw [he]
  refine ⟨hi.integral_prod_left,?_⟩
  exact (hp.integral_comp' F).symm.trans (integral_prod _ hi)

theorem reflect_fixed (h : ∀ i, InCone (K i))
    (A B : Fin (m+1) → I) (a : I) (c d : Fin (m+1) → J) (j : J) (r : X) :
    fixedRing μ K W (oddWord A B a) (oddValues c d j) r =
      W j r * pathPair (copies μ (m+1)) (pathBond (Fin.last m) (K a))
        (oddHalf K A r * pathWeight W c) (oddHalf K B r * pathWeight W d) := by
  let e := (MeasurableEquiv.piCongrLeft (fun _ : CircleIndex m => X) (halfIndex m)).symm.trans
    (MeasurableEquiv.sumPiEquivProdPi (fun _ => X))
  have he : MeasurePreserving e (copies μ (m+1+(m+1)))
      ((copies μ (m+1)).prod (copies μ (m+1))) :=
    (measurePreserving_sumPiEquivProdPi (fun _ : Fin (m+1) ⊕ Fin (m+1) => μ)).comp
      ((measurePreserving_piCongrLeft (fun _ : CircleIndex m => μ) (halfIndex m)).symm _)
  let F (v : (Fin (m+1) → X) × (Fin (m+1) → X)) :=
    pathBond (Fin.last m) (K a) v *
      ((oddHalf K A r v.1 * pathWeight W c v.1) * (oddHalf K B r v.2 * pathWeight W d v.2))
  refine Eq.trans ?_ (congrArg (W j r * ·) (he.integral_comp' F))
  rw [← integral_const_mul]
  refine integral_congr_ae (ae_of_all _ fun z => ?_)
  have hy (i : Fin (m+1)) : z (Fin.natAdd (m+1) i) = (e z).2 i.rev := by
    change z (Fin.natAdd (m+1) i) = z (Fin.natAdd (m+1) i.rev.rev)
    rw [Fin.rev_rev]
  dsimp only [F]
  rw [odd_product K h A B a r z (e z).1 (e z).2 (fun _ => rfl) hy,
    odd_weight,path_weight_split W c d z (e z).1 (e z).2 (fun _ => rfl) hy]
  ring

theorem odd_reflection (h : ∀ i, InCone (K i)) (hw : ∀ j r, 0 ≤ W j r)
    (o : I) (hle : ∀ i, InCone (K o - K i))
    (A B : Fin (m+1) → I) (a : I) (c d : Fin (m+1) → J) (j : J) :
    2 * weightedRing μ K W (oddWord A B a) (oddValues c d j) ≤
      weightedRing μ K W (oddWord A A o) (oddValues c c j) +
      weightedRing μ K W (oddWord B B o) (oddValues d d j) := by
  obtain ⟨hi,he⟩ := split_fixed μ K W (oddWord A B a) (oddValues c d j)
  obtain ⟨hx,ex⟩ := split_fixed μ K W (oddWord A A o) (oddValues c c j)
  obtain ⟨hy,ey⟩ := split_fixed μ K W (oddWord B B o) (oddValues d d j)
  rw [he,ex,ey,← integral_const_mul,← integral_add hx hy]
  refine integral_mono (hi.const_mul _) (hx.add hy) (fun r => ?_)
  dsimp only
  rw [reflect_fixed μ K W h,reflect_fixed μ K W h,reflect_fixed μ K W h,
    mul_left_comm (2:ℝ),← mul_add]
  exact mul_le_mul_of_nonneg_left (path_pair_le _
    (cone_pull (atStep (Fin.last m)) (h a))
    (show InCone (pathBond (Fin.last m) (K o) - pathBond (Fin.last m) (K a))
      from cone_pull _ (hle a)) _ _) (hw j r)

#print axioms split_fixed
#print axioms reflect_fixed
#print axioms odd_reflection
end
end GapChain.Thermal
