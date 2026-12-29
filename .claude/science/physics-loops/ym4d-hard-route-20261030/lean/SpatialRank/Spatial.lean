import Grid
import Mixing

/-! Off-diagonal control includes all finite time filters in PositiveSpan.
The cluster constants used here depend on the whole test. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}
    {C : SystemsWithFiveBounds.LimitConstants}

theorem component_le (a : Point) (t : ℝ≥0) :
    ‖a‖ ≤ TorusMetric.euclidNormVec ((t:ℝ) • timeBasisVec + embedSpatial a) := by
  let v := (t:ℝ) • timeBasisVec + embedSpatial a
  have hn (i : Fin 4) : |v i| ≤ TorusMetric.euclidNormVec v := by
    rw [TorusMetric.euclidNormVec, ← Real.sqrt_sq_eq_abs]
    exact Real.sqrt_le_sqrt (Finset.single_le_sum (f := fun j => v j ^ 2)
      (fun _ _ => sq_nonneg _) (Finset.mem_univ _))
  apply (pi_norm_le_iff_of_nonneg ((abs_nonneg _).trans (hn 0))).mpr
  intro i
  have he : v i.castSucc = a i := by
    change (t:ℝ) * timeBasisVec i.castSucc + embedSpatial a i.castSucc = _
    have hh : timeBasisVec i.castSucc = 0 := by
      fin_cases i <;> simp [timeBasisVec,PeriodicLattice.coordVec,TimeAxis.timeIdx]
    rw [hh,mul_zero,zero_add]
    fin_cases i <;> rfl
  rw [Real.norm_eq_abs,← he]
  exact hn _

def shiftedPair (σ : TupleFunctional) (p : IsPosSemidef (reflectionForm σ))
    (X Y : PositiveSpan) (a : Point) (t : ℝ≥0) :=
  ⟪posClass σ p X,timeShift σ p t (spaceShift σ p a (posClass σ p Y))⟫_ℂ

theorem tuple_error (hr : HasReconstruction σ p)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (X Y : Upper) (a : Point) (ha : 0 < ‖a‖)
    (hR : C.clusterRadius (push TimeAxis.timeReflection X.val) Y.val ≤ ‖a‖)
    (t : ℝ≥0) :
    let F := push TimeAxis.timeReflection X.val
    ‖shiftedPair σ p (posTupleVec X) (posTupleVec Y) a t -
      ((σ F * σ Y.val : ℝ) : ℂ)‖ ≤ |C.clusterConst F Y.val| * (‖a‖^2)⁻¹ := by
  intro F
  let v := (t:ℝ) • timeBasisVec + embedSpatial a
  have hl := component_le a t
  have he := hr.2.2.2 (posTupleVec X) (posTupleVec Y) t a
  rw [shiftedPair,he]
  simp only [posTupleVec,reflectConj,conjugation_basisVec,pushSpan_basisVec,formalMul_basisVec,
    TupleFunctional.spanExtension,linearExtend_basisVec,← Complex.ofReal_sub,Complex.norm_real,
    Real.norm_eq_abs]
  apply (hc F Y.val v (hR.trans hl)).2.trans
  exact (mul_le_mul_of_nonneg_right (le_abs_self _) (by positivity)).trans
    (mul_le_mul_of_nonneg_left ((inv_le_inv₀ (sq_pos_of_pos (ha.trans_le hl))
      (sq_pos_of_pos ha)).mpr (pow_le_pow_left₀ ha.le hl 2)) (abs_nonneg _))

def Controlled (C : SystemsWithFiveBounds.LimitConstants)
    (X Y : PositiveSpan) : Prop :=
  ∃ R B : ℝ, ∀ (σ : TupleFunctional) (p : IsPosSemidef (reflectionForm σ)),
    HasReconstruction σ p → SystemsWithFiveBounds.InverseSquareClustering C σ →
    ∀ (a : Point), 0 < ‖a‖ → R ≤ ‖a‖ → ∀ s t : ℝ≥0,
      ‖shiftedPair σ p X Y a s - shiftedPair σ p X Y a t‖ ≤ B * (‖a‖^2)⁻¹

set_option maxHeartbeats 900000 in
theorem control (C : SystemsWithFiveBounds.LimitConstants) (X Y : PositiveSpan) :
    Controlled C X Y := by
  induction X using Phase.span_rule with
  | hx P =>
    induction Y using Phase.span_rule with
    | hx Q =>
      let F := push TimeAxis.timeReflection P.val
      refine ⟨C.clusterRadius F Q.val,2 * |C.clusterConst F Q.val|,?_⟩
      intro σ p hr hc a ha hR s t
      have he := tuple_error hr hc P Q a ha hR
      rw [mul_assoc,two_mul,← sub_sub_sub_cancel_right _ _ ((σ F * σ Q.val : ℝ) : ℂ)]
      exact (norm_sub_le _ _).trans (add_le_add (he s) (he t))
    | hz => exact ⟨0,0,by simp [shiftedPair]⟩
    | ha Y Z hY hZ =>
      obtain ⟨R,B,h⟩ := hY
      obtain ⟨R',B',h'⟩ := hZ
      refine ⟨max R R',B+B',fun σ p hr hc a ha hl s t => ?_⟩
      simp only [shiftedPair,map_add,inner_add_right,add_sub_add_comm,add_mul]
      exact (norm_add_le _ _).trans (add_le_add (h σ p hr hc a ha (le_of_max_le_left hl) s t)
        (h' σ p hr hc a ha (le_of_max_le_right hl) s t))
    | hs c Y hY =>
      obtain ⟨R,B,h⟩ := hY
      refine ⟨R,‖c‖*B,fun σ p hr hc a ha hl s t => ?_⟩
      simp only [shiftedPair,map_smul,inner_smul_right,← mul_sub,norm_mul,mul_assoc]
      exact mul_le_mul_of_nonneg_left (h σ p hr hc a ha hl s t) (norm_nonneg _)
  | hz => exact ⟨0,0,by simp [shiftedPair]⟩
  | ha X Z hX hZ =>
    obtain ⟨R,B,h⟩ := hX
    obtain ⟨R',B',h'⟩ := hZ
    refine ⟨max R R',B+B',fun σ p hr hc a ha hl s t => ?_⟩
    simp only [shiftedPair,map_add,inner_add_left,add_sub_add_comm,add_mul]
    exact (norm_add_le _ _).trans (add_le_add (h σ p hr hc a ha (le_of_max_le_left hl) s t)
      (h' σ p hr hc a ha (le_of_max_le_right hl) s t))
  | hs c X hX =>
    obtain ⟨R,B,h⟩ := hX
    refine ⟨R,‖c‖*B,fun σ p hr hc a ha hl s t => ?_⟩
    simp only [shiftedPair,map_smul,inner_smul_left,← mul_sub,norm_mul,Complex.norm_conj,mul_assoc]
    exact mul_le_mul_of_nonneg_left (h σ p hr hc a ha hl s t) (norm_nonneg _)

#print axioms component_le
#print axioms tuple_error
#print axioms control
end
end SpatialRank
