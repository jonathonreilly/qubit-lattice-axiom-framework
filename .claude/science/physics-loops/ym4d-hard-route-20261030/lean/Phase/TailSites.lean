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

/-- The first singleton, with all later positions empty. -/
def pivot : (n : ℕ) → Slot (n+1)
  | 0 => (true,())
  | n+1 => (false,pivot n)

def omitFirst (a : ℕ → ℕ) (n : ℕ) := a (n+1)

theorem pivot_degree (n : ℕ) : degree (n+1) (pivot n) = 1 := by
  induction n with
  | zero => rfl
  | succ n ih => exact ih

theorem pivot_test (X : PositiveSpan) (a : ℕ → ℕ) (n : ℕ) :
    tower X a (n+1) (pivot n) = times (space (a 0)) emptyTest X := by
  induction n with
  | zero => rfl
  | succ n ih => exact ih

theorem split_mix {I : Type*} [Fintype I] (F : I → PositiveSpan) (X : PositiveSpan)
    (m : ℕ) (z : Bool × I → ℂ) :
    mixTest (extendFamily F X m) z =
      times (space m) (mixTest F (corner true z)) X + mixTest F (corner false z) := by
  unfold mixTest
  rw [Fintype.sum_prod_type,Fintype.sum_bool]
  simp only [extendFamily,corner,Bool.false_eq_true,if_false,if_true,map_sum,map_smul,
    LinearMap.sum_apply,LinearMap.smul_apply]

theorem tail_lift (X : PositiveSpan) (a : ℕ → ℕ) (n : ℕ) (z : Slot n → ℂ) :
    ∃ w : Slot (n+1) → ℂ, w (pivot n) = 0 ∧
      mixTest (tower X a (n+1)) w = mixTest (tower X (omitFirst a) n) z := by
  induction n with
  | zero =>
    let w : Bool × Unit → ℂ := fun i => if i.1 then 0 else z i.2
    refine ⟨w,rfl,?_⟩
    change mixTest (extendFamily (fun _ : Unit => emptyTest) X (a 0)) w =
      mixTest (fun _ : Unit => emptyTest) z
    rw [split_mix]
    simp [mixTest,corner,w]
  | succ n ih =>
    obtain ⟨u,hu,he⟩ := ih (corner true z)
    obtain ⟨v,hv,hf⟩ := ih (corner false z)
    let w : Bool × Slot (n+1) → ℂ := fun i => if i.1 then u i.2 else v i.2
    refine ⟨w,hv,?_⟩
    exact (split_mix (tower X a (n+1)) X (a (n+1)) w).trans
      ((congrArg₂ (fun M N : PositiveSpan => times (space (a (n+1))) M X + N) he hf).trans
        (split_mix (tower X (omitFirst a) n) X (a (n+1)) z).symm)

#print axioms pivot_degree
#print axioms pivot_test
#print axioms split_mix
#print axioms tail_lift
end
end Phase
