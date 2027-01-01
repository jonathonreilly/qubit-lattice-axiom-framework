import PrepareEndpoint

/-! Bounded weak operator convergence passes through iterated time
averages. This step will be applied on one energy cutoff at a time. -/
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

def WeakLimit (f : ℕ → H) (y : H) :=
  ∀ x : H, Tendsto (fun n => ⟪x,f n⟫_ℂ) atTop (𝓝 ⟪x,y⟫_ℂ)

def MatrixLimit (A : ℕ → Op H) (B : Op H) :=
  ∀ x, WeakLimit (fun n => A n x) (B x)

theorem translated (T : HermitianScalarTheory H) (B : Op H) (s : ℝ) :
    orbit T B s = move T (time s) B := by
  have h : time (-s) = -time s := by ext i; fin_cases i <;> simp [time]
  ext x
  rw [move_apply,orbit_apply,← h]
  rfl

variable {A : ℕ → Op H}

theorem MatrixLimit.orbit_limit (h : MatrixLimit A B) (T : HermitianScalarTheory H) (s : ℝ) :
    MatrixLimit (fun n => orbit T (A n) s) (orbit T B s) := by
  intro y x
  simp only [translated,move_apply,show ∀ a (v z : H), ⟪v,act T a z⟫_ℂ =
    ⟪act T (-a) v,z⟫_ℂ from fun a v z => by rw [act_dual,neg_neg]]
  exact h _ _

theorem average_inner (T : HermitianScalarTheory H) (hr : 0 < r) (B : Op H) (x y : H) :
    ⟪x,Wightman.average T r B y⟫_ℂ = r⁻¹ •
      ∫ s in Set.Ioc (0:ℝ) r, ⟪x,orbit T B s y⟫_ℂ := by
  have p := (orbit_cont T B y).integrableOn_Icc (a:=0) (b:=r)
    (μ:=volume) |>.mono_set Set.Ioc_subset_Icc_self
  rw [Wightman.average,_root_.smul_apply,total_apply,intervalIntegral.integral_of_le hr.le,
    integral_inner p,← Complex.coe_smul,inner_smul_right,← Complex.coe_smul,smul_eq_mul]

theorem MatrixLimit.jet_limit (h : MatrixLimit A B) (T : HermitianScalarTheory H)
    (hr : 0 < r) (b : ∀ n, ‖A n‖ ≤ V) (k : ℕ) :
    MatrixLimit (fun n => jet T r (A n) k 0) (jet T r B k 0) := by
  induction k with
  | zero => exact h
  | succ k ih =>
    intro y x
    simp only [jet,average_inner T hr]
    apply Tendsto.const_smul
    apply MeasureTheory.tendsto_integral_of_dominated_convergence (fun _ => ‖x‖ * (V * ‖y‖))
    · intro n
      exact (continuous_const.inner (𝕜:=ℂ) (orbit_cont T _ _)).aestronglyMeasurable
    · exact integrable_const _
    · intro n
      filter_upwards with s
      exact (norm_inner_le_norm _ _).trans (mul_le_mul_of_nonneg_left
        ((orbit_bound T _ _ _).trans (mul_le_mul_of_nonneg_right
          ((norm_smoothed T hr (A n) k).trans (b n)) (norm_nonneg _))) (norm_nonneg _))
    · exact .of_forall fun s => ih.orbit_limit T s y x

#print axioms MatrixLimit.orbit_limit
#print axioms average_inner
#print axioms MatrixLimit.jet_limit
end StressCharge.Preparation
