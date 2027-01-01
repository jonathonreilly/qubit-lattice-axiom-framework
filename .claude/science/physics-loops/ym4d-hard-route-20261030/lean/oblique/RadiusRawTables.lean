import RadiusRawLimit

/-! The ordinary local tables for a single clover
now follow from matching trapezoids. The additional factor
Z²β² of the stress normalization is absent throughout. -/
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


theorem raw_tables (g : Local p L) : Tables p L (single L) := by
  obtain ⟨w,c,d,nn,hc,low,high,h⟩ := g
  have z : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  have u : Tendsto (fun j => 1+1/R j) atTop (𝓝 1) := by
    simpa using (tendsto_const_nhds.div_atTop (a:=(1:ℝ)) z).const_add 1
  filter_upwards [u.eventually (gt_mem_nhds high)] with j a
  refine ⟨w,nn,fun i b => ?_⟩
  have v := span j i b
  have k := point_limit p L nn h (one_pos.trans_le v.1) (low.trans_le v.1)
    (v.2.trans_lt a) (l:=fun n => Shear.Probe.LocalTime.dist L n j i)
    (Shear.Probe.LocalTime.placed L j i)
  simpa only [table,single_pair,Shear.Probe.LocalTime.time] using k

variable (g : Local p L) (live : 0 < (p.u 1).V)
include g live

theorem raw_live : ∀ᶠ n in atTop, 0 < unitLag L n (step L n) := by
  simpa only [single_lag,one_mul] using Drift.reference p L (single L)
    (Drift.thin p L _ (raw_tables p L g)) live

theorem raw_dyadic (j : ℕ) :
    Tendsto (fun n => ((p.u 1).V / unitLag L n (step L n)) *
      unitLag L n (height L n j)) atTop (𝓝 (p.u (R j)).V) := by
  simpa only [Recovery.scale,single_lag,one_mul,Shear.Probe.height] using
    Drift.dyadic p L (single L) (single_rev L)
      (Drift.thin p L _ (raw_tables p L g)) live j

#print axioms raw_tables
#print axioms raw_live
#print axioms raw_dyadic
end Averages
end ObliqueWilson.Time.Staple.Radius
