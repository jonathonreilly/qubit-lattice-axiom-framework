import PrepareFixed

/-! The nonvacuum part of a vector is approximable by a single spatial
difference. No spectral regularity in spatial momentum is required. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

theorem act_vac (T : HermitianScalarTheory H) (a : RealVec4) :
    act T a T.vacuum = T.vacuum := T.rep_vacuum _

include hE in
theorem spatial_difference (unique : T.UniqueVacuum) {r : ℝ} (hr : 0 < r) (z : H)
    {δ : ℝ} (hd : 0 < δ) :
    ∃ y, ‖(z - ⟪T.vacuum,z⟫_ℂ • T.vacuum) - (act T (Wightman.space r) y - y)‖ < δ := by
  let a := Wightman.space r
  let U := act T a
  let L := (U - 1).toLinearMap
  let R := LinearMap.range L
  have e (x : H) (hx : x ∈ Rᗮ) : U x = x := by
    have m (y : H) : ⟪y, act T (-a) x - x⟫_ℂ = 0 := by
      have k := (R.mem_orthogonal x).mp hx (L y) ⟨y,rfl⟩
      change ⟪act T a y - y,x⟫_ℂ = 0 at k
      rwa [inner_sub_left,act_dual,← inner_sub_right] at k
    have h := congrArg U (sub_eq_zero.mp (inner_self_eq_zero.mp (m _)))
    change act T a (act T (-a) x) = U x at h
    rw [← act_add,add_neg_cancel,act_zero] at h
    exact h.symm
  have m : z - ⟪T.vacuum,z⟫_ℂ • T.vacuum ∈ Rᗮᗮ := by
    rw [Submodule.mem_orthogonal]
    intro x hx
    obtain ⟨c,rfl⟩ := period_vacuum hE unique hr (e x hx)
    simp [inner_smul_left,inner_sub_right,inner_smul_right,inner_self_eq_norm_sq_to_K,
      T.norm_vacuum,mul_comm]
  rw [Submodule.orthogonal_orthogonal_eq_closure] at m
  have p : z - ⟪T.vacuum,z⟫_ℂ • T.vacuum ∈ closure (R : Set H) := m
  obtain ⟨_,⟨y,rfl⟩,hy⟩ := Metric.mem_closure_iff.mp p δ hd
  exact ⟨y,by rw [dist_eq_norm] at hy; exact hy⟩

#print axioms act_vac
#print axioms spatial_difference
end StressCharge.Preparation
