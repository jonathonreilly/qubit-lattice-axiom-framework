import Block

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

def emptyTest : PositiveSpan := posTupleVec ⟨SepTuple.nil,by simp [supportedIn,SepTuple.nil]⟩

variable {I : Type*} {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}

theorem product_empty (a : Fin 3 → ℝ) (Y : PositiveSpan) :
    times a Y emptyTest = Y := by
  induction Y using span_rule with
  | hz => simp
  | ha U V hu hv => simp only [map_add,LinearMap.add_apply,hu,hv]
  | hs c U hu => simp only [map_smul,LinearMap.smul_apply,hu]
  | hx Y =>
    apply Subtype.ext
    refine (times_exists a _ _).choose_spec.trans ?_
    simp only [posTupleVec,emptyTest,pushSpan_basisVec,formalMul_basisVec]
    have he : push (translate (embedSpatial a)) SepTuple.nil = SepTuple.nil := by
      apply Subtype.ext
      rw [push_translate_val]
      rfl
    have hc : Y.val.Composable SepTuple.nil := by simp [SepTuple.Composable,SepTuple.nil]
    rw [he]
    apply congrArg basisVec
    apply Subtype.ext
    rw [SepTuple.juxt_val hc]
    exact List.append_nil _

def extendFamily (F : I → PositiveSpan) (X : PositiveSpan) (n : ℕ)
    (i : Bool × I) : PositiveSpan :=
  if i.1 then times (space n) (F i.2) X else F i.2

theorem new_factor (hr : HasReconstruction σ p) {X : PositiveSpan}
    (hX : ⟪vacuum σ p,posClass σ p X⟫_ℂ = 0) (k : ℕ) (a b : Bool) :
    elem σ p (k+k) (if a then X else emptyTest) (if b then X else emptyTest) =
      if a = b then (if a then (energy σ X k : ℂ) else 1) else 0 := by
  have he : posClass σ p emptyTest = vacuum σ p := rfl
  have d := dynamics hr
  cases a <;> cases b
  · simp [elem,he,d.fixed,inner_self_eq_norm_sq_to_K,d.unit]
  · simp only [Bool.false_eq_true,if_false,if_true,elem,he]
    rw [← d.symm,d.fixed,hX]
  · simp only [Bool.false_eq_true,Bool.true_eq_false,if_false,if_true,elem,he,d.fixed]
    rw [← inner_conj_symm,hX,map_zero]
  · exact elem_square hr X k

theorem entry_limit {C : SystemsWithFiveBounds.LimitConstants}
    {τ : ℕ → TupleFunctional} {b : ∀ n, IsPosSemidef (reflectionForm (τ n))}
    (hr : HasReconstruction σ p) (hr' : ∀ n, HasReconstruction (τ n) (b n))
    (hs : ∀ n, (τ n).IsPermInvariant)
    (hc : ∀ n, SystemsWithFiveBounds.InverseSquareClustering C (τ n))
    (ht' : ∀ W : SepTuple, Tendsto (fun n => τ n W) atTop (𝓝 (σ W)))
    {m : ℕ → ℕ} (hm : Tendsto m atTop atTop)
    {X : PositiveSpan} (hX : ⟪vacuum σ p,posClass σ p X⟫_ℂ = 0)
    (F : I → PositiveSpan) (k : ℕ) (i j : Bool × I) :
    Tendsto (fun n => entry (τ n) (b n) k (extendFamily F X (m n)) i j) atTop
      (𝓝 (doubleGram (entry σ p k F) (energy σ X k) i j)) := by
  have ht := product_seq hr hr' hs hc ht' hm (k+k) (F i.2) (if i.1 then X else emptyTest)
    (F j.2) (if j.1 then X else emptyTest)
  rw [new_factor hr hX] at ht
  have he (n : ℕ) (l : Bool × I) :
      times (space n) (F l.2) (if l.1 then X else emptyTest) = extendFamily F X n l := by
    unfold extendFamily
    split <;> simp [product_empty]
  simp_rw [he] at ht
  exact ht

#print axioms product_empty
#print axioms new_factor
#print axioms entry_limit
end
end Phase
