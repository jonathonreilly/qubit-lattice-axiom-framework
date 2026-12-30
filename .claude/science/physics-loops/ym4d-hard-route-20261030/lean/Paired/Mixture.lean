import Cone

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

/-- Continuous energies on one cone ray. The initial weight includes
the same time difference as the Wilson readings. -/
abbrev Band := Set.Icc (0:ℝ) 1

def seedWeight (x : Band) := x.val * (1 - Real.exp (-2*x.val))^2

def lineTerm (b n : ℕ) (x : Band) :=
  seedWeight x * multiplier b x.val x.val ^ n

def lineAverage (μ : Measure Band) (b n : ℕ) := ∫ x, lineTerm b n x ∂μ

theorem line_cont (b n : ℕ) : Continuous (lineTerm b n) := by
  unfold lineTerm seedWeight multiplier
  fun_prop

theorem line_pos (b n : ℕ) (x : Band) : 0 ≤ lineTerm b n x := by
  have hc := sub_nonneg.mpr (Real.cos_le_one x.val)
  have hx : 0 ≤ x.val := x.property.1
  unfold lineTerm seedWeight multiplier
  positivity

variable (μ : Measure Band) [IsFiniteMeasure μ]

theorem line_int (b n : ℕ) : Integrable (lineTerm b n) μ :=
  (line_cont b n).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)

theorem line_upper (b n : ℕ) :
    (b:ℝ)^2 * lineAverage μ b (n+1) ≤ Real.exp (-2) * lineAverage μ b n := by
  unfold lineAverage
  rw [← integral_const_mul,← integral_const_mul]
  apply integral_mono ((line_int μ b (n+1)).const_mul _) ((line_int μ b n).const_mul _)
  intro x
  have hu := mul_le_mul_of_nonneg_right
    (cone_upper b (abs_of_nonneg x.property.1).le) (line_pos b n x)
  change (b:ℝ)^2 * (seedWeight x * multiplier b x.val x.val ^ (n+1)) ≤
    Real.exp (-2) * (seedWeight x * multiplier b x.val x.val ^ n)
  unfold lineTerm at hu
  rw [pow_succ _ n]
  apply le_trans _ hu
  exact le_of_eq (by ring)

theorem line_curve (b : ℕ) (a : ℝ) : Curvature (lineAverage μ b) a := by
  intro n
  unfold lineAverage
  rw [← integral_const_mul,← integral_const_mul,← integral_add (line_int μ b (n+2))
    ((line_int μ b n).const_mul _)]
  apply integral_mono ((line_int μ b (n+1)).const_mul _)
    ((line_int μ b (n+2)).add ((line_int μ b n).const_mul _))
  intro x
  change 2*a * (seedWeight x * multiplier b x.val x.val ^ (n+1)) ≤
    seedWeight x * multiplier b x.val x.val ^ (n+2) +
    a^2 * (seedWeight x * multiplier b x.val x.val ^ n)
  have h := mul_nonneg (line_pos b n x) (sq_nonneg (multiplier b x.val x.val - a))
  unfold lineTerm at h
  rw [pow_succ _ (n+1),pow_succ]
  linarith only [h]

theorem line_exp (b : ℕ) (x : Band) :
    lineTerm b 1 x = lineTerm 0 1 x * Real.exp (-2*x.val)^b := by
  have h : Real.exp (-2*(b:ℝ)*x.val) = Real.exp (-2*x.val)^b := by
    rw [← Real.exp_nat_mul]
    congr 1
    ring
  simp only [lineTerm,multiplier,h,pow_one,Nat.cast_zero,mul_zero,zero_mul,Real.exp_zero,mul_one]
  ring

