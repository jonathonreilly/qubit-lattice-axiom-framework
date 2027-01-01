import ArmEnclosure

/-! Equivalent finite tests for the signed mean. Only free
resamplings of a site and its mirror enter the centering
constraints. Boundary tests are arbitrary continuous functions. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
variable (L : Mesh)

def upperSum (m : ℕ) (a b : ℕ → ℝ) :=
  ∑ j ∈ range m, R j ^ 8 * (b j - 64 * a (j+1))

def Feasible (m n : ℕ) (ε : ℝ) : Prop :=
  ∃ a b, Enclosure L m n a b ∧ upperSum m a b ≤ m * ε * a 0

def Resampling : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ n : ℕ in atTop, Feasible L m n ε

theorem diagonal_sum (m n : ℕ) :
    upperSum m (readings L n) (readings L n) = sumDiff L (Circle.localBlock L) m n := by
  unfold upperSum sumDiff
  apply sum_congr rfl
  intro j _
  unfold readings Recovery.difference
  rw [show R 1 ^ 6 = 64 by norm_num [R]]

theorem finite_iff {m n : ℕ} (r : Ready L m n) {ε : ℝ} (ep : 0 ≤ ε) :
    Feasible L m n ε ↔
      sumDiff L (Circle.localBlock L) m n ≤ m * ε * lag L (Circle.localBlock L) n 1 := by
  have a : readings L n 0 = lag L (Circle.localBlock L) n 1 := by rw [readings,pow_zero]
  rw [← a,← diagonal_sum]
  constructor
  · rintro ⟨l,u,h,b⟩
    have c := sandwich L r h
    refine le_trans ?_ (b.trans (mul_le_mul_of_nonneg_left (c 0 (Nat.zero_le _)).1
      (mul_nonneg (Nat.cast_nonneg m) ep)))
    apply sum_le_sum
    intro j hj
    have v := mem_range.mp hj
    exact mul_le_mul_of_nonneg_left (sub_le_sub (c j v.le).2
      (mul_le_mul_of_nonneg_left (c (j+1) v).1 (by norm_num))) (by positivity)
  exact fun h => ⟨_,_,attained L r,h⟩

theorem resampling_iff : Resampling L ↔ Cheap L (Circle.localBlock L) := by
  constructor
  · intro h ε ep
    refine (h ε ep).mono fun m hm => ?_
    exact (hm.and_eventually (room_all L m)).mono fun _ k =>
      (finite_iff L k.2 ep.le).mp k.1
  intro h ε ep
  refine (h ε ep).mono fun m hm => ?_
  exact (hm.and_eventually (room_all L m)).mono fun _ k =>
    (finite_iff L k.2 ep.le).mpr k.1

#print axioms diagonal_sum
#print axioms finite_iff
#print axioms resampling_iff
end Arm
end ObliqueWilson.Time.Shear.Ward
