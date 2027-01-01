import RadiusLocate

/-! Any two height sequences with the same limit above the
anchor agree after normalization in the limit. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh) (X : Block L)


variable {a b : ℕ → ℕ} {v : ℝ} {j k : ℕ}

theorem close (rev : Recovery.Symmetric L X)
    (ha : Located L a v) (hb : Located L b v) (hv : 1 < v) (m : ℕ) :
    ∀ᶠ n in atTop, R m * |atHeight L X n (a n) - atHeight L X n (b n)| ≤ lag L X n 1 := by
  have sum : Located L (fun n => a n + b n) (v+v) := by
    unfold Located at ha hb ⊢
    refine (ha.add hb).congr' (.of_forall fun n => ?_)
    dsimp
    push_cast
    ring
  filter_upwards [fitting L X sum,rev,large_step L,order L (anchor L) ha hv,order L (anchor L) hb hv,
    fitting L X ha,fitting L X hb,apart L ha hb hv m,apart L hb ha hv m] with
      n both r low sa sb fitA fitB u w
  rw [lag,one_mul]
  rcases le_total (a n) (b n) with e|e
  · rw [abs_of_nonneg (sub_nonneg.mpr (falling L X r (by omega) e (by omega)))]
    exact double L X r (by omega) m sa.le e fitB (u e)
  rw [abs_sub_comm,abs_of_nonneg (sub_nonneg.mpr (falling L X r (by omega) e (by omega)))]
  exact double L X r (by omega) m sb.le e fitA (w e)

variable (live : 0 < (p.u 1).V) (ok : ∀ᶠ n in atTop, 0 < lag L X n 1)
include live ok in
theorem retime (rev : Recovery.Symmetric L X)
    (ha : Located L a v) (hb : Located L b v) (hv : 1 < v) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ n in atTop, |Recovery.scale p L X n * atHeight L X n (a n) -
        Recovery.scale p L X n * atHeight L X n (b n)| < ε := by
  obtain ⟨m,h⟩ := pow_unbounded_of_one_lt ((p.u 1).V/ε) (by norm_num : (1:ℝ)<2)
  filter_upwards [ok,close L X rev ha hb hv m] with n good e
  have c : 0 < Recovery.scale p L X n := div_pos live good
  have q : Recovery.scale p L X n * lag L X n 1 = (p.u 1).V :=
    div_mul_cancel₀ _ good.ne'
  rw [← mul_sub,abs_mul,abs_of_pos c]
  apply lt_of_mul_lt_mul_left _ (R_pos m).le
  rw [mul_left_comm]
  exact (mul_le_mul_of_nonneg_left e c.le).trans_lt (q.trans_lt ((div_lt_iff₀ ep).mp h))

#print axioms close
#print axioms retime
end Drift
end ObliqueWilson.Time.Staple.Radius
