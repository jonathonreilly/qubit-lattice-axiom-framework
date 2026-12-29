import Recurrence
import Application

/-! A phase criterion on individual tuples using one-sided correlations.
The tuple stays fixed as time grows. Displacements may be selected
after the time, within a fixed interval. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Momentum
noncomputable section

variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}

def correlation (σ : TupleFunctional) (X : Upper) (k : ℕ) (a : ℝ) : ℝ :=
  σ ((push TimeAxis.timeReflection X.val).juxt
    (push (translate (((k:ℝ) + k) • timeBasisVec + embedSpatial (axis a))) X.val)) -
  σ (push TimeAxis.timeReflection X.val) * σ X.val

def Sparse (σ : TupleFunctional) (N : ℕ) : Prop :=
  ∀ X : Upper, ∃ B : ℝ, ∃ᶠ k in atTop, ∃ a : ℝ, |a| ≤ N ∧
    correlation σ X k a ≤ ratio N ^ k * B

theorem read_correlation (hr : HasReconstruction σ hp) (X : Upper) (k : ℕ) (a : ℝ) :
    let x := timeShift σ hp k (localState σ hp X)
    correlation σ X k a = (⟪x,spaceShift σ hp (axis a) x⟫_ℂ).re := by
  dsimp only
  rw [← time_space hr,(dynamics hr).symm,← (dynamics hr).add,spatial_pair hr,
    Complex.ofReal_re,NNReal.coe_add,NNReal.coe_natCast]
  rfl

