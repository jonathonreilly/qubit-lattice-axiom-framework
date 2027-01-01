import RadiusPredict

/-! The cost of resampling the sum of the predictions is
bounded by the total loss. Its conditional variance is at least
the squared length times the initial conditional variance. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Sweep
variable {a b s i j : ℕ}

def forecasts (a b : ℕ) (f : Obs G N) (i : ℕ) := readAt β a (b+(i+1)) f
def spread (a : ℕ) (f : Obs G N) := Q β f - Q β (baseAt β a f)

variable (left : 3 ≤ a) (start : a+2 ≤ b) (right : b+s+3 ≤ N)
  (r : (wallsAt N a (b+s)).reads f)
include left start right r

theorem telescope :
    ∑ i ∈ range s, innovation β (b+(i+1)) (forecasts β a b f i) ≤
      Q β f - Q β (readAt β a b f) := by
  let v := fun i => Q β (readAt β a (b+i) f)
  have h : (∑ i ∈ range s, innovation β (b+(i+1)) (forecasts β a b f i)) ≤
      ∑ i ∈ range s, (v (i+1) - v i) :=
    sum_le_sum fun _ m => Sweep.step β left start right r (mem_range.mp m)
  rw [sum_range_sub] at h
  have e : readAt β a (b+s) f = f := Wave.fixed _ ct β r
  unfold v at h
  rwa [e,Nat.add_zero] at h

theorem accumulate :
    (s:ℝ)^2 * spread β a (readAt β a b f) ≤
      spread β a (∑ i ∈ range s, forecasts β a b f i) := by
  let F := ∑ i ∈ range s, forecasts β a b f i
  have e : readAt β a b F = (s:ℝ) • (readAt β a b f) := by
    unfold F
    rw [map_sum]
    have h : ∀ i ∈ range s, readAt β a b (forecasts β a b f i) = readAt β a b f := by
      intro i m
      simpa only [forecasts,Nat.add_zero] using nested β left start right r
        (show 0 ≤ i+1 by omega) (mem_range.mp m)
    rw [sum_congr rfl h,sum_const,card_range,Nat.cast_smul_eq_nsmul]
  have z := Strip.ceiling β (wallsAt N a b) F
  change Q β (readAt β a b F) ≤ Q β F at z
  have u := retain β a b F
  rw [e,map_smul] at u
  rw [e,scaleQ] at z
  change _ ≤ spread β a F
  rw [spread,spread,← u,scaleQ,mul_sub]
  exact sub_le_sub z le_rfl

#print axioms telescope
#print axioms accumulate
end Sweep
end ObliqueWilson.Time.Staple.Radius
