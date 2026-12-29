import Compact

/-! Spatial translates in the calibrated phases. -/

open Filter
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open ReflectionPositivity.LatticeScalarProduct
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed

namespace Excitation
noncomputable section

def space (n : ℕ) : Fin 3 → ℝ := ![(n:ℝ),0,0]

theorem far (k : ℕ) (t : ℝ≥0) :
    Tendsto (fun n => TorusMetric.euclidNormVec
      ((t:ℝ) • timeBasisVec + embedSpatial (space n - space k))) atTop atTop := by
  have ht : Tendsto (fun n : ℕ => (n:ℝ) + -(k:ℝ)) atTop atTop :=
    tendsto_atTop_add_const_right _ _ tendsto_natCast_atTop_atTop
  refine tendsto_atTop_mono (fun n => ?_) ht
  let x := (t:ℝ) • timeBasisVec + embedSpatial (space n - space k)
  have h : |x 0| ≤ TorusMetric.euclidNormVec x := by
    rw [TorusMetric.euclidNormVec, ← Real.sqrt_sq_eq_abs]
    exact Real.sqrt_le_sqrt (Finset.single_le_sum (f := fun i => x i ^ 2)
      (fun _ _ => sq_nonneg _) (Finset.mem_univ _))
  apply le_trans _ h
  have he : x 0 = (n:ℝ) + -(k:ℝ) := by
    change (t:ℝ) * timeBasisVec 0 + ((n:ℝ) - (k:ℝ)) = _
    simp [timeBasisVec,PeriodicLattice.coordVec,TimeAxis.timeIdx,sub_eq_add_neg]
  rw [he]
  exact le_abs_self _

variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}

abbrev localState (σ : TupleFunctional) (hp : IsPosSemidef (reflectionForm σ)) (X : Upper) :=
  TorusRedraw.Transfer.center (vacuum σ hp) (posClass σ hp (posTupleVec X))

theorem ortho_local (hr : HasReconstruction σ hp) (X : Upper) :
    ⟪vacuum σ hp,localState σ hp X⟫_ℂ = 0 := by
  rw [localState,TorusRedraw.Transfer.center,inner_sub_right,inner_smul_right,
    inner_self_eq_norm_sq_to_K,hr.1.2.1]
  simp

theorem shift_ortho (hr : HasReconstruction σ hp) (a : Fin 3 → ℝ) {x : PhysicalSpace σ hp}
    (ho : ⟪vacuum σ hp,x⟫_ℂ = 0) : ⟪vacuum σ hp,spaceShift σ hp a x⟫_ℂ = 0 := by
  obtain ⟨W,hW⟩ := hr.2.2.1.2.2.2.1.isUnitary a
  have hz := hr.2.2.1.2.2.2.2.2.1 a
  rw [hW] at hz
  rw [hW,← hz,W.inner_map_map,ho]

theorem shift_norm (hr : HasReconstruction σ hp) (a : Fin 3 → ℝ) (x : PhysicalSpace σ hp) :
    ‖spaceShift σ hp a x‖ = ‖x‖ := by
  obtain ⟨W,hW⟩ := hr.2.2.1.2.2.2.1.isUnitary a
  rw [hW,W.norm_map]

theorem shift_pair (hr : HasReconstruction σ hp) (a b : Fin 3 → ℝ) (x y : PhysicalSpace σ hp) :
    ⟪spaceShift σ hp a x,spaceShift σ hp b y⟫_ℂ =
      ⟪x,spaceShift σ hp (b-a) y⟫_ℂ := by
  have hu := hr.2.2.1.2.2.2.1
  obtain ⟨W,hW⟩ := hu.isUnitary a
  have he : spaceShift σ hp b y = spaceShift σ hp a (spaceShift σ hp (b-a) y) := by
    rw [← mul_apply_eq_comp,← hu.map_add,add_comm a,sub_add_cancel]
  rw [he,hW,hW,W.inner_map_map]

theorem spatial_pair (hr : HasReconstruction σ hp) (X : Upper) (a : Fin 3 → ℝ) (t : ℝ≥0) :
    ⟪localState σ hp X,timeShift σ hp t (spaceShift σ hp a (localState σ hp X))⟫_ℂ =
      ((σ ((push TimeAxis.timeReflection X.val).juxt
        (push (translate ((t:ℝ) • timeBasisVec + embedSpatial a)) X.val)) -
      σ (push TimeAxis.timeReflection X.val) * σ X.val : ℝ) : ℂ) := by
  let x := posClass σ hp (posTupleVec X)
  let w := localState σ hp X
  let Ω := vacuum σ hp
  have h0 : ⟪Ω,timeShift σ hp t (spaceShift σ hp a w)⟫_ℂ = 0 := by
    rw [← (dynamics hr).symm,(dynamics hr).fixed]
    exact shift_ortho hr a (ortho_local hr X)
  have hb := hr.2.2.2 (posTupleVec X) (posTupleVec X) t a
  simp only [posTupleVec,reflectConj,conjugation_basisVec,pushSpan_basisVec,formalMul_basisVec,
    TupleFunctional.spanExtension,linearExtend_basisVec] at hb
  have he : ⟪w,timeShift σ hp t (spaceShift σ hp a w)⟫_ℂ =
      ⟪x,timeShift σ hp t (spaceShift σ hp a w)⟫_ℂ := by
    change ⟪x - ⟪Ω,x⟫_ℂ • Ω,timeShift σ hp t (spaceShift σ hp a w)⟫_ℂ = _
    rw [inner_sub_left,inner_smul_left,h0,mul_zero,sub_zero]
  rw [he]
  unfold w localState TorusRedraw.Transfer.center x
  rw [map_sub,map_smul,hr.2.2.1.2.2.2.2.2.1,map_sub,map_smul,(dynamics hr).fixed,
    inner_sub_right,inner_smul_right,(hr.1.2.2 X).1,(hr.1.2.2 X).2,reflected hr X,
    posTupleVec,hb,← Complex.ofReal_mul,← Complex.ofReal_sub]