theorem line_slow {r : ℝ} (hu : r < 1) :
    ∃ x : Band, r * lineTerm 0 1 x < lineTerm 1 1 x := by
  have hz : Tendsto (fun b : ℕ => 1/(b:ℝ)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  have hv : Tendsto (fun b : ℕ => Real.exp (-2 * (1/(b:ℝ)))) atTop (𝓝 (Real.exp (-2 * 0))) :=
    (Real.continuous_exp.tendsto _).comp (hz.const_mul (-2))
  rw [mul_zero,Real.exp_zero] at hv
  obtain ⟨b,⟨hb,h₁⟩,h₂⟩ := (((eventually_gt_atTop (0:ℕ)).and
    (hv.eventually_const_lt hu)).and (cone_limit.eventually_const_lt (Real.exp_pos _))).exists
  have hb₀ : (0:ℝ) < b := by exact_mod_cast hb
  have hb' : (1:ℝ) ≤ b := by exact_mod_cast (show 1 ≤ b from hb)
  let x : Band := ⟨1/(b:ℝ),by positivity, (div_le_one (by positivity)).mpr hb'⟩
  have hx : 0 < x.val := div_pos one_pos hb₀
  have hs : 0 < seedWeight x := by
    have h := sub_pos.mpr (Real.exp_lt_one_iff.mpr (show -2*x.val < 0 by linarith))
    unfold seedWeight
    positivity
  have hm : 0 < multiplier b x.val x.val := pos_of_mul_pos_right h₂ (sq_nonneg _)
  have hpos : 0 < lineTerm b 1 x := by rw [lineTerm,pow_one]; exact mul_pos hs hm
  rw [line_exp] at hpos
  have hp := pos_of_mul_pos_left hpos (pow_pos (Real.exp_pos _) _).le
  refine ⟨x,?_⟩
  rw [line_exp 1,pow_one,mul_comm r]
  exact mul_lt_mul_of_pos_left h₁ hp

/-- With the same measure at all strides and orders, even an adaptive
choice of order eventually fails every positive exponential rate. -/
theorem line_failure (support : ∀ x : Band, ∀ s ∈ 𝓝 x, μ s ≠ 0)
    {r : ℝ} (hr : 0 < r) (hu : r < 1) :
    ∀ᶠ b : ℕ in atTop, ∀ n : ℕ, (4*r^b) * lineAverage μ b n < lineAverage μ b (n+1) := by
  have h : ¬ RareBound (fun b => lineAverage μ b 1) r := by
    intro hb
    obtain ⟨x,hx⟩ := line_slow hu
    apply hx.not_ge
    refine separate hr support (a := fun b => lineTerm b 1) (fun b => line_cont b 1)
      (fun b y => line_pos b 1 y) ?_ hb x
    intro y k
    have h' := mul_nonneg (line_pos k 1 y) (sq_nonneg (Real.exp (-2*y.val) - r))
    rw [line_exp k] at h'
    dsimp only
    rw [line_exp (k+1),line_exp (k+2),line_exp k,pow_succ _ (k+1),pow_succ _ k]
    linarith only [h']
  have bad : ¬ ∃ᶠ b in atTop, lineAverage μ b 1 ≤ r^b * (4 * lineAverage μ 0 0) :=
    fun hb => h ⟨_,hb⟩
  filter_upwards [not_frequently.mp bad] with b hb
  intro n
  let a := 4*r^b
  have ha : 0 < a := by unfold a; positivity
  have h₀ : lineAverage μ b 0 = lineAverage μ 0 0 := by simp [lineAverage,lineTerm]
  have hp : 0 < Phase.slope a (lineAverage μ b) 0 := by
    rw [Phase.slope,zero_add,h₀,pow_zero,div_one]
    exact sub_pos.mpr (by unfold a; linarith only [lt_of_not_ge hb])
  have h' := hp.trans_le (Phase.increasing ha (line_curve μ b a) (Nat.zero_le n))
  have hd := (lt_div_iff₀ (pow_pos ha n)).mp h'
  rw [zero_mul] at hd
  exact sub_pos.mp hd

#print axioms line_cont
#print axioms line_pos
#print axioms line_int
#print axioms line_upper
#print axioms line_curve
#print axioms line_exp
#print axioms line_slow
#print axioms line_failure
end
end Paired
