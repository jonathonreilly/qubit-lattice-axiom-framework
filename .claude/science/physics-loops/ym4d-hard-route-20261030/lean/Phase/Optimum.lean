import Moments
import Component

/-! The best squared contraction factor is attained. A common
excitation separates it from zero, with no positive gap presumed. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

def Fast (τ : TupleFunctional) (q : ℝ) := ∀ Z, defect τ q Z 0 ≤ 0

def Best (A : DecompositionData) (q : ℝ) :=
  0 < q ∧ q ≤ 1 ∧ (∃ ξ, Fast (A.comp ξ) q) ∧
    ∀ u ∈ Set.Icc (0:ℝ) 1, (∃ ξ, Fast (A.comp ξ) u) → q ≤ u

variable {σ : TupleFunctional} {A : DecompositionData}

theorem fast_one (hs : HasUniqueVacuum σ) : Fast σ 1 := by
  obtain ⟨_,hr,_⟩ := hs
  intro Z
  rw [defect,zero_add,one_mul,sub_nonpos,readout hr,readout hr,orbit,orbit,Nat.cast_one,
    Nat.cast_zero,(dynamics hr).zero]
  exact pow_le_pow_left₀ (norm_nonneg _) ((dynamics hr).contraction 1 _) 2

theorem optimum (ha : A.IsCanonical σ) (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ))
    {Z : PositiveSpan} (hz : ∀ ξ, Excites (A.comp ξ) Z) :
    ∃ q, Best A q := by
  have := ha.compact
  have := ha.isProb
  have h : ∀ᵐ _ ∂A.law, True := Eventually.of_forall fun _ => trivial
  let I : Set (A.space × ℝ) := Set.univ ×ˢ Set.Icc 0 1
  let F (X : PositiveSpan) := {p : A.space × ℝ | defect (A.comp p.1) p.2 X 0 ≤ 0}
  have hf (X) : IsClosed (F X) :=
    isClosed_le (((average ha X 1).1.comp continuous_fst).sub
      (continuous_snd.mul ((average ha X 0).1.comp continuous_fst))) continuous_const
  have hi : IsCompact I := isCompact_univ.prod isCompact_Icc
  have hk : IsCompact (I ∩ ⋂ X, F X) := hi.inter_right (isClosed_iInter hf)
  have hn : (I ∩ ⋂ X, F X).Nonempty :=
    ⟨(h.exists.choose,1),⟨Set.mem_univ _,zero_le_one,le_rfl⟩,
      Set.mem_iInter.mpr (fast_one (hs _))⟩
  obtain ⟨⟨ξ,q⟩,⟨hi',hξ⟩,hl⟩ := hk.exists_isMinOn hn continuous_snd.continuousOn
  have hall := Set.mem_iInter.mp hξ
  have hq : Fast (A.comp ξ) q := hall
  have hp : 0 < q := by
    have e : obs (A.comp ξ) Z 1 ≤ q * obs (A.comp ξ) Z 0 := sub_nonpos.mp (hq Z)
    exact pos_of_mul_pos_left ((motion (hs ξ) (hz ξ) 1).1.trans_le e)
      (motion (hs ξ) (hz ξ) 0).1.le
  refine ⟨q,hp,hi'.2.2,⟨ξ,hq⟩,?_⟩
  rintro u hu ⟨x,hx⟩
  exact hl (show (x,u) ∈ I ∩ ⋂ X, F X from ⟨⟨Set.mem_univ x,hu⟩,Set.mem_iInter.mpr hx⟩)

theorem best_rates {S : CumulantFamily} (h : Rich S) (ha : A.IsCanonical (centredOf S))
    {q : ℝ} (hq : Best A q) {m : ℝ} (hm : 0 < m) :
    Trial (centredOf S) m ↔ q ≤ Real.exp (-m)^2 := by
  have hs := Excitation.unique h A ha
  rw [trial_iff h ha hm]
  constructor
  · rintro ⟨x,hx⟩
    have hu : Real.exp (-m)^2 ≤ 1 := by
      rw [sq,← Real.exp_add,Real.exp_le_one_iff]
      linarith
    exact hq.2.2.2 _ ⟨sq_nonneg _,hu⟩ ⟨x,(step_iff (hs x) hm).mp hx⟩
  · intro he
    obtain ⟨x,hx⟩ := hq.2.2.1
    refine ⟨x,(step_iff (hs x) hm).mpr fun Z => sub_nonpos.mpr ?_⟩
    have hn : 0 ≤ obs (A.comp x) Z 0 := by
      obtain ⟨_,hr,_⟩ := hs x
      rw [readout hr,orbit]
      exact sq_nonneg _
    exact (sub_nonpos.mp (hx Z)).trans (mul_le_mul_of_nonneg_right he hn)

theorem positive_iff {S : CumulantFamily} (h : Rich S) (ha : A.IsCanonical (centredOf S))
    {q : ℝ} (hq : Best A q) :
    (∃ m : ℝ, 0 < m ∧ ∃ ξ, HasMassGap (A.comp ξ) m) ↔ q < 1 := by
  constructor
  · rintro ⟨m,hm,hg⟩
    have he := (best_rates h ha hq hm).mp ((trial_iff h ha hm).mpr hg)
    apply he.trans_lt
    rw [sq,← Real.exp_add,Real.exp_lt_one_iff]
    linarith
  · intro hu
    have hm : 0 < -Real.log q / 2 := half_pos (neg_pos.mpr (Real.log_neg hq.1 hu))
    refine ⟨_,hm,(trial_iff h ha hm).mp ((best_rates h ha hq hm).mpr ?_)⟩
    rw [sq,← Real.exp_add,show -(-Real.log q / 2) + -(-Real.log q / 2) = Real.log q by ring,
      Real.exp_log hq.1]

#print axioms fast_one
#print axioms optimum
#print axioms best_rates
#print axioms positive_iff
end
end Phase
