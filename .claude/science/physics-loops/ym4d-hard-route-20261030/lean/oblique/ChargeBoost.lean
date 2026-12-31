import Reconstruction.MinkowskiSpace.WightmanTheoriesOfOneHermitianScalarField
import Reconstruction.MinkowskiSpace.ConeTubeAndLorentzGroupProof

/-! One spatial direction suffices. The displacement in the proof diverges,
but strong continuity is used only for boosts of a *fixed* vector. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

open ConeTubeLorentz

def space (x : ℝ) : RealVec4 := ![0,x,0,0]
def time (t : ℝ) : RealVec4 := ![t,0,0,0]

def boost (b : ℝ) : PoincareElt :=
  ⟨(0, realBoostMatrix spaceAxisOne b), Set.mk_mem_prod (Set.mem_univ _)
    (mem_restrictedLorentz_of_mapsFutureCone (toComplexMatrix_realBoostMatrix_mem _ _)
      (det_realBoostMatrix _ _) (mapsFutureCone_realBoostMatrix _ _))⟩

theorem cont_boost : Continuous boost := by
  have m : Continuous fun b => realBoostMatrix spaceAxisOne b := by
    apply continuous_matrix
    intro i j
    fin_cases i <;> fin_cases j <;>
      simp [realBoostMatrix, boostEntries, spaceAxisOne] <;> fun_prop
  exact (continuous_const.prodMk m).subtype_mk _

variable (T : HermitianScalarTheory H)

theorem rep_zero (v : H) : T.rep (boost 0) v = v := by
  apply (T.rep (boost 0)).injective
  have h := T.rep_mul (boost 0) (boost 0) (boost 0)
    (by simp [boost, poincareMul, realBoostMatrix_zero])
  exact (congrArg (fun U : H ≃ₗᵢ[ℂ] H => U v) h).symm

theorem rep_add (x y : RealVec4) (v : H) :
    T.rep (pureTranslation (x+y)) v =
    T.rep (pureTranslation x) (T.rep (pureTranslation y) v) :=
  congrArg (fun U : H ≃ₗᵢ[ℂ] H => U v)
    (T.rep_mul _ _ _ (by simp [pureTranslation,poincareMul]))

theorem tilted (b x : ℝ) (v : H) :
    T.rep (pureTranslation (time (Real.sinh b*x) + space (Real.cosh b*x)))
      (T.rep (boost b) v) = T.rep (boost b) (T.rep (pureTranslation (space x)) v) := by
  have e : realBoostMatrix spaceAxisOne b *ᵥ space x =
      time (Real.sinh b*x) + space (Real.cosh b*x) := by
    ext i
    fin_cases i <;>
      simp [realBoostMatrix,boostEntries,spaceAxisOne,space,time,mulVec,
        dotProduct,Fin.sum_univ_four]
  let g : PoincareElt := ⟨(time (Real.sinh b*x) + space (Real.cosh b*x),
    realBoostMatrix spaceAxisOne b), Set.mk_mem_prod (Set.mem_univ _) (boost b).2.2⟩
  have h := (T.rep_mul (pureTranslation (time (Real.sinh b*x) + space (Real.cosh b*x))) (boost b) g
    (by simp [g,poincareMul,pureTranslation,boost])).symm.trans
      (T.rep_mul (boost b) (pureTranslation (space x)) g
        (by simp [g,poincareMul,pureTranslation,boost,e]))
  exact congrArg (fun U : H ≃ₗᵢ[ℂ] H => U v) h

theorem fixed_time (v : H) (h : ∀ x, T.rep (pureTranslation (space x)) v = v)
    (t : ℝ) : T.rep (pureTranslation (time t)) v = v := by
  by_contra ne
  have p := dist_pos.mpr ne
  have c := ((T.rep_continuous v).comp cont_boost).continuousAt (x := 0)
  have l : Tendsto (fun b => T.rep (boost b) v) (𝓝[>] 0) (𝓝 v) := by
    simpa only [Function.comp_def,rep_zero] using
      (tendsto_nhdsWithin_of_tendsto_nhds (s := Set.Ioi 0) c.tendsto)
  have right : ∀ᶠ b : ℝ in 𝓝[>] 0, 0 < b := self_mem_nhdsWithin
  obtain ⟨b,hb,d⟩ := (right.and
    (Metric.tendsto_nhds.mp l _ (half_pos p))).exists
  let x := t / Real.sinh b
  let a := time t + space (Real.cosh b*x)
  have hx : Real.sinh b*x = t := mul_div_cancel₀ _ (Real.sinh_pos_iff.mpr hb).ne'
  have q := tilted T b x v
  rw [hx,h] at q
  have r := rep_add T (time t) (space (Real.cosh b*x)) v
  rw [h] at r
  have u := dist_triangle (T.rep (pureTranslation a) v) (T.rep (boost b) v) v
  have k := (T.rep (pureTranslation a)).dist_map v (T.rep (boost b) v)
  change T.rep (pureTranslation a) _ = _ at q
  change T.rep (pureTranslation a) _ = _ at r
  rw [q,r,dist_comm v] at k
  rw [r,k] at u
  linarith

#print axioms cont_boost
#print axioms tilted
#print axioms fixed_time
end StressCharge.Wightman
