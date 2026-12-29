import Place

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}

def remainder (σ : TupleFunctional) (p : IsPosSemidef (reflectionForm σ))
    (W : PositiveSpan) (k : ℕ) :=
  timeShift σ p k (TorusRedraw.Transfer.center (vacuum σ p) (posClass σ p W))

theorem projection (hr : HasReconstruction σ p) (W : PositiveSpan) (k : ℕ) :
    ‖remainder σ p W k‖^2 = (σ.spanExtension (pair W k)).re - ‖σ.spanExtension W.val‖^2 := by
  have d := dynamics hr
  rw [remainder,centered_norm d,Stage2.vacuum_mean hr,d.add,← d.symm,pairing hr]
  exact congrArg (fun z : ℝ => z - ‖σ.spanExtension W.val‖^2)
    (inner_self_eq_norm_sq (𝕜 := ℂ) _)

theorem rem_later (hr : HasReconstruction σ p) (W : PositiveSpan)
    {j k : ℕ} (h : j ≤ k) : ‖remainder σ p W k‖ ≤ ‖remainder σ p W j‖ := by
  apply le_of_sq_le_sq _ (norm_nonneg _)
  exact decreasing (dynamics hr) (TorusRedraw.Transfer.center (vacuum σ p)
    (posClass σ p W)) h

variable {S : CumulantFamily} {A : DecompositionData}

theorem small_remainder (h : Rich S) (ha : A.IsCanonical (centredOf S)) (W : PositiveSpan)
    {ε : ℝ} (he : 0 < ε) :
    ∃ k, ∀ ξ (p : IsPosSemidef (reflectionForm (A.comp ξ))),
      ‖remainder (A.comp ξ) p W k‖ < ε := by
  have hs := Excitation.unique h A ha
  induction W using span_rule generalizing ε with
  | hx X =>
    obtain ⟨C,_,hc⟩ := h.2.2
    obtain ⟨_,_,_,_,_,hp⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
    obtain ⟨k,hk⟩ := late_cluster C X (pow_pos he 2)
    refine ⟨k,fun ξ p => ?_⟩
    obtain ⟨_,hr,_⟩ := hs ξ
    have hb := hk _ (hs ξ) (hp A ha ξ).clustering
    apply lt_of_pow_lt_pow_left₀ 2 he.le
    rw [projection hr,pairing hr,orbit,← later_vector hr,norm_doublet hr]
    have hg : (A.comp ξ).spanExtension (posTupleVec X).val = (A.comp ξ X.val : ℂ) := by
      simp [posTupleVec,TupleFunctional.spanExtension,linearExtend_basisVec]
    rw [hg,Complex.norm_real,Real.norm_eq_abs,sq_abs]
    exact (abs_lt.mp hb).2
  | hz => exact ⟨0,fun ξ p => by simpa [remainder,TorusRedraw.Transfer.center] using he⟩
  | ha X Y hX hY =>
    obtain ⟨i,hi⟩ := hX (half_pos he)
    obtain ⟨j,hj⟩ := hY (half_pos he)
    refine ⟨max i j,fun ξ p => ?_⟩
    obtain ⟨_,hr,_⟩ := hs ξ
    have hu := (rem_later hr X (le_max_left i j)).trans_lt (hi ξ p)
    have hv := (rem_later hr Y (le_max_right i j)).trans_lt (hj ξ p)
    have heq : remainder (A.comp ξ) p (X+Y) (max i j) =
        remainder (A.comp ξ) p X (max i j) + remainder (A.comp ξ) p Y (max i j) := by
      simp only [remainder,TorusRedraw.Transfer.center,map_add,inner_add_right,add_smul]
      rw [add_sub_add_comm,map_add]
    rw [heq]
    exact (norm_add_le _ _).trans_lt ((add_lt_add hu hv).trans_eq (add_halves ε))
  | hs c X hX =>
    have hp : 0 < ‖c‖ + 1 := by positivity
    obtain ⟨k,hk⟩ := hX (div_pos he hp)
    refine ⟨k,fun ξ p => ?_⟩
    have heq : remainder (A.comp ξ) p (c • X) k = c • remainder (A.comp ξ) p X k := by
      simp only [remainder,TorusRedraw.Transfer.center,map_smul,inner_smul_right,mul_smul]
      rw [← smul_sub,map_smul]
    rw [heq,norm_smul]
    exact (mul_le_mul_of_nonneg_right (le_add_of_nonneg_right zero_le_one) (norm_nonneg _)).trans_lt
      ((lt_div_iff₀' hp).mp (hk ξ p))

#print axioms projection
#print axioms rem_later
#print axioms small_remainder
end
end Phase
