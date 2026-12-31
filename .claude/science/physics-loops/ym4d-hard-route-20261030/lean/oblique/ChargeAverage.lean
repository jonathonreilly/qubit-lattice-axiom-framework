import ChargeBoundary

/-! Iterated uniform time averages. Every derivative removes one
average and replaces it by a difference of two translates. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable (T : HermitianScalarTheory H) (r : ℝ)

def average (B : BddOp H) : BddOp H := r⁻¹ • total T B r
def edge (B : BddOp H) : BddOp H := r⁻¹ • (orbit T B r - B)

theorem tick_smul (t c : ℝ) (x : H) : tick T t (c • x) = c • tick T t x :=
  map_smul (((tick T t).toContinuousLinearEquiv : H →L[ℂ] H).restrictScalars ℝ) c x

theorem step_average (B : BddOp H) : Step T (average T r B) (edge T r B) := by
  intro x
  have v := (step_total T B r x).const_smul (r⁻¹)
  convert v using 1
  · ext1 t
    simp only [average,Pi.smul_apply,_root_.smul_apply,tick_smul,smul_sub]
  · rfl

theorem step_edge {B D : BddOp H} (h : Step T B D) :
    Step T (edge T r B) (edge T r D) := by
  intro x
  let U := ((tick T r).toContinuousLinearEquiv : H →L[ℂ] H).restrictScalars ℝ
  have v := U.hasFDerivAt.comp_hasDerivAt 0 (h (tick T (-r) x))
  have q : HasDerivAt (fun t => tick T t (orbit T B r x) - orbit T B r (tick T t x))
      (orbit T D r x) 0 := by
    convert v using 1
    · ext1 t
      change _ = tick T r (tick T t (B (tick T (-r) x)) - B (tick T t (tick T (-r) x)))
      simp only [map_sub,orbit_apply,tick_add,add_comm t]
    · rfl
  have e := (q.sub (h x)).const_smul (r⁻¹)
  convert e using 1
  · ext1 t
    simp only [edge,_root_.smul_apply,_root_.sub_apply,tick_smul,map_sub,Pi.smul_apply,
      Pi.sub_apply,smul_sub]
    abel
  · rfl

theorem edge_norm (hr : 0 < r) (B : BddOp H) :
    ‖edge T r B‖ ≤ (2/r)*‖B‖ := by
  rw [edge,norm_smul,norm_inv,Real.norm_of_nonneg hr.le]
  have k : ‖orbit T B r‖ ≤ ‖B‖ :=
    ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg _) (orbit_bound T B r)
  apply (mul_le_mul_of_nonneg_left
    ((norm_sub_le _ _).trans (add_le_add_left k ‖B‖)) (inv_nonneg.mpr hr.le)).trans
  exact le_of_eq (by ring)

def jet (B : BddOp H) : ℕ → ℕ → BddOp H
  | 0, _ => B
  | k+1, 0 => average T r (jet B k 0)
  | k+1, j+1 => edge T r (jet B k j)

variable (B : BddOp H)

theorem step_jet (k j : ℕ) (hj : j < k) :
    Step T (jet T r B k j) (jet T r B k (j+1)) := by
  induction k generalizing j with
  | zero => omega
  | succ k ih =>
    cases j with
    | zero => rw [jet,jet]; exact step_average _ _ _
    | succ j => rw [jet,jet]; exact step_edge T r (ih _ (by omega))

theorem norm_jet (hr : 0 < r) (k : ℕ) :
    ‖jet T r B k k‖ ≤ (2/r)^k * ‖B‖ := by
  induction k with
  | zero => simp [jet]
  | succ k ih =>
    rw [jet,pow_succ',mul_assoc]
    exact (edge_norm T r hr _).trans (mul_le_mul_of_nonneg_left ih (by positivity))

def width (n : ℕ) : ℝ := n+1
theorem width_pos (n : ℕ) : 0 < width n := by unfold width; positivity

def smooth (k : ℕ) (A : ℕ → BddOp H)
    (cost : Tendsto (fun n => ‖A n‖ / (width n)^k) atTop (𝓝 0)) : Smears T where
  Q n := jet T (width n) (A n) k
  order := k
  step n := step_jet T _ _ k
  last := by
    have l := cost.const_mul (2^k)
    rw [mul_zero] at l
    refine squeeze_zero (fun _ => norm_nonneg _) (fun n => ?_) l
    exact (norm_jet T _ (A n) (width_pos n) k).trans_eq (by rw [div_pow]; ring)

#print axioms step_average
#print axioms step_edge
#print axioms step_jet
#print axioms norm_jet
#print axioms smooth
end StressCharge.Wightman
