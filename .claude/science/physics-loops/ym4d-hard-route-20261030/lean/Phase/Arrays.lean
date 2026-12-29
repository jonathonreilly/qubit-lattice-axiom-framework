import Tower

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- One test, one spacing sequence and one strict rate for all phases. -/
theorem common_products {S : CumulantFamily} {A : DecompositionData}
    (h : Rich S) (ha : A.IsCanonical (centredOf S)) :
    ∃ (X : PositiveSpan) (r : ℝ), 0 < r ∧ r < 1 ∧ ∃ a : ℕ → ℕ,
      StrictMono a ∧ (∀ n, FitsAt (tower X a n) X (a n)) ∧ ∀ n x, BlockBound (A.comp x) (tower X a n) (blank n) r ∧
        ComparableAt (A.comp x) X 0 (degree n) (tower X a n) ∧
        ComparableAt (A.comp x) X 1 (degree n) (tower X a n) ∧
        0 < energy (A.comp x) X 0 ∧ energy (A.comp x) X 1 < r * energy (A.comp x) X 0 := by
  have := ha.compact
  have := ha.isProb
  have ht : ∀ᵐ _ ∂A.law, True := Eventually.of_forall (fun _ => trivial)
  obtain ⟨x₀,_⟩ := ht.exists
  have : Nonempty A.space := ⟨x₀⟩
  obtain ⟨Z,hZ⟩ := common_test h
  have hx (x) := motion (Excitation.unique h A ha x) (hZ A ha x)
  obtain ⟨δ,r,hd,hr,hu,hf⟩ := uniform_margin
    (average ha Z 0).1 (average ha Z 1).1 (fun x => (hx x 1).1) (fun x => (hx x 0).2)
  obtain ⟨Y,hY⟩ := later_test (1+1) Z
  let X := Z + (-1:ℂ) • Y
  refine ⟨X,r,hr,hu,?_⟩
  choose p hw _ using Excitation.unique h A ha
  obtain ⟨_,_,hc⟩ := h.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  have he (x) : posClass (A.comp x) (p x) X =
      move (timeShift (A.comp x) (p x)) (posClass (A.comp x) (p x) Z) := by
    unfold X
    rw [map_add,map_smul,neg_one_smul,hY _ _ (hw x),← sub_eq_add_neg]
    rfl
  have ho (x) : ⟪vacuum (A.comp x) (p x),posClass (A.comp x) (p x) X⟫_ℂ = 0 := by
    rw [he]
    let v := posClass (A.comp x) (p x) Z
    change ⟪vacuum (A.comp x) (p x),v - timeShift (A.comp x) (p x) (1+1) v⟫_ℂ = 0
    rw [inner_sub_right,← (dynamics (hw x)).symm,(dynamics (hw x)).fixed,sub_self]
  have heq (x k) : energy (A.comp x) X k = obs (A.comp x) Z k := by
    rw [energy,pairing (hw x),he,readout (hw x)]
  have hn (x k) : 0 < energy (A.comp x) X k := (hx x k).1.trans_eq (heq x k).symm
  have hv (x) : energy (A.comp x) X 1 < r * energy (A.comp x) X 0 := by
    rw [heq,heq]
    linarith only [(hf x).2,mul_pos hr hd,hd]
  obtain ⟨a,hmono,hfit,hb⟩ := infinite_products ha hw (fun x => (hp A ha x).clustering) ho
    (fun x => hn x 0) (fun x => hn x 1) hv
  exact ⟨a,hmono,hfit,fun n x => ⟨(hb n x).1,(hb n x).2.1,(hb n x).2.2,hn x 0,hv x⟩⟩

#print axioms common_products
end
end Phase