theorem spatial_decay (hr : HasReconstruction σ hp) {C : SystemsWithFiveBounds.LimitConstants}
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ) (X : Upper) (t : ℝ≥0) (k : ℕ) :
    Tendsto (fun n => (⟪localState σ hp X,timeShift σ hp t
      (spaceShift σ hp (space n - space k) (localState σ hp X))⟫_ℂ).re) atTop (𝓝 0) := by
  let Y := push TimeAxis.timeReflection X.val
  let v (n : ℕ) := (t:ℝ) • timeBasisVec + embedSpatial (space n - space k)
  let b (n : ℕ) := TorusMetric.euclidNormVec (v n)
  have hb : Tendsto b atTop atTop := far k t
  have hl : Tendsto (fun n => C.clusterConst Y X.val * (b n ^ 2)⁻¹) atTop (𝓝 0) := by
    simpa [Function.comp_def,inv_pow]
      using ((tendsto_inv_atTop_zero.comp hb).pow 2).const_mul (C.clusterConst Y X.val)
  have ha := hb.eventually (eventually_ge_atTop (C.clusterRadius Y X.val))
  have hl' := hl.neg
  rw [neg_zero] at hl'
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hl' hl ?_ ?_
  · filter_upwards [ha] with n hn
    rw [spatial_pair hr,Complex.ofReal_re]
    exact (abs_le.mp (hc Y X.val (v n) hn).2).1
  · filter_upwards [ha] with n hn
    rw [spatial_pair hr,Complex.ofReal_re]
    exact (abs_le.mp (hc Y X.val (v n) hn).2).2

theorem time_space (hr : HasReconstruction σ hp) (a : Fin 3 → ℝ) (u : ℝ≥0)
    (x : PhysicalSpace σ hp) :
    timeShift σ hp u (spaceShift σ hp a x) = spaceShift σ hp a (timeShift σ hp u x) :=
  congrArg (fun f : PhysicalSpace σ hp →L[ℂ] PhysicalSpace σ hp => f x)
    (hr.2.2.1.2.2.2.2.1 a u).eq.symm

theorem shift_matrix (hr : HasReconstruction σ hp) (a b : Fin 3 → ℝ) (s t : ℝ≥0)
    (x : PhysicalSpace σ hp) :
    ⟪timeShift σ hp s (spaceShift σ hp a x),timeShift σ hp t (spaceShift σ hp b x)⟫_ℂ =
      ⟪x,timeShift σ hp (s+t) (spaceShift σ hp (b-a) x)⟫_ℂ := by
  have d := dynamics hr
  rw [d.symm,← d.add,time_space hr,shift_pair hr,← time_space hr]

theorem translates (hr : HasReconstruction σ hp) {C : SystemsWithFiveBounds.LimitConstants}
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ) {X : Upper}
    (he : Excites σ (posTupleVec X)) (t : ℝ≥0) :
    ¬ CompactStep (timeShift σ hp t) (vacuum σ hp) := by
  intro h
  let w := localState σ hp X
  let T := timeShift σ hp
  let U := spaceShift σ hp
  let y (n : ℕ) := T t (U (space n) w)
  have d := dynamics hr
  have hn : w ≠ 0 := fun hz => he hp hr ⟨_,sub_eq_zero.mp hz⟩
  have hpos : 0 < ‖T t w‖ := norm_pos_iff.mpr (survives d hr.2.1.2.2.1 hn t)
  obtain ⟨K,hK,hk⟩ := h ‖w‖
  refine escape y hpos (fun n => ?_) (fun k => ?_) hK (fun n => ?_)
  · unfold y T U
    rw [time_space hr]
    exact shift_norm hr _ _
  · simp only [y,T,U,shift_matrix hr]
    exact spatial_decay hr hc X (t+t) k
  · exact hk _ (shift_ortho hr (space n) (ortho_local hr X)) (shift_norm hr (space n) w).le

theorem noncompact {S : CumulantFamily} (hs : Rich S) :
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
      ∀ ξ, ∀ hp : IsPosSemidef (reflectionForm (A.comp ξ)), ∀ t : ℝ≥0,
        ¬ CompactStep (timeShift (A.comp ξ) hp t) (vacuum (A.comp ξ) hp) := by
  obtain ⟨X,hX⟩ := common_entry hs
  obtain ⟨_,_,hc⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,ha⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  intro A hA ξ hp t
  have hξ := ha A hA ξ
  obtain ⟨_,hr,_⟩ := hξ.reconstruction.conditions.2.2
  exact translates hr hξ.clustering (hX A hA ξ) t

#print axioms far
#print axioms ortho_local
#print axioms shift_ortho
#print axioms shift_norm
#print axioms shift_pair
#print axioms spatial_pair
#print axioms spatial_decay
#print axioms time_space
#print axioms shift_matrix
#print axioms translates
#print axioms noncompact
end
end Excitation
