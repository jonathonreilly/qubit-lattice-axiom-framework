import Project

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {S : CumulantFamily} {A : DecompositionData}

theorem average_re (ha : A.IsCanonical (centredOf S)) (F : FormalSpan) :
    ∫ x, ((A.comp x).spanExtension F).re ∂A.law =
      ((centredOf S).spanExtension F).re := by
  have := ha.compact
  have := ha.isProb
  obtain ⟨hc,hi⟩ := barycenter ha F
  rw [← hi]
  exact integral_re (hc.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))

theorem integrable_re (ha : A.IsCanonical (centredOf S)) (F : FormalSpan) :
    Integrable (fun x => ((A.comp x).spanExtension F).re) A.law := by
  have := ha.compact
  have := ha.isProb
  exact (Complex.continuous_re.comp (barycenter ha F).1).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)

/-- The phase second moment is the greatest lower bound of the
unconditioned reflected squares of the placed real span. -/
theorem reflected_bounds (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (P : Placement) (F : FormalSpan) {b : ℝ} :
    (∀ k : ℕ, b ≤ ((centredOf S).spanExtension (pair (place P F) k)).re) ↔
      b ≤ ∫ x, ((A.comp x).spanExtension F).re^2 ∂A.law := by
  have := ha.compact
  have := ha.isProb
  obtain ⟨_,_,hc⟩ := h.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  let g (x : A.space) := ((A.comp x).spanExtension F).re^2
  let W := place P F
  have hi : Integrable g A.law :=
    ((Complex.continuous_re.comp (barycenter ha F).1).pow 2).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have heq (x : A.space) (p : IsPosSemidef (reflectionForm (A.comp x))) (k : ℕ) :
      ‖remainder (A.comp x) p W k‖^2 = ((A.comp x).spanExtension (pair W k)).re - g x := by
    obtain ⟨_,hr,_⟩ := Excitation.unique h A ha x
    have he := placed_mean (hp A ha x).symmetries.translate_inv P F
    rw [projection hr,show (A.comp x).spanExtension W.val = _ from he,
      Complex.norm_real,Real.norm_eq_abs,sq_abs]
  constructor
  · intro hall
    apply le_of_forall_pos_le_add
    intro ε hε
    obtain ⟨k,hk⟩ := small_remainder h ha W (Real.sqrt_pos.mpr hε)
    apply (hall k).trans
    have hb := average_re ha (pair W k)
    have he : (∫ _ : A.space, ε ∂A.law) = ε := by simp
    rw [← hb,← he,← integral_add hi (integrable_const _)]
    apply integral_mono (integrable_re ha _) (hi.add (integrable_const _))
    intro x
    obtain ⟨p,_,_⟩ := Excitation.unique h A ha x
    have hl := pow_le_pow_left₀ (norm_nonneg _) (hk x p).le 2
    rw [heq,Real.sq_sqrt hε.le] at hl
    exact sub_le_iff_le_add'.mp hl
  · intro hb k
    rw [← average_re ha]
    apply hb.trans
    apply integral_mono hi (integrable_re ha _)
    intro x
    obtain ⟨p,_,_⟩ := Excitation.unique h A ha x
    exact sub_nonneg.mp ((sq_nonneg _).trans_eq (heq x p k))

def checkWord (P : Placement) (m : ℝ) (Z : PositiveSpan) (k : ℕ) : FormalSpan :=
  pair (place P (basisVec SepTuple.nil - form Z (Real.exp (-m)^2))) k

theorem checkWord_bound (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (P : Placement) {m b : ℝ} (hm : 0 < m) :
    (∀ Z k, b ≤ ((centredOf S).spanExtension (checkWord P m Z k)).re) ↔
      b ≤ A.law.real (gapEvent A m) := by
  rw [← two_moments h ha hm]
  refine forall_congr' fun Z => ?_
  unfold checkWord
  rw [reflected_bounds h ha,residual,moment_eq ha]
  have hen (τ : TupleFunctional) : τ.spanExtension (basisVec SepTuple.nil) = 1 := by
    simp [TupleFunctional.spanExtension,linearExtend_basisVec,τ.map_nil]
  simp [hen,train]

#print axioms average_re
#print axioms integrable_re
#print axioms reflected_bounds
#print axioms checkWord_bound
end
end Phase
