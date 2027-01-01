import Thermal.SwapPair

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box} {k : PairFn (Slice R)}

theorem link_mean_cont {X : Type*} [TopologicalSpace X] [CompactSpace X]
    [FirstCountableTopology X] {F : X → SU2 → ℝ} (h : Continuous (Function.uncurry F)) :
    Continuous (fun x => ∫ g, F x g ∂linkHaar) :=
  (average linkHaar (ContinuousMap.id _) (⟨_,h⟩ : C(X × SU2, ℝ))).continuous

def copySide (f e : Edge R) (k : PairFn (Slice R)) (z : Slice R × Slice R)
    (h t : SU2) :=
  ∫ g, forwardPart (copyProduct f e k z h t g) (copyProduct f e k z t h g) ∂linkHaar

theorem side_cont (f e : Edge R) (k : PairFn (Slice R)) :
    Continuous (fun p : ((Slice R × Slice R) × SU2) × SU2 => copySide f e k p.1.1 p.1.2 p.2) := by
  have hf := rotate_continuous f
  unfold copySide
  refine link_mean_cont ?_
  have he := rotate_continuous e
  simp only [forwardPart,copyProduct,swappedInput,put,hideAt,ContinuousMap.coe_mk]
  fun_prop

theorem side_fixed (f e : Edge R) (k : PairFn (Slice R)) (z : Slice R × Slice R) :
    Continuous (Function.uncurry (copySide f e k z)) :=
  (side_cont f e k).comp (show Continuous (fun p : SU2 × SU2 => ((z,p.1),p.2)) by fun_prop)

theorem two_sides (f e : Edge R) (hk : StrictAmp k) (z : Slice R × Slice R) (h : SU2) :
    (k (put e h z) - recoupled f e k hk (put e h z))^2 * hidden e (front f k) z ^ 2 ≤
      ∫ t, copySide f e k z h t + copySide f e k z t h ∂linkHaar := by
  refine (conditional_square f e hk z h).trans_eq ?_
  refine integral_congr_ae (ae_of_all _ fun t => ?_)
  have hi (a b : SU2) :
      Integrable (fun g => forwardPart (copyProduct f e k z a b g) (copyProduct f e k z b a g))
        linkHaar := by
    have hf := rotate_continuous f
    exact Continuous.integrable_of_hasCompactSupport
      (by unfold forwardPart copyProduct swappedInput; fun_prop) (HasCompactSupport.of_compactSpace _)
  refine Eq.trans ?_ (integral_add (hi h t) (hi t h))
  exact integral_congr_ae (ae_of_all _ fun g => halves _ _)

def swapLoss (f e : Edge R) (k : PairFn (Slice R)) (z : Slice R × Slice R) :=
  twiceMean (copySide f e k z) / hidden e (front f k) z ^ 2

theorem swap_cont (f e : Edge R) (hk : StrictAmp k) : Continuous (swapLoss f e k) := by
  unfold swapLoss twiceMean
  refine Continuous.div ?_ ((hidden e (front f k)).continuous.pow 2)
    (fun z => (sq_pos_of_pos (hidden_pos e (front_pos f hk) z)).ne')
  refine link_mean_cont ?_
  exact link_mean_cont (F := fun p : (Slice R × Slice R) × SU2 =>
    copySide f e k p.1 p.2) (side_cont f e k)

#print axioms link_mean_cont
#print axioms side_cont
#print axioms side_fixed
#print axioms two_sides
#print axioms swap_cont
end
end GapChain.Thermal
