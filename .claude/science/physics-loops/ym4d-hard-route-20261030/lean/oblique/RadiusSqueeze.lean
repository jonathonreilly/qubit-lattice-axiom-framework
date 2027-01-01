import RadiusEnclose

/-! The averaged data determine the two-slice pair at every
interior physical time. Use two disjoint fixed intervals, then
take the mesh limit. No interchange of limits is required. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Averages
open Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)


variable {w : ℕ → ℝ} {l : ℕ → ℕ} {x y t c d z : ℝ} {n a m i j : ℕ}

theorem squeeze (nn : ∀ n, 0 ≤ w n) (h : Enclose p L w c d)
    (ht : 0 < t) (lo : c < t) (hi : t < d) (loc : Located L l t) :
    Tendsto (fun n => w n * sample L n (l n)) atTop (𝓝 (p.u t).V) := by
  refine Metric.tendsto_nhds.mpr fun ε ep => ?_
  obtain ⟨δ,dp,u⟩ := Metric.continuousAt_iff.mp (continuous p ht) (ε/2) (half_pos ep)
  obtain ⟨a,v,at'⟩ := exists_between (max_lt lo (show t-δ < t by linarith))
  obtain ⟨b,ab,bt⟩ := exists_between at'
  obtain ⟨f,tf,z⟩ := exists_between (lt_min hi (show t < t+δ by linarith))
  obtain ⟨e,te,ef⟩ := exists_between tf
  rcases max_lt_iff.mp v with ⟨ca,da⟩
  rcases lt_min_iff.mp z with ⟨fd,df⟩
  have small := u (x:=a) (by rw [Real.dist_eq,abs_lt]; constructor <;> linarith)
  have big := u (x:=f) (by rw [Real.dist_eq,abs_lt]; constructor <;> linarith)
  rw [Real.dist_eq,abs_lt] at small big
  have good := fit L loc ht
  change Tendsto (fun n => clock L n (l n)) _ _ at loc
  filter_upwards [good,loc.eventually (lt_mem_nhds bt),loc.eventually (gt_mem_nhds te),
    h a b ca ab (bt.trans hi) _ (half_pos ep),
    h e f (lo.trans te) ef fd _ (half_pos ep)] with n g r s x y
  obtain ⟨i,m,inside,_,a'⟩ := x
  obtain ⟨j,k,outside,b',_⟩ := y
  have left := (mul_le_mul_of_nonneg_left (below L inside r g.2) (nn n)).trans_lt a'
  have right := b'.trans_le (mul_le_mul_of_nonneg_left (above L outside s g.1) (nn n))
  rw [Real.dist_eq]
  change |w n * sample L n (l n) - (p.u t).V| < ε
  rw [abs_lt]
  constructor <;> linarith only [left,right,small,big]

#print axioms squeeze
end Averages
end ObliqueWilson.Time.Staple.Radius
