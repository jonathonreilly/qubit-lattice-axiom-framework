import ArmGrowth

/-! Only one positive reading beyond the reference. The additional
factor is 4 to the integer part of j/r for t = 2^j. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
namespace Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

variable (L : Mesh) (X : Block L)
def multiplier (r j : ℕ) : ℝ := 4^(j/r) * R j^8

def Occasional (r : ℕ) : Prop := ∃ C : ℝ, ∃ᶠ j : ℕ in atTop, ∃ᶠ n in atTop,
  multiplier r j * lag L X n (2^j) ≤ C * lag L X n 1

theorem payment_eq (r j : ℕ) : payment p r j = multiplier r j * (p.u (R j)).V := by
  rw [payment,profile,scaled,index,pow_add,← square_R j,multiplier]
  ring

theorem multiplier_le (r j : ℕ) : multiplier r j ≤ R j^10 := by
  calc
    _ ≤ 4^j * R j^8 := mul_le_mul_of_nonneg_right
      (pow_le_pow_right₀ (by norm_num) (Nat.div_le_self _ _)) (by positivity)
    _ = _ := by rw [← square_R]; ring

theorem relax (r : ℕ) (h : OneLag L X) : Occasional L X r := by
  obtain ⟨C,t⟩ := h
  refine ⟨C,t.mono fun j hj => ?_⟩
  refine (hj.and_eventually (Probe.positive L X j)).mono fun n hn => ?_
  exact (mul_le_mul_of_nonneg_right (multiplier_le r j) hn.2).trans hn.1

variable (g : Tables p L X) (ok : Probe.LocalTime.Aligned L) (rev : Recovery.Symmetric L X)
variable {A : Axis} {D r : ℕ} (J : Rotation A D) (hr : 1 ≤ r) (hd : r+5 ≤ D)
  (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)

include g ok rev
theorem transfer_lag {C : ℝ} {j : ℕ} (h : ∃ᶠ n in atTop,
    multiplier r j * lag L X n (2^j) ≤ C * lag L X n 1) :
    payment p r j ≤ C * (p.u 1).V := by
  rcases (p.u 1).bounds.1.eq_or_lt with z|live
  · have v := decreases p (Nat.zero_le j)
    rw [show profile p 0 = (p.u 1).V by simp [profile,scaled,R],← z] at v
    rw [payment,← z,mul_zero]
    exact mul_nonpos_of_nonneg_of_nonpos (by positivity) v
  rw [payment_eq]
  have a := (Recovery.normalize (still p) origin L _ (point_grids p L X g)
    (by rwa [point_value p one_pos])).1
  have t := (Recovery.dyadic p L X g ok rev live j).const_mul (multiplier r j)
  apply le_of_tendsto_of_tendsto_of_frequently t tendsto_const_nhds
  refine (h.and_eventually a).mono ?_
  rintro n ⟨u,v⟩
  have l := mul_le_mul_of_nonneg_left u (div_pos live v).le
  unfold Recovery.scale
  rw [← mul_assoc, mul_comm (multiplier r j),mul_assoc]
  exact l.trans_eq (by field_simp)

include J hr hd upper in
theorem gap_of_lag (a : Occasional L X r) : Gap A := by
  by_contra low
  obtain ⟨C,b⟩ := a
  obtain ⟨j,t,u⟩ := (b.and_eventually ((growth p J hr hd upper low).eventually
    (eventually_gt_atTop (C * (p.u 1).V)))).exists
  exact u.not_ge (transfer_lag p L X g ok rev t)

#print axioms payment_eq
#print axioms multiplier_le
#print axioms relax
#print axioms transfer_lag
#print axioms gap_of_lag
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
