import RadiusSqueeze

/-! A band around time one suffices for all desired orders.
Only the raw clover averages inside the band have to be matched. -/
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

def Local : Prop :=
  ∃ (w : ℕ → ℝ) (c d : ℝ), (∀ n, 0 ≤ w n) ∧ 0 < c ∧ c < 1 ∧ 1 < d ∧ Enclose p L w c d

theorem shift (h : Located L l (tick j)) (i : ℕ) :
    Located L (fun n => step L n + i*l n) (time j i) := by
  have a := Drift.anchor L
  unfold Located at h a ⊢
  exact (a.add (h.const_mul (i:ℝ))).congr' (.of_forall fun n => by dsimp; push_cast; ring)

theorem thin (g : Local p L) : Thin p L (twin L) := by
  obtain ⟨w,c,d,nn,_,low,high,h⟩ := g
  intro k _
  have a : Tendsto (fun j : ℕ => (2:ℕ)^j) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by decide)
  have z : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  have u : Tendsto (fun j => 1+1/R j) atTop (𝓝 1) := by
    simpa using (tendsto_const_nhds.div_atTop (a:=(1:ℝ)) z).const_add 1
  refine Eventually.frequently ?_
  filter_upwards [a.eventually_ge_atTop k,u.eventually (gt_mem_nhds high)] with j b r
  let l := fun n => 16 * L.t n (tick (j+1))
  have e : Located L l (tick j) := Drift.loc L j
  refine ⟨l,e,fun n => w n / 4,fun n => div_nonneg (nn n) (by norm_num),?_⟩
  intro i hi
  have sz : Drift.count j k ≤ 2 * Shear.Probe.LocalTime.width j := by
    rw [Drift.count,Shear.Probe.LocalTime.width,pow_succ' ((2:ℕ)^j) 3,← mul_assoc]
    exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ b)
  have v := span j i (hi.trans sz)
  have s := squeeze p L nn h (one_pos.trans_le v.1) (low.trans_le v.1) (v.2.trans_lt r)
    (shift L e i)
  refine s.congr' (.of_forall fun n => ?_)
  simp only [sample,atHeight,Drift.row,Moments.row,
    show step L n+i*l n+(step L n+i*l n) = 2*step L n+2*i*l n by ring]
  ring

#print axioms shift
#print axioms thin
end Averages
end ObliqueWilson.Time.Staple.Radius
