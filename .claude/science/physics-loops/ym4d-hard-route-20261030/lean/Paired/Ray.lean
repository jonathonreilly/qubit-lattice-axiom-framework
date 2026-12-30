import Smooth
import Criterion

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}

def along (d : PositiveSpan → ℕ → ℝ) (X : PositiveSpan) (b n : ℕ) :=
  d (iter 1 X n) (b*n)

def step (σ : TupleFunctional) (p : IsPosSemidef (reflectionForm σ))
    (b : ℕ) (x : PhysicalSpace σ p) := timeShift σ p b (dx σ p 1 x)

theorem apply_step (hr : HasReconstruction σ p) (X : PositiveSpan) (b n : ℕ) :
    Phase.pulse σ p (iter 1 X (n+1)) (b*(n+1)) =
      step σ p b (Phase.pulse σ p (iter 1 X n) (b*n)) := by
  rw [Nat.mul_succ,Nat.add_comm (b*n) b,pulse_iter hr]
  have he (W : PositiveSpan) : Phase.pulse σ p W (b+b*n) =
      timeShift σ p b (Phase.pulse σ p W (b*n)) := by
    simp only [Phase.pulse,Nat.cast_add,(dynamics hr).add]
  rw [he,step,dx_time hr]
  have hs : space 1 = Momentum.axis 1 := by simp [space,Momentum.axis]
  rw [hs,dx]

theorem step_inner (hr : HasReconstruction σ p) (b : ℕ) (x : PhysicalSpace σ p) :
    ⟪spaceShift σ p (Momentum.axis 1) x,step σ p b (step σ p b x)⟫_ℂ =
      -⟪step σ p b x,step σ p b x⟫_ℂ := by
  let U := spaceShift σ p (Momentum.axis 1)
  let y := timeShift σ p b x
  let w := step σ p b x
  have he : w = y - U y := dx_time hr 1 b x
  have hu : ⟪U y,U w⟫_ℂ = ⟪y,w⟫_ℂ := by
    unfold U
    rw [shift_pair hr,sub_self,hr.2.2.1.2.2.2.1.map_zero,one_apply_eq_self]
  change ⟪U x,timeShift σ p b (w - U w)⟫_ℂ = -⟪w,w⟫_ℂ
  rw [← (dynamics hr).symm,show timeShift σ p b (U x) = U y from time_space hr _ _ _,
    inner_sub_right,hu,← neg_sub (⟪y,w⟫_ℂ),← inner_sub_left,← he]

theorem step_curve (hr : HasReconstruction σ p) (b : ℕ) (x : PhysicalSpace σ p) (a : ℝ) :
    2*a*‖step σ p b x‖^2 ≤ ‖step σ p b (step σ p b x)‖^2 + a^2*‖x‖^2 := by
  have h := sq_nonneg ‖(a:ℂ) • spaceShift σ p (Momentum.axis 1) x +
    step σ p b (step σ p b x)‖
  rw [norm_add_sq (𝕜 := ℂ),norm_smul,mul_pow,Complex.norm_real,Real.norm_eq_abs,
    sq_abs,shift_norm hr,inner_smul_left,Complex.conj_ofReal,step_inner hr,
    inner_self_eq_norm_sq_to_K] at h
  change 0 ≤ a^2 * ‖x‖^2 + 2 * ((a:ℂ) * -((‖step σ p b x‖:ℂ)^2)).re +
    ‖step σ p b (step σ p b x)‖^2 at h
  rw [← Complex.ofReal_pow,← Complex.ofReal_neg,← Complex.ofReal_mul,Complex.ofReal_re] at h
  linarith only [h]

theorem ray_curve (hr : HasReconstruction σ p) (X : PositiveSpan) (b : ℕ) (a : ℝ) :
    Curvature (along (obs σ) X b) a := by
  let v (n) := Phase.pulse σ p (iter 1 X n) (b*n)
  have he (n) : along (obs σ) X b n = ‖v n‖^2 := readout hr _ _
  have hv (n) : v (n+1) = step σ p b (v n) := apply_step hr X b n
  intro n
  rw [he,he,he,hv (n+1),hv n]
  exact step_curve hr _ _ a

/-- A strict bound at every positive stride, uniform in vectors.
The normalized factor 2/(b+2) is polynomial in the stride. -/
theorem step_upper (hr : HasReconstruction σ p) (hc : Momentum.ConeLaw σ p)
    (b : ℕ) (x : PhysicalSpace σ p) :
    ‖step σ p b x‖^2 ≤ (8 / ((b:ℝ)+2)) * ‖x‖^2 := by
  let e := orbit (timeShift σ p) x
  let f := orbit (timeShift σ p) (dx σ p 1 x)
  have h : (b:ℝ) * f b ≤ 8 * (‖x‖^2 - e b) :=
    telescope hr hc (by norm_num : |(1:ℝ)| ≤ 2) x b
  have h' : f b ≤ 4 * e b := by
    unfold e f orbit
    rw [dx_time hr,dx]
    refine (pow_le_pow_left₀ (norm_nonneg _) (norm_sub_le _ _) 2).trans_eq ?_
    rw [shift_norm hr]
    ring
  change f b ≤ _
  rw [div_mul_eq_mul_div,le_div_iff₀ (by positivity : 0 < (b:ℝ)+2)]
  linarith only [h,h']

theorem ray_upper (hr : HasReconstruction σ p) (hc : Momentum.ConeLaw σ p)
    (X : PositiveSpan) (b n : ℕ) :
    along (obs σ) X b (n+1) ≤ (8 / ((b:ℝ)+2)) * along (obs σ) X b n := by
  have he (i) : along (obs σ) X b i =
      ‖Phase.pulse σ p (iter 1 X i) (b*i)‖^2 := readout hr _ _
  rw [he,he,apply_step hr]
  exact step_upper hr hc b _

#print axioms apply_step
#print axioms step_inner
#print axioms step_curve
#print axioms ray_curve
#print axioms step_upper
#print axioms ray_upper
end
end Paired
