import Difference

/-! Uniform inverse-fourth-power bound on the measured squared
norm of every fixed test in the actual family of components. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}
    {A : DecompositionData} {C : SystemsWithFiveBounds.LimitConstants}

theorem local_bound (hr : HasReconstruction σ hp)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ) (X : Upper)
    {n : ℕ} (hn : 1 ≤ (n:ℝ)) (hu : C.clusterRadius (push TimeAxis.timeReflection X.val) X.val ≤ n) :
    (n:ℝ)^2 * sizeAt σ (posTupleVec X) (n+n+n) ≤
      Real.sqrt |C.clusterConst (push TimeAxis.timeReflection X.val) X.val| := by
  let T := timeShift σ hp
  let Ω := vacuum σ hp
  let u := posClass σ hp (posTupleVec X)
  let v := ((n:ℝ)+n) • timeBasisVec
  let b := TorusMetric.euclidNormVec v
  let X' := push TimeAxis.timeReflection X.val
  have hb : (n:ℝ) ≤ b := by
    apply le_trans _ (coord v)
    simp only [v,timeBasisVec,PeriodicLattice.coordVec,Pi.smul_apply,Pi.single_eq_same,
      smul_eq_mul,mul_one]
    exact (le_add_of_nonneg_right (by positivity)).trans (le_abs_self _)
  have hb' : 0 < b := lt_of_lt_of_le zero_lt_one (hn.trans hb)
  have he : orbit T (TorusRedraw.Transfer.center Ω u) n ≤
      C.clusterConst X' X.val * (b ^ 2)⁻¹ := by
    have hcl := (hc X' X.val v (hu.trans hb)).2
    rw [orbit,centered_norm (dynamics hr)]
    dsimp only [Ω,u,T]
    rw [matrix hr, (hr.1.2.2 X).2,NNReal.coe_add,NNReal.coe_natCast,Complex.ofReal_re,
      Complex.norm_real,Real.norm_eq_abs,sq_abs,sq]
    have hX : σ X' = σ X.val := reflected hr X
    rw [hX] at hcl
    exact (le_abs_self _).trans hcl
  have hd := (late (dynamics hr) u n).trans he
  rw [← div_eq_mul_inv] at hd
  have hh := (le_div_iff₀ (pow_pos hb' 2)).mp hd
  have ht := (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (Nat.cast_nonneg n) hb 2)
    (mul_nonneg (sq_nonneg (n:ℝ)) (show 0 ≤ orbit T (move T u) (n+n+n) from sq_nonneg _))).trans
      (hh.trans (le_abs_self _))
  apply le_of_sq_le_sq _ (Real.sqrt_nonneg _)
  rw [Real.sq_sqrt (abs_nonneg _),size_eq hr,mul_pow]
  change ((n:ℝ)^2)^2 * orbit T (move T u) (n+n+n) ≤ _
  calc
    _ = (n:ℝ)^2 * orbit T (move T u) (n+n+n) * (n:ℝ)^2 := by ring
    _ ≤ _ := ht

def Weighted (A : DecompositionData) (Z : PositiveSpan) (B : ℝ) : Prop :=
  ∀ ξ (k : ℕ), ((k:ℝ)+1)^2 * sizeAt (A.comp ξ) Z k ≤ B

theorem tuple_bound (ha : A.IsCanonical σ) (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ))
    (hc : ∀ ξ, SystemsWithFiveBounds.InverseSquareClustering C (A.comp ξ)) (X : Upper) :
    ∃ B : ℝ, 0 ≤ B ∧ Weighted A (posTupleVec X) B := by
  have := ha.compact
  have := ha.isProb
  have h : ∀ᵐ _ ∂A.law, True := Eventually.of_forall fun _ => trivial
  have hne : (Set.univ : Set A.space).Nonempty := ⟨h.exists.choose,Set.mem_univ _⟩
  let Z := posTupleVec X
  let X' := push TimeAxis.timeReflection X.val
  let R := max (C.clusterRadius X' X.val) 1
  let H := Real.sqrt |C.clusterConst X' X.val|
  have hH : 0 ≤ H := Real.sqrt_nonneg _
  have ht : Continuous fun x => sizeAt (A.comp x) Z 0 := (average ha Z 0).1.sqrt
  obtain ⟨y,_,hy⟩ := isCompact_univ.exists_isMaxOn hne ht.continuousOn
  let B := sizeAt (A.comp y) Z 0
  have hB : 0 ≤ B := Real.sqrt_nonneg _
  refine ⟨max ((3*(R+1))^2 * B) (36 * H), le_max_of_le_right (by positivity), ?_⟩
  intro ξ k
  let n := k / 3
  have hk : (k:ℝ)+1 ≤ 3*((n:ℝ)+1) := by
    exact_mod_cast (show k + 1 ≤ 3*(n+1) by unfold n; omega)
  rcases le_total R (n:ℝ) with hu | hu
  · have hr := (le_max_right _ _).trans hu
    obtain ⟨_,hd,_⟩ := hs ξ
    have he := local_bound hd (hc ξ) X hr ((le_max_left _ _).trans hu)
    have hl : (k:ℝ)+1 ≤ 6*n := by linarith only [hr,hk]
    apply le_max_of_le_right
    have hm := mul_le_mul (pow_le_pow_left₀ (by positivity) hl 2)
      (earlier (hs ξ) Z (show n+n+n ≤ k by unfold n; omega))
      (Real.sqrt_nonneg _) (sq_nonneg _)
    exact hm.trans (by
      rw [mul_pow,mul_assoc,show (6:ℝ)^2 = 36 by norm_num]
      exact mul_le_mul_of_nonneg_left he (by norm_num))
  · apply le_max_of_le_left
    have hl : (k:ℝ)+1 ≤ 3*(R+1) := by linarith only [hu,hk]
    exact mul_le_mul (pow_le_pow_left₀ (by positivity) hl 2)
      ((earlier (hs ξ) Z (Nat.zero_le k)).trans (hy (Set.mem_univ ξ))) (Real.sqrt_nonneg _)
      (sq_nonneg _)

theorem add_now (hs : HasUniqueVacuum σ) (X Y : PositiveSpan) (k : ℕ) :
    sizeAt σ (X+Y) k ≤ sizeAt σ X k + sizeAt σ Y k := by
  obtain ⟨_,hr,_⟩ := hs
  simp only [size_eq hr,pulse,map_add]
  exact norm_add_le _ _

theorem bounded (ha : A.IsCanonical σ) (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ))
    (hc : ∀ ξ, SystemsWithFiveBounds.InverseSquareClustering C (A.comp ξ)) (Z : PositiveSpan) :
    ∃ B : ℝ, 0 ≤ B ∧ Weighted A Z B := by
  induction Z using span_rule with
  | hx X => exact tuple_bound ha hs hc X
  | hz =>
    refine ⟨0,le_rfl,fun ξ k => ?_⟩
    obtain ⟨_,hr,_⟩ := hs ξ
    simp [size_eq hr,pulse]
  | ha X Y hX hY =>
    obtain ⟨B,hb,hb'⟩ := hX
    obtain ⟨D,hd,hd'⟩ := hY
    refine ⟨B+D,add_nonneg hb hd,fun ξ k => ?_⟩
    apply le_trans (mul_le_mul_of_nonneg_left (add_now (hs ξ) X Y k) (sq_nonneg _))
    rw [mul_add]
    exact add_le_add (hb' ξ k) (hd' ξ k)
  | hs c X hX =>
    obtain ⟨B,hb,hb'⟩ := hX
    refine ⟨‖c‖ * B,mul_nonneg (norm_nonneg _) hb,fun ξ k => ?_⟩
    have he : sizeAt (A.comp ξ) (c • X) k = ‖c‖ * sizeAt (A.comp ξ) X k := by
      obtain ⟨_,hr,_⟩ := hs ξ
      simp only [size_eq hr,pulse,map_smul,norm_smul]
    rw [he,mul_left_comm]
    exact mul_le_mul_of_nonneg_left (hb' ξ k) (norm_nonneg _)

#print axioms local_bound
#print axioms tuple_bound
#print axioms add_now
#print axioms bounded
end
end Phase
