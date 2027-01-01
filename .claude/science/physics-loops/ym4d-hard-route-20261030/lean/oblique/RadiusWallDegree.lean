import RadiusWallMoment

/-! Choose the same odd polynomial for all even volumes and all couplings up to K. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

variable (S : Finset G.Carrier) {K : ℝ} (kp : 0 ≤ K)

def large (K : ℝ) := 8-128*(radius K/256)
def small (K : ℝ) := 8-radius K

include kp
theorem roll : 1 ≤ small K ∧ small K < large K := by
  unfold small large
  constructor <;> linarith only [(radius_spec kp).1,(radius_spec kp).2.1]

theorem degree : ∃ k : ℕ, 2 * bill S K * loss K * (small K ^ k)^2 ≤ (large K ^ k)^2 := by
  obtain ⟨e,a⟩ := roll kp
  have s : 0 < small K := by linarith
  have b : 1 < (large K / small K)^2 := one_lt_pow₀ ((one_lt_div s).mpr a) (by decide)
  obtain ⟨k,m⟩ := pow_unbounded_of_one_lt (2*bill S K*loss K) b
  rw [← pow_mul,mul_comm 2 k,pow_mul,div_pow,div_pow] at m
  exact ⟨k,((lt_div_iff₀ (by positivity)).mp m).le⟩

theorem uniform_signal :
    ∃ q : ℝ, 0 < q ∧ ∃ k : ℕ, ∀ {N : ℕ} [NeZero N] {B : ℕ} {β : ℝ},
      N = 2*B → 4 ≤ B → 0 ≤ β → β ≤ K →
      q * Split.Z G N β ≤ signalMoment β B N k := by
  obtain ⟨T,v⟩ := cover (show 0 < radius K/256 from div_pos (radius_spec kp).1 (by norm_num))
  obtain ⟨k,h⟩ := degree T kp
  have b := bill_pos T K
  have d : 0 < factor K := Real.exp_pos _
  refine ⟨1/(2*bill T K*factor K),by positivity,k,?_⟩
  intro N n B β per size bp bk
  have a := (roll kp).1.trans (roll kp).2.le
  have w : (large K ^ k)^2 ≤ bill T K * Q β (power N k) :=
    cover_mass β T v (by omega) (zero_le_one.trans a) k bp bk
  have z := Information.Z_pos G ct N β
  have y := recovery β per size bp bk k
  rw [div_mul_eq_mul_div,one_mul,div_le_iff₀ (by positivity)]
  have u := one_le_pow₀ (n:=2) (one_le_pow₀ (n:=k) a)
  unfold small at h
  linarith only [mul_le_mul_of_nonneg_right h z.le,
    mul_le_mul_of_nonneg_right w z.le,mul_le_mul_of_nonneg_right u z.le,
    mul_le_mul_of_nonneg_left y b.le]

#print axioms roll
#print axioms degree
#print axioms uniform_signal
end Surface
end ObliqueWilson.Time.Staple.Radius
