import PrepareNet
import PrepareAverages

/-! Locality of a finite time average is proved before compressing
in energy. The margin includes all partial sums of the time steps. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open StressCharge.Wightman.Pulse
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E}
  {u V r : ℝ} {D : ℕ} {x w : H} {B : Op H}

theorem jet_herm (T : HermitianScalarTheory H) (hr : 0 < r) (h : Herm B) (k : ℕ) :
    Herm (jet T r B k 0) := by
  induction k with
  | zero => exact h
  | succ k ih =>
    intro x y
    rw [jet,← inner_conj_symm _ y,average_inner T hr,average_inner T hr,
      ← Complex.coe_smul,← Complex.coe_smul,smul_eq_mul,smul_eq_mul,map_mul,Complex.conj_ofReal,
      ← integral_conj]
    congr 1
    apply MeasureTheory.integral_congr_ae
    filter_upwards with t
    rw [inner_conj_symm,translated]
    exact move_herm T _ ih _ x y

theorem translate_comm (T : HermitianScalarTheory H) (a : RealVec4) (A C : Op H)
    (h : Commute A (move T (-a) C)) : Commute (move T a A) C := by
  simpa only [move_add,add_neg_cancel,move_zero] using moved_comm T a h

theorem comm_average (hr : 0 < r) (C : Op H)
    (h : ∀ s ∈ Set.Icc (0:ℝ) r, Commute (orbit T B s) C) :
    Commute (Wightman.average T r B) C := by
  change Wightman.average T r B * C = C * Wightman.average T r B
  ext x
  let L := C.restrictScalars ℝ
  change Wightman.average T r B (C x) = L (Wightman.average T r B x)
  rw [Wightman.average,_root_.smul_apply,_root_.smul_apply,total_apply,total_apply,
    map_smul,← L.intervalIntegral_comp_comm ((orbit_cont T _ _).intervalIntegrable _ _)]
  congr 1
  apply intervalIntegral.integral_congr
  rw [Set.uIcc_of_le hr.le]
  intro s hs
  exact congrArg (fun Q : Op H => Q x) (h s hs).eq

theorem jet_inside (L : Room T u) (hr : 0 < r) (k : ℕ) (a : RealVec4)
    (h : ∀ s ∈ Set.Icc (0:ℝ) (k*r), Inside L (move T (a + time s) B)) :
    Inside L (move T a (jet T r B k 0)) := by
  induction k generalizing a with
  | zero =>
    have e : time 0 = 0 := by ext i; fin_cases i <;> simp [time]
    simpa only [jet,e,add_zero] using h 0 (by simp)
  | succ k ih =>
    intro C c
    rw [jet]
    apply translate_comm
    apply comm_average hr
    intro s hs
    have inside := ih (a + time s) (by
      intro t ht
      have l : time (s+t) = time s + time t := by ext i; fin_cases i <;> simp [time]
      rw [add_assoc,← l]
      apply h
      rw [Nat.cast_succ]
      constructor <;> linarith [hs.1,hs.2,ht.1,ht.2])
    rw [translated]
    simpa only [move_add,neg_add_cancel_left] using moved_comm T (-a) (inside C c)

theorem pulse_inside (N : VacuumNet T) (hu : 0 < u) (h : B ∈ N.ball (1/(2*u)))
    (D : ℕ) (a : RealVec4) (ha : ∀ j, |a j| ≤ 1/(4*u)) :
    Inside (N.room hu) (move T a (jet T (spanTime D u) B (count D) 0)) := by
  apply jet_inside _ (span_pos hu D)
  rw [show (count D : ℝ) * spanTime D u = 1/(16*u) by
    have := count_pos D
    unfold spanTime
    field_simp]
  exact N.inside hu h a ha

#print axioms jet_herm
#print axioms comm_average
#print axioms jet_inside
#print axioms pulse_inside
end StressCharge.Preparation
