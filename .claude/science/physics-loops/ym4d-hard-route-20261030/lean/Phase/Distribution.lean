import Weight
import ReadSign

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- Uses only the mixed functional. At each depth and test this
involves finitely many moments of words at iterated separation. -/
def statistic (σ : TupleFunctional) (m : ℝ) (Z : PositiveSpan) (a : ℝ) (n : ℕ) :=
  iterateRow (fun j => a^j * ((-1:ℝ)^j *
    moments σ (form Z (Real.exp (-m)^2)) 0 j [])) (n+1) 1

def ceilingAt (σ : TupleFunctional) (m b : ℝ) : Prop :=
  ∀ Z a, 0 < a → ∀ n, statistic σ m Z a n ≤ b

variable {S : CumulantFamily} {A : DecompositionData} {m b : ℝ}

theorem distribution (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hm : 0 < m) :
    ceilingAt (centredOf S) m b ↔ 1-b ≤ A.law.real (gapEvent A m) := by
  have := ha.compact
  have := ha.isProb
  have hc : A.law.real (gapEvent A m)ᶜ = 1 - A.law.real (gapEvent A m) := by
    rw [measureReal_compl (gap_closed h ha hm).measurableSet]
    simp [Measure.real]
  rw [show 1-b ≤ A.law.real (gapEvent A m) ↔ A.law.real (gapEvent A m)ᶜ ≤ b by
    rw [hc]; constructor <;> intro hh <;> linarith, weight h ha hm]
  unfold ceilingAt
  refine forall_congr' fun Z => ?_
  let r := Real.exp (-m)^2
  let M (j : ℕ) := (-1:ℝ)^j * moments (centredOf S) (form Z r) 0 j []
  have he (j : ℕ) : M j = ∫ x, (defect (A.comp x) r Z 0)^j ∂A.law := by
    unfold M
    rw [moment_eq ha,← integral_const_mul]
    apply integral_congr_ae
    filter_upwards with x
    simp [train,form_eq,← mul_pow]
  exact (read_sign (continuous_defect ha r Z 0) he).symm

theorem gap_measure_eq (h : Rich S) (ha : A.IsCanonical (centredOf S))
    {B : DecompositionData} (hb : B.IsCanonical (centredOf S)) (hm : 0 < m) :
    A.law.real (gapEvent A m) = B.law.real (gapEvent B m) := by
  have eq (c : ℝ) := (distribution (b := c) h ha hm).symm.trans (distribution h hb hm)
  apply le_antisymm
  · simpa using (eq (1 - A.law.real (gapEvent A m))).mp (by simp)
  · simpa using (eq (1 - B.law.real (gapEvent B m))).mpr (by simp)

theorem positive_weight (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hm : 0 < m) :
    (∃ b < 1, ceilingAt (centredOf S) m b) ↔ 0 < A.law.real (gapEvent A m) := by
  constructor
  · rintro ⟨b,hb,hc⟩
    exact (sub_pos.mpr hb).trans_le ((distribution h ha hm).mp hc)
  · intro hp
    exact ⟨_,sub_lt_self 1 hp,(distribution h ha hm).mpr (by simp)⟩

theorem together (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hm : 0 < m)
    {P : A.space → Prop} (hp : ∀ᵐ x ∂A.law, P x)
    (hc : ∃ b < 1, ceilingAt (centredOf S) m b) :
    ∃ x, HasMassGap (A.comp x) m ∧ P x := by
  have he := (positive_weight h ha hm).mp hc
  by_contra! bad
  have hz : A.law (gapEvent A m) = 0 := measure_mono_null
    (show gapEvent A m ⊆ {x | ¬ P x} from fun x hx => bad x hx) (ae_iff.mp hp)
  simp [Measure.real,hz] at he

#print axioms distribution
#print axioms gap_measure_eq
#print axioms positive_weight
#print axioms together
end
end Phase
