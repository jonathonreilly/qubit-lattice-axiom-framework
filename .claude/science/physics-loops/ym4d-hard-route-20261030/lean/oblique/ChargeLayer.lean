import ChargeAxis

/-! Compatible finite output cutoffs. Uniform time averages respect the
cutoffs, and every upward transition pays the energy separation. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

structure Layer (E : FourBorelSet → BddOp H) where
  op : ℝ → BddOp H
  coherent : ∀ u v, 0 < u → u ≤ v → ∀ x, E (low u) x = x →
    op u x = E (low u) (op v x)

def component (F : Corners E) (i : Fin 3) : Layer E where
  op u := F.field u i
  coherent u v hu h x hx := by rw [F.compress u v hu h i x,hx]

variable {a b r u v : ℝ} {k : ℕ} {x y : H}

include hE in
theorem nested (h : b ≤ u) (x : H) : E (low u) (E (low b) x) = E (low b) x :=
  subproject hE (fun _ hp => le_trans hp h) _

theorem norm_average (T : HermitianScalarTheory H) (hr : 0 < r) (B : BddOp H) :
    ‖average T r B‖ ≤ ‖B‖ := by
  apply ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg _)
  intro x
  rw [average,_root_.smul_apply,norm_smul,norm_inv,Real.norm_of_nonneg hr.le,total_apply,
    inv_mul_le_iff₀ hr]
  simpa only [sub_zero,abs_of_pos hr,mul_comm r] using integral_bound T B x 0 r

theorem norm_smoothed (T : HermitianScalarTheory H) (hr : 0 < r) (B : BddOp H)
    (k : ℕ) : ‖jet T r B k 0‖ ≤ ‖B‖ := by
  induction k with
  | zero => simp [jet]
  | succ _ ih => exact (norm_average T hr _).trans ih

include hE in
theorem coherent_jet (A : Layer E) (k : ℕ) (r : ℝ) (hu : 0 < u)
    (h : u ≤ v) (hx : E (low u) x = x) :
    jet T r (A.op u) k 0 x = E (low u) (jet T r (A.op v) k 0 x) := by
  induction k generalizing x with
  | zero => exact A.coherent u v hu h x hx
  | succ k ih =>
    let L := (E (low u)).restrictScalars ℝ
    have t : ∀ s, orbit T (jet T r (A.op u) k 0) s x =
        L (orbit T (jet T r (A.op v) k 0) s x) := by
      intro s
      rw [orbit_apply,orbit_apply,ih (by rw [← commute hE,hx]),commute hE]
      rfl
    change average T r _ x = L (average T r _ x)
    rw [average,average,_root_.smul_apply,_root_.smul_apply,total_apply,total_apply,
      map_smul,← L.intervalIntegral_comp_comm ((orbit_cont T _ x).intervalIntegrable _ _)]
    simp_rw [t]

include hE in
theorem smoothed_cross (B : BddOp H) (hb : 0 ≤ b) (h : b < u)
    (hr : 0 < r) (k : ℕ) :
    ‖cross E u b (jet T r B k 0)‖ ≤ 2 * (2/(r*(u-b)))^k * ‖B‖ := by
  have f := (filtered hE hb h _ k (step_jet T r B k)).trans (cross_cost hE _ _ _)
  apply le_of_mul_le_mul_left _ (pow_pos (sub_pos.mpr h) k)
  refine (f.trans (mul_le_mul_of_nonneg_left (norm_jet T r B hr k) (by norm_num))).trans_eq ?_
  have : 0 < u-b := sub_pos.mpr h
  rw [← div_div,div_pow (2/r)]
  field_simp

#print axioms nested
#print axioms norm_smoothed
#print axioms coherent_jet
#print axioms smoothed_cross
end StressCharge.Wightman
