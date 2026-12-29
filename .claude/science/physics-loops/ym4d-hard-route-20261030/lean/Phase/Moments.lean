import Powers
import Selection

/-! Mixed moments are taken in the scalar limit without reference
to any decomposition. All spacings go to infinity after that limit. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

def train (τ : TupleFunctional) (Y : List SepTuple) := (Y.map (fun Z => τ Z)).prod

def moments (σ : TupleFunctional) (W : FormalSpan) (b : ℝ) :
    ℕ → List SepTuple → ℝ
  | 0, Y => iteratedLimitAtInfinity σ.toFun SepTuple.nil Y Set.univ
  | n+1, Y => b * moments σ W b n Y -
      ∑ X ∈ W.support, (W X).re * moments σ W b n (X :: Y)

def form (Z : PositiveSpan) (r : ℝ) :=
  stencil Z 1 - (r : ℂ) • stencil Z 0

def Trial (σ : TupleFunctional) (m : ℝ) : Prop :=
  ∀ Z, Pass fun b n => moments σ (form Z (Real.exp (-m)^2)) b n []

variable {σ : TupleFunctional} {A : DecompositionData}

theorem form_eq (τ : TupleFunctional) (Z : PositiveSpan) (r : ℝ) :
    (τ.spanExtension (form Z r)).re = defect τ r Z 0 := by
  simp [form,defect,obs,Complex.mul_re]

theorem evaluate (τ : TupleFunctional) (W : FormalSpan) :
    (τ.spanExtension W).re = ∑ X ∈ W.support, (W X).re * τ X := by
  simp [TupleFunctional.spanExtension,linearExtend,Finsupp.linearCombination_apply,
    Finsupp.sum,smul_eq_mul,Complex.re_sum,Complex.mul_re]

theorem train_continuous (ha : A.IsCanonical σ) (Y : List SepTuple) :
    Continuous fun x => train (A.comp x) Y := by
  induction Y with
  | nil =>
    simp only [train,List.map_nil,List.prod_nil]
    exact continuous_const
  | cons X Y ih =>
    simp only [train,List.map_cons,List.prod_cons]
    exact (ha.continuous_comp X).mul ih

theorem moment_eq (ha : A.IsCanonical σ) (W : FormalSpan) (b : ℝ)
    (n : ℕ) (Y : List SepTuple) :
    moments σ W b n Y =
      ∫ x, (b - ((A.comp x).spanExtension W).re)^n * train (A.comp x) Y ∂A.law := by
  have := ha.compact
  have := ha.isProb
  induction n generalizing Y with
  | zero =>
    simpa [moments,train,TupleFunctional.map_nil] using (ha.integral_comp_prod SepTuple.nil Y).symm
  | succ n ih =>
    let g (x : A.space) := b - ((A.comp x).spanExtension W).re
    let f (Y : List SepTuple) (x : A.space) := g x ^ n * train (A.comp x) Y
    have hg : Continuous g := continuous_const.sub (Complex.continuous_re.comp (barycenter ha W).1)
    have hi (Y) : Integrable (f Y) A.law :=
      ((hg.pow n).mul (train_continuous ha Y)).integrable_of_hasCompactSupport
        (HasCompactSupport.of_compactSpace _)
    have he (x : A.space) : g x ^ (n+1) * train (A.comp x) Y =
        b * f Y x - ∑ X ∈ W.support, (W X).re * f (X::Y) x := by
      rw [pow_succ',mul_assoc (g x)]
      change g x * (g x ^ n * train (A.comp x) Y) = _
      conv_lhs =>
        lhs
        unfold g
        rw [evaluate]
      rw [sub_mul,Finset.sum_mul]
      refine congrArg (fun y : ℝ => b * f Y x - y) ?_
      apply Finset.sum_congr rfl
      intro X _
      simp only [f,train,List.map_cons,List.prod_cons]
      ring
    change moments σ W b (n+1) Y = ∫ x, g x ^ (n+1) * train (A.comp x) Y ∂A.law
    simp_rw [he]
    have hterm (X) (_ : X ∈ W.support) :
        Integrable (fun x => (W X).re * f (X::Y) x) A.law := (hi _).const_mul _
    rw [integral_sub ((hi Y).const_mul b) (integrable_finsetSum _ hterm),
      integral_const_mul, integral_finsetSum _ hterm, moments]
    simp_rw [ih,integral_const_mul]
    rfl

theorem trial_iff {S : CumulantFamily} (h : Rich S) (ha : A.IsCanonical (centredOf S))
    {m : ℝ} (hm : 0 < m) :
    Trial (centredOf S) m ↔ ∃ ξ, HasMassGap (A.comp ξ) m := by
  have := ha.compact
  have := ha.isProb
  rw [select h ha hm]
  unfold Trial
  refine forall_congr' fun Z => ?_
  let r := Real.exp (-m)^2
  have he (b n) : moments (centredOf S) (form Z r) b n [] =
      ∫ x, (b - defect (A.comp x) r Z 0)^n ∂A.law := by
    rw [moment_eq ha]
    simp [form_eq,train]
  change Pass (fun b n => moments (centredOf S) (form Z r) b n []) ↔ _
  simp_rw [he]
  apply detect (continuous_defect ha r Z 0)
  intro x s hxs hz
  obtain ⟨u,hus,ho,hxu⟩ := mem_nhds_iff.mp hxs
  have hx : x ∈ measureSupport A.law := by rw [ha.measureSupport_eq]; exact Set.mem_univ x
  exact hx ⟨u,⟨ho,measure_mono_null hus hz⟩,hxu⟩

#print axioms form_eq
#print axioms evaluate
#print axioms train_continuous
#print axioms moment_eq
#print axioms trial_iff
end
end Phase