theorem half_bound {u v w : ℝ} {N : ℕ}
    (hq : ratio N * u ≤ v) (h : u - w ≤ costAt N * (u - v)) : u ≤ 2 * w := by
  have hC : 0 < costAt N := by unfold costAt;positivity
  have hq' := mul_le_mul_of_nonneg_left hq hC.le
  unfold ratio at hq'
  field_simp at hq'
  linarith only [hq',h]

theorem tuple_orbit (hr : HasReconstruction σ hp) (h : ConeLaw σ hp)
    {N : ℕ} (hs : Sparse σ N) (X : Upper) :
    BoundedOrbit (timeShift σ hp) (ratio N) (localState σ hp X) := by
  let x := localState σ hp X
  obtain ⟨B,hB⟩ := hs X
  apply of_ratio (ratio_bounds N).1
  apply sparse_ratio (ratio_bounds N).1 (curved (dynamics hr) x _)
  refine ⟨2*B,hB.mono ?_⟩
  rintro k ⟨a,ha,he⟩ hk
  rw [read_correlation hr] at he
  rw [orbit,orbit,advance (dynamics hr)] at hk
  rw [mul_left_comm]
  exact (half_bound hk (spatial_cost h ha _)).trans
    (mul_le_mul_of_nonneg_left he (by norm_num))

theorem test_orbit (hr : HasReconstruction σ hp) (h : ConeLaw σ hp)
    {N : ℕ} (hs : Sparse σ N) (Z : PositiveSpan) :
    BoundedOrbit (timeShift σ hp) (ratio N)
      (TorusRedraw.Transfer.center (vacuum σ hp) (posClass σ hp Z)) := by
  apply by_tuples (centerMap σ hp) (BoundedOrbit (timeShift σ hp) (ratio N)) (tuple_orbit hr h hs)
    _ (fun _ _ => orbit_add) (fun c _ hx => orbit_scale hx c) Z
  exact ⟨0,by simp [orbit]⟩

theorem sparse_iff (hr : HasReconstruction σ hp) (h : ConeLaw σ hp) (N : ℕ) :
    Sparse σ N ↔ HasMassGap σ (rate N) := by
  let T := timeShift σ hp
  let Ω := vacuum σ hp
  constructor
  · intro hs
    have hd : DenseRange (posClass σ hp) :=
      ReflectionPositivity.ReconstructionComplements.dense_range_posClass
        hilbertSpace_basic_facts.2.2.2.2.2.1
    have hu (v : PhysicalSpace σ hp) :
        ‖T 1 (TorusRedraw.Transfer.center Ω v)‖^2 ≤
          ratio N * ‖TorusRedraw.Transfer.center Ω v‖^2 := by
      apply hd.induction_on (p := fun x => ‖T 1 (TorusRedraw.Transfer.center Ω x)‖^2 ≤
        ratio N * ‖TorusRedraw.Transfer.center Ω x‖^2) v
      · unfold TorusRedraw.Transfer.center
        exact isClosed_le (by fun_prop) (by fun_prop)
      exact fun Z => initial (dynamics hr) (ratio_bounds N).1 (test_orbit hr h hs Z)
    refine ⟨hp,hr,allTimes (dynamics hr) (positive_rate N) (fun x hx => ?_)⟩
    apply (sq_le_sq₀ (norm_nonneg _) (by positivity)).mp
    rw [mul_pow,exponent]
    simpa only [Ω,T,TorusRedraw.Transfer.center,hx,zero_smul,sub_zero] using hu x
  · rintro ⟨_,_,gap⟩ X
    let x := localState σ hp X
    refine ⟨‖x‖^2,Eventually.frequently (Eventually.of_forall fun k => ⟨0,by simp,?_⟩)⟩
    rw [read_correlation hr,show axis 0 = 0 by ext i;fin_cases i <;> simp [axis],
      hr.2.2.1.2.2.2.1.map_zero,one_apply_eq_self]
    have h1 := gap x (ortho_local hr X) (k:ℝ≥0)
    have he : (⟪T k x,T k x⟫_ℂ).re = ‖T k x‖^2 := inner_self_eq_norm_sq (𝕜 := ℂ) _
    apply he.trans_le
    apply (pow_le_pow_left₀ (norm_nonneg _) h1 2).trans
    rw [NNReal.coe_natCast,mul_pow,mul_comm _ (k:ℝ),Real.exp_nat_mul,← pow_mul,
      mul_comm k 2,pow_mul,exponent]

theorem ratio_limit : Tendsto ratio atTop (𝓝 1) := by
  have h : Tendsto (fun N : ℕ => (1:ℝ) / (2 * costAt N)) atTop (𝓝 0) := by
    apply tendsto_const_nhds.div_atTop
    apply tendsto_atTop_mono (f := fun N : ℕ => (N:ℝ)) _ tendsto_natCast_atTop_atTop
    intro N
    unfold costAt
    linarith [(Nat.cast_nonneg (α := ℝ) N)]
  unfold ratio
  simpa only [sub_zero] using h.const_sub (1:ℝ)

theorem positive_iff (hr : HasReconstruction σ hp) (h : ConeLaw σ hp) :
    (∃ N, Sparse σ N) ↔ ∃ m : ℝ, 0 < m ∧ HasMassGap σ m := by
  constructor
  · rintro ⟨N,hN⟩
    exact ⟨rate N,positive_rate N,(sparse_iff hr h N).mp hN⟩
  rintro ⟨m,hm,_,_,gap⟩
  have he : Real.exp (-m)^2 < 1 := by
    rw [sq,← Real.exp_add,Real.exp_lt_one_iff]
    linarith
  obtain ⟨N,hN⟩ := (ratio_limit.eventually_const_lt he).exists
  have hm' : rate N ≤ m := by
    rw [← exponent, sq, sq,← Real.exp_add,← Real.exp_add,Real.exp_lt_exp] at hN
    linarith
  refine ⟨N,(sparse_iff hr h N).mpr ⟨hp,hr,fun x hx t => ?_⟩⟩
  exact (gap x hx t).trans (mul_le_mul_of_nonneg_right
    (Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_right (neg_le_neg hm') t.2)) (norm_nonneg _))

theorem obstruction (hr : HasReconstruction σ hp) (h : ConeLaw σ hp)
    (hbad : ¬ ∃ m : ℝ, 0 < m ∧ HasMassGap σ m) (N : ℕ) :
    ∃ X : Upper, ∀ B : ℝ, ∀ᶠ k in atTop, ∀ a : ℝ, |a| ≤ N →
      ratio N ^ k * B < correlation σ X k a := by
  have hb : ¬ Sparse σ N := fun hh => hbad ((positive_iff hr h).mp ⟨N,hh⟩)
  unfold Sparse at hb
  push Not at hb
  exact hb

#print axioms ratio_limit
#print axioms positive_iff
#print axioms obstruction
#print axioms read_correlation
#print axioms half_bound
#print axioms tuple_orbit
#print axioms test_orbit
#print axioms sparse_iff
end
end Momentum
