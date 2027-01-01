import RadiusUniform

/-! Only bounded arrays are tested, with an allowed defect
measured relative to the single unscaled reference. The cost
of the return is negligible at any polynomial visibility. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Sweep
variable {a b s i j : ℕ}

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)

def Condition (C : ℝ) : Prop :=
  ∀ η : ℝ, 0 < η → ∃ᶠ n in atTop,
    Strips (L.β n) (side L n) (L.B n+1) (Shear.Probe.step L n) (Shear.Probe.step L n)
      C (η * unitLag L n (Shear.Probe.step L n))

variable {C : ℝ}

theorem negligible (nn : 0 ≤ C) (vis : Binary.visible L) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ n in atTop, 4 * rateAt C ^ Shear.Probe.step L n <
      ε * unitLag L n (Shear.Probe.step L n) := by
  obtain ⟨d,v⟩ := vis
  obtain ⟨p,u⟩ := rate_range nn
  have z := ((tendsto_pow_const_mul_const_pow_of_lt_one d p.le u).comp
    (Mixing.long L)).const_mul 4
  rw [mul_zero] at z
  filter_upwards [z.eventually (gt_mem_nhds ep),v,safe L] with n h b s
  have a : 0 < Shear.Probe.step L n := by omega
  apply lt_of_mul_lt_mul_left _ (by positivity : (0:ℝ) ≤ (Shear.Probe.step L n:ℝ)^d)
  change 4 * ((Shear.Probe.step L n:ℝ)^d * rateAt C ^ Shear.Probe.step L n) < ε at h
  linarith only [h,mul_le_mul_of_nonneg_left b ep.le]

theorem tests (nn : 0 ≤ C) (vis : Binary.visible L)
    (room : ∀ᶠ n in atTop, 2*(Shear.Probe.step L n*Shear.Probe.step L n) ≤ L.B n+1)
    (w : Condition L C) : Tests L (rateAt C) := by
  intro ε ep
  refine ((w (ε/4096) (by positivity)).and_eventually
    ((negligible L nn vis (half_pos ep)).and ((safe L).and room))).mono ?_
  rintro n ⟨v,h,p,r⟩
  let s := Shear.Probe.step L n
  let x := unitLag L n s
  have sp : 0 < s := by unfold s; omega
  have m : s ≤ s*s := Nat.le_mul_of_pos_left _ sp
  have z : 12 ≤ L.B n+1 := by
    have := Nat.mul_le_mul p p
    omega
  have a : 0 < x := pos_of_mul_pos_right
    ((show 0 ≤ 4 * rateAt C^s from mul_nonneg (by norm_num)
      (pow_nonneg (rate_range nn).1.le s)).trans_lt h) (half_pos ep).le
  have e : 4*(ε/4096*x) < ε/512*x := by linarith only [mul_pos ep a]
  have b := chain (L.β n) (N:=side L n) (B:=L.B n+1) rfl z r sp nn e v
  have k : Strips (L.β n) (side L n) (L.B n+1) s 1 C (ε/4096*x) :=
    fun i u => v i (u.trans_le sp)
  have t := chain (L.β n) (N:=side L n) (B:=L.B n+1) rfl z
    (show 2*(1*s) ≤ L.B n+1 by rw [one_mul]; unfold s at *; omega) sp nn e k
  rw [one_mul,pow_one] at t
  refine ⟨_,0,s,s*s,_,_,by positivity,by omega,by omega,t,le_rfl,r,b,?_⟩
  change 256 * (ε/512*x) + 4 * rateAt C^s ≤ ε*x
  change 4 * rateAt C^s < ε/2*x at h
  linarith only [h]

#print axioms negligible
#print axioms tests
end Sweep
end ObliqueWilson.Time.Staple.Radius
