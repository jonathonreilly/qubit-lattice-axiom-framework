import Wilson
import Threshold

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

def dx (σ : TupleFunctional) (p : IsPosSemidef (reflectionForm σ)) (a : ℝ)
    (v : PhysicalSpace σ p) := v - spaceShift σ p (Momentum.axis a) v

theorem dx_time (hr : HasReconstruction σ p) (a : ℝ) (t : ℝ≥0) (v : PhysicalSpace σ p) :
    timeShift σ p t (dx σ p a v) = dx σ p a (timeShift σ p t v) := by
  rw [dx,dx,map_sub,time_space hr]

theorem cost_step (hr : HasReconstruction σ p) (hc : Momentum.ConeLaw σ p)
    {a : ℝ} (ha : |a| ≤ 2) (x : PhysicalSpace σ p) (i : ℕ) :
    orbit (timeShift σ p) (dx σ p a x) i ≤
      8 * (orbit (timeShift σ p) x i - orbit (timeShift σ p) x (i+1)) := by
  let v := timeShift σ p i x
  let U := spaceShift σ p (Momentum.axis a)
  have he := Momentum.spatial_cost hc (N := 2) (by simpa using ha : |a| ≤ (2:ℕ)) v
  rw [orbit,orbit,orbit,advance (dynamics hr),dx_time hr,dx,norm_sub_sq (𝕜 := ℂ),shift_norm hr]
  change ‖v‖^2 - 2 * (⟪v,U v⟫_ℂ).re + ‖v‖^2 ≤ 8 * (‖v‖^2 - ‖timeShift σ p 1 v‖^2)
  have he' : ‖v‖^2 - (⟪v,U v⟫_ℂ).re ≤ 4 * (‖v‖^2 - ‖timeShift σ p 1 v‖^2) := by
    simpa only [Momentum.costAt,Nat.cast_ofNat,show (2:ℝ)+2 = 4 by norm_num] using he
  linarith only [he']

theorem telescope (hr : HasReconstruction σ p) (hc : Momentum.ConeLaw σ p)
    {a : ℝ} (ha : |a| ≤ 2) (x : PhysicalSpace σ p) (n : ℕ) :
    n * orbit (timeShift σ p) (dx σ p a x) n ≤
      8 * (‖x‖^2 - orbit (timeShift σ p) x n) := by
  let e := orbit (timeShift σ p) x
  let d := orbit (timeShift σ p) (dx σ p a x)
  calc
    _ = ∑ _ ∈ Finset.range n, d n := by simp [d]
    _ ≤ ∑ i ∈ Finset.range n, 8 * (e i - e (i+1)) := by
      apply Finset.sum_le_sum
      intro i hi
      exact (Phase.decreasing (dynamics hr) (dx σ p a x)
        (Finset.mem_range.mp hi).le).trans (cost_step hr hc ha x i)
    _ = _ := by
      rw [← Finset.mul_sum,Finset.sum_range_sub']
      simp only [e,orbit,Nat.cast_zero,(dynamics hr).zero]

theorem smooth (hr : HasReconstruction σ p) (hc : Momentum.ConeLaw σ p)
    {a : ℝ} (ha : |a| ≤ 2) (x : PhysicalSpace σ p) (n : ℕ) :
    n * orbit (timeShift σ p) (dx σ p a x) n ≤ 8 * ‖x‖^2 :=
  (telescope hr hc ha x n).trans
    (mul_le_mul_of_nonneg_left (sub_le_self _ (sq_nonneg _)) (by norm_num))

theorem smooth_power (hr : HasReconstruction σ p) (hc : Momentum.ConeLaw σ p)
    {a : ℝ} (ha : |a| ≤ 2) (x : PhysicalSpace σ p) (n k : ℕ) :
    (n:ℝ)^k * orbit (timeShift σ p) ((dx σ p a)^[k] x) (k*n) ≤ 8^k * ‖x‖^2 := by
  induction k with
  | zero => simp [orbit,(dynamics hr).zero]
  | succ k ih =>
    let T := timeShift σ p
    let w := (dx σ p a)^[k] x
    have he : orbit T ((dx σ p a)^[k+1] x) ((k+1)*n) =
        orbit T (dx σ p a (T (k*n : ℕ) w)) n := by
      rw [Function.iterate_succ_apply',Nat.succ_mul,Nat.add_comm,orbit,orbit,
        Nat.cast_add,(dynamics hr).add,dx_time hr a ((k*n : ℕ):ℝ≥0)]
    rw [he,pow_succ,pow_succ' (8:ℝ),mul_assoc,mul_assoc (8:ℝ)]
    have hs := smooth hr hc ha (T (k*n : ℕ) w) n
    apply (mul_le_mul_of_nonneg_left hs (pow_nonneg (Nat.cast_nonneg _) _)).trans
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left ih (by norm_num)

theorem fourth_decay (hr : HasReconstruction σ p) (hc : Momentum.ConeLaw σ p)
    {a : ℝ} (ha : |a| ≤ 2) (x : PhysicalSpace σ p) (n : ℕ) :
    (n:ℝ)^4 * ‖timeShift σ p ((8*n : ℕ):ℝ≥0) ((dx σ p a)^[8] x)‖ ≤ 8^4 * ‖x‖ := by
  apply le_of_sq_le_sq _ (by positivity)
  rw [mul_pow,mul_pow,← pow_mul,← pow_mul]
  exact smooth_power hr hc ha x n 8

#print axioms dx_time
#print axioms cost_step
#print axioms telescope
#print axioms smooth
#print axioms smooth_power
#print axioms fourth_decay
end
end Paired
