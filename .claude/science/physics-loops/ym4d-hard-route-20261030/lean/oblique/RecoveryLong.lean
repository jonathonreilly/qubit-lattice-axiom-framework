import RecoveryBudget
import RecoveryLattice
import WilsonShearNear

/-! Long-lag matching from short tables with a common normalization.
For this lemma an upper bound at one exterior lag is sufficient. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)

variable (L : Mesh) (Y : Block L) (s : ℕ → ℝ)

def Known : Prop := ∀ᶠ j in atTop, ∀ i, i ≤ 2*width j →
  Tendsto (fun n => s n * table L Y n j i) atTop (𝓝 (data K P j i))

theorem long_lag (g : Known K P L Y s) (ok : Aligned L)
    (pos : ∀ᶠ n in atTop, 0 ≤ s n) {k : ℕ} (hk : 1 ≤ k)
    {B : ℝ} (bound : ∀ᶠ n in atTop, s n * lag L Y n (2*k+1) ≤ B) :
    Tendsto (fun n => s n * lag L Y n (k+1)) atTop (𝓝 (signal K P (k+1))) := by
  refine Metric.tendsto_nhds.mpr (fun ε he => ?_)
  obtain ⟨J,hJ,c⟩ := allowance p k B he
  obtain ⟨j,⟨fit,small⟩,grid,clock⟩ := (c.and (g.and ok)).exists
  obtain ⟨v,t⟩ := limit_table K P k grid
  have h : 0 < J := zero_lt_one.trans_le hJ
  have r := R_pos j
  have enough : cost j k J * second (data K P j) + B/J +
      |estimate j k (data K P j) - signal K P (k+1)| < ε := by
    rw [abs_sub_comm]
    exact lt_of_le_of_lt (add_le_add (add_le_add_left
      (mul_le_mul_of_nonneg_left (diff_bound K P j)
        (show 0 ≤ cost j k J by unfold cost; positivity)) _) (heat_bound K P fit)) small
  have a := ((v.const_mul (cost j k J)).add_const (B/J)).add
    (t.sub_const (signal K P (k+1))).abs
  filter_upwards [pos,bound,clock,safe L,fits_lag L Y (2*k),
    a.eventually (gt_mem_nhds enough)] with n sn bn cj low far near
  rw [Real.dist_eq]
  apply lt_of_le_of_lt _ near
  apply (abs_sub_le _ (s n * estimate j k (table L Y n j)) _).trans
  refine add_le_add ?_ le_rfl
  rw [← mul_sub,abs_mul,abs_of_nonneg sn]
  have w := mul_le_mul_of_nonneg_left (finite L Y hJ hk fit cj low far) sn
  rw [show B/J = (1/J)*B by ring]
  linarith only [w,mul_le_mul_of_nonneg_left bn (by positivity : 0 ≤ 1/J)]

#print axioms long_lag
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
