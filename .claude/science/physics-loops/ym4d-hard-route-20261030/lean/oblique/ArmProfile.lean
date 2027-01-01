import ArmDirect

/-! An arbitrarily late starting point for the charge estimate.
The scaled profile has small oscillation there, even in the
presence of a constant component. -/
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

def profile (j : ℕ) := scaled p (R j)

theorem positive (j : ℕ) : 0 ≤ profile p j :=
  mul_nonneg (pow_nonneg (R_pos _).le _) (p.u _).bounds.1

theorem decreases : Antitone (profile p) := fun i j h =>
  sixth p (R_pos i) (pow_le_pow_right₀ (by norm_num) h)

theorem oscillation {δ : ℝ} (hd : 0 < δ) :
    ∃ d : ℕ, ∀ k, d ≤ k → ∀ l, profile p k - profile p l ≤ δ := by
  let S := Set.range (profile p)
  have b : BddBelow S := ⟨0,by rintro _ ⟨j,rfl⟩; exact positive p j⟩
  obtain ⟨_,⟨d,rfl⟩,le⟩ := exists_lt_of_csInf_lt (show S.Nonempty from Set.range_nonempty _)
    (show sInf S < sInf S + δ by linarith)
  refine ⟨d,fun k hk l => ?_⟩
  have t : sInf S ≤ profile p l := csInf_le b ⟨l,rfl⟩
  linarith only [t,(decreases p hk).trans le.le]

theorem square_R (j : ℕ) : R j ^ 2 = 4^j := by
  unfold R
  rw [← pow_mul,Nat.mul_comm,pow_mul]
  norm_num

theorem R_mono {i j : ℕ} (h : i ≤ j) : R i ≤ R j :=
  pow_le_pow_right₀ (by norm_num) h

def finiteDrop (k l : ℕ) := profile p k - profile p l + R k / R l * profile p k

variable {A : Axis} {D : ℕ} (J : Rotation A D) (hd : 6 ≤ D)
  (rad : Radial p) (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)

include rad upper in
theorem price_reading {k l : ℕ} (h : k < l) :
    StressCharge.reading A (k+1) ≤ 3072 * R k^2 * finiteDrop p k l := by
  have a : 2*R k ≤ R l := by rw [← R_succ]; exact R_mono h
  have b := mul_le_mul_of_nonneg_left (drop p A rad upper (R_pos k) a) (sq_nonneg (R k))
  rw [StressCharge.reading,A.realize _ (R_pos _),R_succ]
  unfold finiteDrop profile
  linarith only [b]

#print axioms decreases
#print axioms oscillation
#print axioms price_reading
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
