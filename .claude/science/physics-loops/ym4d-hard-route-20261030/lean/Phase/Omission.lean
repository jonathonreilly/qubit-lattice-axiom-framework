import Degree
import TailSites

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
    {I : Type*} [Fintype I] {d : I → ℕ} {F : I → PositiveSpan}
    {X : PositiveSpan} {a : ℕ → ℕ}

theorem coefficient_distance (hr : HasReconstruction σ p) (h : ComparableAt σ X 0 d F)
    (i : I) (hi : d i = 1) (z : I → ℂ) (hz : z i = 0) :
    energy σ X 0 ≤ 2 * ‖posClass σ p (F i) - posClass σ p (mixTest F z)‖^2 := by
  classical
  let w : I → ℂ := Pi.single i (1:ℂ) + (-1:ℂ) • z
  have he : mixTest F w = F i + (-1:ℂ) • mixTest F z := by
    simp only [mixTest,w,Pi.add_apply,Pi.smul_apply,add_smul,Finset.sum_add_distrib,
      smul_eq_mul,mul_smul,Finset.smul_sum]
    congr 1
    rw [Fintype.sum_eq_single i]
    · simp
    intro j hj
    simp [hj]
  have hp : 0 ≤ energy σ X 0 := by rw [energy,pairing hr,orbit]; exact sq_nonneg _
  have hl : energy σ X 0 ≤ coeffWeight d (energy σ X 0) w := by
    have hg := Finset.single_le_sum (f := fun j => ‖w j‖^2 * energy σ X 0 ^ d j)
      (fun j _ => mul_nonneg (sq_nonneg _) (pow_nonneg hp _)) (Finset.mem_univ i)
    have hw : w i = 1 := by simp [w,hz]
    rw [hw,norm_one,one_pow,one_mul,hi,pow_one] at hg
    exact hg
  have hh := hl.trans (compare_block hr h w).1
  have eq : blockEnergy σ F 0 w = ‖posClass σ p (F i) - posClass σ p (mixTest F z)‖^2 := by
    rw [blockEnergy,energy,pairing hr,orbit,Nat.cast_zero,(dynamics hr).zero,
      he,map_add,map_smul,neg_one_smul,← sub_eq_add_neg]
  rwa [eq] at hh

theorem omitted_distance (hr : HasReconstruction σ p)
    (hc : ∀ n, ComparableAt σ X 0 (degree n) (tower X a n))
    (n : ℕ) (z : Slot n → ℂ) :
    energy σ X 0 ≤ 2 *
      ‖posClass σ p (times (space (a 0)) emptyTest X) -
        posClass σ p (mixTest (tower X (omitFirst a) n) z)‖^2 := by
  obtain ⟨w,hw,he⟩ := tail_lift X a n z
  have hh := coefficient_distance hr (hc (n+1)) _ (pivot_degree n) w hw
  rwa [pivot_test,he] at hh

#print axioms coefficient_distance
#print axioms omitted_distance
end
end Phase
