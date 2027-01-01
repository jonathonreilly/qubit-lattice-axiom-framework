import RadiusBackOrder

/-! Use increasingly late row indices to transfer every strict continuum lower bound to an unmeasured earlier reading. The offset is fixed before refinement. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh) (X : Block L)


variable {k i : ℕ} {l : ℕ → ℕ} {c : ℝ}

theorem back_table (h : Match p L X (k+i) 1 l) (loc : Located L l (tick (k+i)))
    (hc : c * (p.u 1).V < Earlier.average p k i) :
    ∀ᶠ n in atTop, c * lag L X n 1 < atHeight L X n (back L l k i n) := by
  obtain ⟨w,nn,m⟩ := h
  have a := (m 0 (Nat.zero_le _)).const_mul c
  simp only [start,time,Nat.cast_zero,zero_mul,add_zero] at a
  have b : Tendsto (fun n => w n * Earlier.collect (Earlier.offset k i) i (row L X l n))
      atTop (𝓝 (Earlier.average p k i)) := by
    simp only [Earlier.average,Earlier.collect,mul_sum]
    refine tendsto_finsetSum _ fun s hs => ?_
    have d := (Nat.lt_succ_iff.mp (mem_range.mp hs)).trans (size_back k i)
    exact ((m s d).const_mul _).congr' (.of_forall fun n => by dsimp; ring)
  filter_upwards [a.eventually_lt b hc,back_order L X loc] with n v z
  rw [mul_left_comm] at v
  exact (lt_of_mul_lt_mul_left v (nn n)).trans_le z

theorem earlier (g : Thin p L X) (k : ℕ) (hc : c * (p.u 1).V < (p.u (tick k)).V) :
    ∃ a : ℕ → ℕ, Located L a (tick k) ∧
      ∀ᶠ n in atTop, c * lag L X n 1 < atHeight L X n (a n) := by
  obtain ⟨m,hm⟩ := eventually_atTop.1 ((Earlier.prior p k).eventually (lt_mem_nhds hc))
  obtain ⟨j,⟨l,h,t⟩,hj⟩ := ((g 1 le_rfl).and_eventually (eventually_ge_atTop (k+m))).exists
  rw [show j = k + (j-k) by omega] at h t
  exact ⟨_,back_clock L h,back_table p L X t h (hm _ (by omega))⟩

#print axioms back_table
#print axioms earlier
end Drift
end ObliqueWilson.Time.Staple.Radius
