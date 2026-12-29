import Perturb

/-! Make one sequence of tests which works against all smaller factors.
Reserve enough norm for future additions so that every strict inequality
already obtained survives. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {A : DecompositionData} {S : CumulantFamily} {q : ℝ}

def Prepared (A : DecompositionData) (Z : ℕ → PositiveSpan) : Prop :=
  (∀ i, Weighted A (Z i) 1) ∧
  ∀ i j : ℕ, i ≤ j → Weighted A (Z j - Z i) ((1/2:ℝ)^i)

theorem initial (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ))
    {Z : ℕ → PositiveSpan} (hz : Prepared A Z) (i : ℕ) (ξ) :
    obs (A.comp ξ) (Z i) 0 ≤ 1 := by
  have hu : sizeAt (A.comp ξ) (Z i) 0 ≤ 1 := by simpa using hz.1 i ξ 0
  rw [← square (hs ξ)]
  exact pow_le_one₀ (Real.sqrt_nonneg _) hu

structure Stage (A : DecompositionData) where
  test : PositiveSpan
  budget : ℝ
  pos : 0 < budget
  room : ∀ ξ (k : ℕ), ((k:ℝ)+1)^2 * sizeAt (A.comp ξ) test k + budget ≤ 1

def target (q : ℝ) (n : ℕ) := q - q / ((n:ℝ)+2)

def Step (q : ℝ) (n : ℕ) (X Y : Stage A) : Prop :=
  Y.budget ≤ X.budget / 2 ∧
  (∀ ξ (j : ℕ), ((j:ℝ)+1)^2 * sizeAt (A.comp ξ) (Y.test-X.test) j + Y.budget ≤ X.budget) ∧
  ∃ k : ℕ, ∀ ξ, Real.sqrt (((n:ℝ)+2) * (target q n)^k) + Y.budget <
    sizeAt (A.comp ξ) Y.test k

theorem stage (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (hq : Best A q) (n : ℕ) (X : Stage A) : ∃ Y, Step q n X Y := by
  have hb : 0 < (n:ℝ)+2 := by positivity
  have hp : 0 < target q n := sub_pos.mpr ((div_lt_iff₀ hb).mpr (by
    nlinarith only [hq.1, Nat.cast_nonneg (α := ℝ) n]))
  have hu : target q n < q := sub_lt_self _ (div_pos hq.1 hb)
  have he := half_pos X.pos
  obtain ⟨W,k,hw,hk⟩ := perturb h ha hq hp hu X.test he hb
  let b := Real.sqrt (((n:ℝ)+2) * (target q n)^k)
  let e := min (X.budget/2) b
  have hl : e ≤ X.budget/2 := min_le_left _ _
  have hh : 0 < e := lt_min he (Real.sqrt_pos.mpr (mul_pos hb (pow_pos hp _)))
  have hs := Excitation.unique h A ha
  have room (ξ) (j : ℕ) : ((j:ℝ)+1)^2 * sizeAt (A.comp ξ) (X.test+W) j + e ≤ 1 := by
    have hh' := mul_le_mul_of_nonneg_left (add_now (hs ξ) X.test W j) (sq_nonneg ((j:ℝ)+1))
    linarith only [hh',X.room ξ j,hw ξ j,hl]
  refine ⟨⟨X.test+W,e,hh,room⟩,hl,?_,k,?_⟩
  · intro ξ j
    change ((j:ℝ)+1)^2 * sizeAt (A.comp ξ) (X.test + W - X.test) j + e ≤ X.budget
    rw [show X.test + W - X.test = W by abel]
    linarith only [hw ξ j,hl]
  · intro ξ
    change b + e < sizeAt (A.comp ξ) (X.test+W) k
    exact lt_of_le_of_lt (by linarith only [show e ≤ b from min_le_right _ _] :
      b + e ≤ 2 * b) (hk ξ)

theorem tail_size (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ)) {Y : ℕ → Stage A}
    (hy : ∀ i, Step q i (Y i) (Y (i+1))) (i j : ℕ) (hij : i ≤ j) (ξ) (k : ℕ) :
    ((k:ℝ)+1)^2 * sizeAt (A.comp ξ) ((Y j).test - (Y i).test) k + (Y j).budget ≤ (Y i).budget := by
  induction j, hij using Nat.le_induction with
  | base =>
    obtain ⟨_,hr,_⟩ := hs ξ
    rw [show (Y i).test - (Y i).test = 0 by abel]
    simp [size_eq hr,pulse]
  | succ j _ ih =>
    have hl := add_now (hs ξ) ((Y j).test - (Y i).test) ((Y (j+1)).test - (Y j).test) k
    rw [show (Y j).test - (Y i).test + ((Y (j+1)).test - (Y j).test) =
      (Y (j+1)).test - (Y i).test by abel] at hl
    linarith only [mul_le_mul_of_nonneg_left hl (sq_nonneg ((k:ℝ)+1)),ih,(hy j).2.1 ξ k]

theorem sequence (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hq : Best A q) :
    ∃ Z, Prepared A Z ∧ ∀ n : ℕ, ∃ k : ℕ, ∀ i : ℕ, n+1 ≤ i → ∀ ξ,
      ((n:ℝ)+2) * (target q n)^k < obs (A.comp ξ) (Z i) k := by
  have hs := Excitation.unique h A ha
  choose nextStage step using stage h ha hq
  let start : Stage A := ⟨0,1,zero_lt_one,fun ξ k => by
    obtain ⟨_,hr,_⟩ := hs ξ
    simp [size_eq hr,pulse]⟩
  let Y : ℕ → Stage A := Nat.rec start nextStage
  have hy (i : ℕ) : Step q i (Y i) (Y (i+1)) := step i (Y i)
  have hu (i : ℕ) : (Y i).budget ≤ (1/2:ℝ)^i := by
    induction i with
    | zero => exact le_of_eq (pow_zero _).symm
    | succ i ih =>
      rw [pow_succ]
      linarith only [ih,(hy i).1]
  refine ⟨fun i => (Y i).test,⟨?_,?_⟩,?_⟩
  · intro i ξ k
    exact le_of_add_le_of_nonneg_left ((Y i).room ξ k) (Y i).pos.le
  · intro i j hij ξ k
    exact (le_of_add_le_of_nonneg_left (tail_size hs hy i j hij ξ k) (Y j).pos.le).trans (hu i)
  · intro n
    obtain ⟨k,hk⟩ := (hy n).2.2
    refine ⟨k,fun i hi ξ => ?_⟩
    apply lt_of_not_ge
    intro he
    have hl : sizeAt (A.comp ξ) (Y i).test k ≤ _ := Real.sqrt_le_sqrt he
    have ht := tail_size hs hy (n+1) i hi ξ 0
    simp only [Nat.cast_zero,zero_add,one_pow,one_mul] at ht
    linarith only [hl,hk ξ,ht,(Y i).pos,
      variation (hs ξ) (Y (n+1)).test (Y i).test k]

#print axioms initial
#print axioms stage
#print axioms tail_size
#print axioms sequence
end
end Phase
