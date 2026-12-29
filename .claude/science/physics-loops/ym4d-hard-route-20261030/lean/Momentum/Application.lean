import Approximation
import Decay

/-! Statements on one reconstructed phase. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal CStarAlgebra
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Momentum
noncomputable section
variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}
    {C : SystemsWithFiveBounds.LimitConstants}

def Windows (σ : TupleFunctional) (hp : IsPosSemidef (reflectionForm σ)) : Prop :=
  (∀ᶠ N in atTop, ∃ x : PhysicalSpace σ hp, x ∈ band (screen σ hp N) ∧ x ≠ 0) ∧
  (∀ Z : PositiveSpan,
    let x := TorusRedraw.Transfer.center (vacuum σ hp) (posClass σ hp Z)
    Tendsto (fun N => cut (screen σ hp N) x) atTop (𝓝 x)) ∧
  (∀ N, IsClosed (band (screen σ hp N) : Set (PhysicalSpace σ hp)) ∧
    ∀ x ∈ band (screen σ hp N), ∀ t : ℝ≥0, timeShift σ hp t x ∈ band (screen σ hp N)) ∧
  (∀ N, 0 < N → 0 < rate N ∧
    ∀ x ∈ band (screen σ hp N), ∀ t : ℝ≥0,
      ‖timeShift σ hp t x‖ ≤ Real.exp (-rate N * (t:ℝ)) * ‖x‖) ∧
  ∀ m : ℝ, 0 < m → ((∃ᶠ N in atTop, ∀ x ∈ band (screen σ hp N),
    ‖timeShift σ hp 1 x‖ ≤ Real.exp (-m) * ‖x‖) ↔ HasMassGap σ m)

theorem perpendicular (hr : HasReconstruction σ hp) (h : ConeLaw σ hp)
    {N : ℕ} (hn : 0 < N) {x : PhysicalSpace σ hp} (hx : x ∈ band (screen σ hp N)) :
    ⟪vacuum σ hp,x⟫_ℂ = 0 := by
  let d := dynamics hr
  have hle (n : ℕ) :
      ‖⟪vacuum σ hp,x⟫_ℂ‖ ≤ Real.exp (-rate N * (n:ℝ)) * ‖x‖ := by
    have he : ⟪vacuum σ hp,x⟫_ℂ = ⟪vacuum σ hp,timeShift σ hp n x⟫_ℂ := by
      rw [← d.symm,d.fixed]
    rw [he]
    apply (norm_inner_le_norm (𝕜 := ℂ) _ _).trans
    rw [d.unit,one_mul]
    simpa only [NNReal.coe_natCast] using decay hr h hn hx n
  have lim := (Real.tendsto_exp_atBot.comp
    (tendsto_natCast_atTop_atTop.const_mul_atTop_of_neg (neg_lt_zero.mpr (positive_rate N)))).mul_const ‖x‖
  rw [zero_mul] at lim
  exact norm_le_zero_iff.mp (ge_of_tendsto lim (Eventually.of_forall hle))

theorem windows (hr : HasReconstruction σ hp) (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    {X : Upper} (hx : Excites σ (posTupleVec X)) (h : ConeLaw σ hp) : Windows σ hp := by
  refine ⟨nonempty_bands hr hc hx,dense_tests hr hc,
    fun N => ⟨closed_band _,fun _ hy t => stable (screen_comm hr N t) hy⟩,
    fun N hn => ⟨positive_rate N,fun _ hy => decay hr h hn hy⟩,
    fun m hm => ⟨uniform_suffices hr hc hm,?_⟩⟩
  rintro ⟨_,_,gap⟩
  apply Eventually.frequently
  filter_upwards [eventually_gt_atTop 0] with N hn x hy
  simpa only [NNReal.coe_one,mul_one] using gap x (perpendicular hr h hn hy) 1

#print axioms perpendicular
#print axioms windows
end
end Momentum
