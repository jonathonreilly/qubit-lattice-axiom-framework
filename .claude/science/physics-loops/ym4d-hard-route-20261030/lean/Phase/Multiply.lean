import Selection

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- A single finite test approximates the indicated vector in every
component to the same absolute tolerance. -/
def onTest (A : DecompositionData) (g : A.space → ℝ) (Z : PositiveSpan) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ Y : PositiveSpan, ∀ ξ (p : IsPosSemidef (reflectionForm (A.comp ξ))),
    ‖posClass (A.comp ξ) p Y - (g ξ : ℂ) • posClass (A.comp ξ) p Z‖ < ε

def Multiplies (A : DecompositionData) (g : A.space → ℝ) : Prop :=
  ∀ Z, onTest A g Z

variable {σ : TupleFunctional} {A : DecompositionData} {g f : A.space → ℝ}

theorem extend_upper (h : ∀ X : Upper, onTest A g (posTupleVec X)) : Multiplies A g := by
  intro Z
  induction Z using span_rule with
  | hx X => exact h X
  | hz => exact fun ε he => ⟨0,fun ξ p => by simpa using he⟩
  | ha X Y hX hY =>
    intro ε he
    obtain ⟨U,hU⟩ := hX _ (half_pos he)
    obtain ⟨V,hV⟩ := hY _ (half_pos he)
    refine ⟨U+V,fun ξ p => ?_⟩
    rw [map_add,map_add,smul_add,add_sub_add_comm]
    exact (norm_add_le _ _).trans_lt ((add_lt_add (hU ξ p) (hV ξ p)).trans_eq (add_halves ε))
  | hs c X hX =>
    intro ε he
    have hp : 0 < ‖c‖ + 1 := by positivity
    obtain ⟨U,hU⟩ := hX _ (div_pos he hp)
    refine ⟨c • U,fun ξ p => ?_⟩
    rw [map_smul,map_smul,smul_comm (g ξ : ℂ),← smul_sub,norm_smul]
    exact (mul_le_mul_of_nonneg_right (le_add_of_nonneg_right zero_le_one) (norm_nonneg _)).trans_lt
      ((lt_div_iff₀' hp).mp (hU ξ p))

theorem multiplies_const (A : DecompositionData) (c : ℝ) :
    Multiplies A (fun _ => c) := by
  exact fun Z ε he => ⟨(c:ℂ) • Z,fun ξ p => by simpa using he⟩

theorem multiplies_add (hf : Multiplies A f) (hg : Multiplies A g) :
    Multiplies A (fun ξ => f ξ + g ξ) := by
  intro Z ε he
  obtain ⟨Y,hY⟩ := hf Z _ (half_pos he)
  obtain ⟨U,hU⟩ := hg Z _ (half_pos he)
  refine ⟨Y+U,fun ξ p => ?_⟩
  rw [map_add,Complex.ofReal_add,add_smul,add_sub_add_comm]
  exact (norm_add_le _ _).trans_lt ((add_lt_add (hY ξ p) (hU ξ p)).trans_eq (add_halves ε))

theorem multiplies_mul (hf : Multiplies A f) (hg : Multiplies A g)
    {B : ℝ} (hb : 0 < B) (hu : ∀ ξ, |f ξ| ≤ B) :
    Multiplies A (fun ξ => f ξ * g ξ) := by
  intro Z ε he
  obtain ⟨Y,hY⟩ := hg Z _ (div_pos (half_pos he) hb)
  obtain ⟨U,hU⟩ := hf Y _ (half_pos he)
  refine ⟨U,fun ξ p => ?_⟩
  let T := posClass (A.comp ξ) p
  rw [Complex.ofReal_mul,mul_smul,← sub_add_sub_cancel _ ((f ξ:ℂ) • T Y),← smul_sub]
  apply lt_of_le_of_lt (norm_add_le _ _)
  refine (add_lt_add (hU ξ p) ?_).trans_eq (add_halves ε)
  rw [norm_smul,Complex.norm_real,Real.norm_eq_abs]
  exact (mul_le_mul_of_nonneg_right (hu ξ) (norm_nonneg _)).trans_lt ((lt_div_iff₀' hb).mp (hY ξ p))

theorem class_bound (ha : A.IsCanonical σ) (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ))
    (Z : PositiveSpan) :
    ∃ B : ℝ, 0 < B ∧ ∀ ξ (p : IsPosSemidef (reflectionForm (A.comp ξ))),
      ‖posClass (A.comp ξ) p Z‖ ≤ B := by
  have := ha.compact
  have := ha.isProb
  have ne : ∀ᵐ _ ∂A.law, True := Eventually.of_forall fun _ => trivial
  let f (ξ : A.space) := Real.sqrt (((A.comp ξ).spanExtension (pair Z 0)).re)
  have hc : Continuous f := (Complex.continuous_re.comp (barycenter ha (pair Z 0)).1).sqrt
  obtain ⟨x,_,hx⟩ := isCompact_univ.exists_isMaxOn
    ⟨ne.exists.choose,Set.mem_univ _⟩ hc.continuousOn
  refine ⟨f x + 1, add_pos_of_nonneg_of_pos (Real.sqrt_nonneg _) zero_lt_one, fun ξ p => ?_⟩
  obtain ⟨_,hr,_⟩ := hs ξ
  have he : f ξ = ‖posClass (A.comp ξ) p Z‖ := by
    unfold f
    rw [pairing hr,orbit,Nat.cast_zero,(dynamics hr).zero,Real.sqrt_sq (norm_nonneg _)]
  rw [← he]
  exact (hx (Set.mem_univ ξ)).trans (le_add_of_nonneg_right zero_le_one)

#print axioms extend_upper
#print axioms multiplies_const
#print axioms multiplies_add
#print axioms multiplies_mul
#print axioms class_bound
end
end Phase
