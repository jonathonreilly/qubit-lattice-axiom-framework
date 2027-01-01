import RadiusRecover

/-! Long dyadic readings and the charge growth test on the
original mesh. No integer clock alignment is used. -/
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


variable (rev : Recovery.Symmetric L X) (g : Thin p L X) (live : 0 < (p.u 1).V)
include rev g live

theorem dyadic (j : ℕ) :
    Tendsto (fun n => Recovery.scale p L X n * lag L X n (2^j))
      atTop (𝓝 (p.u (R j)).V) := by
  have a := recover p L X rev g live (2^j-1)
  have b : (2:ℕ)^j-1+1 = 2^j := Nat.sub_add_cancel (one_le_pow₀ (by decide))
  rw [b,show (((2:ℕ)^j - 1:ℕ):ℝ) + 1 = R j by simp [R]] at a
  exact a

theorem pass {r j : ℕ} {C : ℝ} (h : ∃ᶠ n in atTop,
    multiplier r j * lag L X n (2^j) ≤ C * lag L X n 1) :
    payment p r j ≤ C * (p.u 1).V := by
  rw [payment_eq]
  have t := (dyadic p L X rev g live j).const_mul (multiplier r j)
  apply le_of_tendsto_of_tendsto_of_frequently t tendsto_const_nhds
  refine (h.and_eventually (reference p L X g live)).mono ?_
  rintro n ⟨u,v⟩
  have w := mul_le_mul_of_nonneg_left u (div_pos live v).le
  rw [mul_left_comm,mul_left_comm ((p.u 1).V / _) C,div_mul_cancel₀ _ v.ne'] at w
  exact w

theorem axis {A : Axis} {D r : ℕ} (J : Rotation A D) (hr : 1 ≤ r) (hd : r+5 ≤ D)
    (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H) (h : Occasional L X r) :
    Gap A := by
  by_contra low
  obtain ⟨C,v⟩ := h
  obtain ⟨j,t,u⟩ := (v.and_eventually ((growth p J hr hd upper low).eventually
    (eventually_gt_atTop (C * (p.u 1).V)))).exists
  exact u.not_ge (pass p L X rev g live t)

theorem cool {δ : ℝ} (hd : 0 < δ)
    (edge : ∀ᵐ z ∂p.law.μ, 0 < p.law.E z → δ ≤ p.law.E z) : OneLag L X := by
  refine ⟨1,(cooling p hd edge live).frequently.mono fun j h => ?_⟩
  apply Eventually.frequently
  have a := (dyadic p L X rev g live j).const_mul (R j^10)
  filter_upwards [reference p L X g live,a.eventually (gt_mem_nhds h)] with n v e
  unfold Recovery.scale at e
  rw [div_mul_eq_mul_div,← mul_div_assoc,div_lt_iff₀ v] at e
  apply le_of_mul_le_mul_left _ live
  linarith only [e]

#print axioms dyadic
#print axioms pass
#print axioms axis
#print axioms cool
end Drift
end ObliqueWilson.Time.Staple.Radius
