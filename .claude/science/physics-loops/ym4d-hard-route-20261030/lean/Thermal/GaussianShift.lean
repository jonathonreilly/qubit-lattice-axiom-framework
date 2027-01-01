import Thermal.RealPair

/-! Positivity of the difference of two translated Gaussian features.
The translation takes place in entry coordinates, with no change of
the group or its Haar measure. -/

namespace GapChain.Thermal
open Wilson Kernel Set
noncomputable section

variable {X : Type*} [TopologicalSpace X] [CompactSpace X]

abbrev DoubleCopy (X : Type*) := X × Fin 2
abbrev PairFn (X : Type*) [TopologicalSpace X] := C(X × X, ℝ)

def copyAt (i j : Fin 2) : C(X × X, DoubleCopy X × DoubleCopy X) :=
  ⟨fun z => ((z.1,i),(z.2,j)),by fun_prop⟩

def pullCopy (i j : Fin 2) : PairFn (DoubleCopy X) →L[ℝ] PairFn X := by
  let A : PairFn (DoubleCopy X) →ₗ[ℝ] PairFn X :=
    { toFun := fun q => q.comp (copyAt i j)
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  apply A.mkContinuous 1
  intro q
  rw [one_mul]
  exact (ContinuousMap.norm_le _ (norm_nonneg _)).2 fun z => q.norm_coe_le_norm _

def copyDiff (f : C(X, ℝ)) (q : PairFn (DoubleCopy X)) : PairFn X :=
  pullCopy 0 0 q - (f.comp ⟨Prod.snd,continuous_snd⟩) * pullCopy 0 1 q -
    (f.comp ⟨Prod.fst,continuous_fst⟩) * pullCopy 1 0 q + gram f * pullCopy 1 1 q

theorem copyDiff_apply (f : C(X, ℝ)) (q : PairFn (DoubleCopy X)) (x y : X) :
    copyDiff f q (x,y) =
      q ((x,0),(y,0)) - f y * q ((x,0),(y,1)) -
      f x * q ((x,1),(y,0)) + f x * f y * q ((x,1),(y,1)) := rfl

theorem copyDiff_gram (f : C(X, ℝ)) {q : PairFn (DoubleCopy X)}
    (h : q ∈ closure {p | FiniteGram p}) :
    copyDiff f q ∈ closure {p | FiniteGram p} := by
  have hc : Continuous (copyDiff f) := by unfold copyDiff; fun_prop
  apply (isClosed_closure.preimage hc).closure_subset_iff.mpr _ h
  intro r hr
  apply subset_closure
  change FiniteGram (copyDiff f r)
  change FiniteGram r at hr
  induction hr with
  | zero =>
    rw [show copyDiff f 0 = 0 by simp [copyDiff]]
    exact FiniteGram.zero
  | atom g =>
    let u : C(X, ℝ) := ⟨fun x => g (x,0) - f x * g (x,1),by fun_prop⟩
    have he : copyDiff f (gram g) = gram u := by
      ext ⟨x,y⟩
      rw [copyDiff_apply]
      simp only [gram,u,ContinuousMap.coe_mk]
      ring
    rw [he]
    exact FiniteGram.atom _
  | @add a b _ _ ha hb =>
    have he : copyDiff f (a+b) = copyDiff f a + copyDiff f b := by
      ext ⟨x,y⟩
      simp only [copyDiff_apply,ContinuousMap.add_apply]
      ring
    rw [he]
    exact ha.add hb

variable {I : Type*} [Fintype I] [DecidableEq I]

def liftedCoord (h : ℝ) (t : I → C(X, ℝ)) (j i : I) : C(DoubleCopy X, ℝ) :=
  ⟨fun z => t i z.1 + if i = j then h * (z.2.val:ℝ) else 0,by
    by_cases hi : i = j
    · simp only [if_pos hi]
      exact (by fun_prop : Continuous (fun z : DoubleCopy X => t i z.1)).add
        (continuous_const.mul ((continuous_of_discreteTopology
          (f := fun k : Fin 2 => (k.val:ℝ))).comp continuous_snd))
    · simp only [if_neg hi,add_zero]
      fun_prop⟩

def liftedScore (h : ℝ) (t : I → C(X, ℝ)) (j : I) :=
  ∑ i, gram (liftedCoord h t j i)

def coordDot (t : I → C(X, ℝ)) (x y : X) := ∑ i, t i x * t i y

omit [CompactSpace X] in
theorem liftedScore_apply (h : ℝ) (t : I → C(X, ℝ)) (j : I) (x y : X) (a b : Fin 2) :
    liftedScore h t j ((x,a),(y,b)) = coordDot t x y +
      (h*a.val * t j y + h*b.val * t j x + h^2*a.val * b.val) := by
  unfold liftedScore coordDot
  rw [ContinuousMap.sum_apply]
  have he : h*a.val * t j y + h*b.val * t j x + h^2*a.val * b.val =
      ∑ i, if i = j then h*a.val * t i y + h*b.val * t i x + h^2*a.val * b.val else 0 := by simp
  rw [he,← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [gram,liftedCoord,ContinuousMap.coe_mk]
  split_ifs <;> ring

#print axioms copyDiff_apply
#print axioms copyDiff_gram
#print axioms liftedScore_apply
end
end GapChain.Thermal
