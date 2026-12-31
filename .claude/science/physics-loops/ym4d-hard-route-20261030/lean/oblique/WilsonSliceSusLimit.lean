import WilsonSliceSusGrid

/-!
Below the indicated susceptibility growth, affine trials cannot
meet the one-plane lower bound. The hypothesis concerns unmarked
measurements, with no sum over the supports of the trials.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
open Filter Topology StressCharge Curvature ObliqueWilson.Time.Dyadic Wave.Band.Transverse

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (matchAxis : matched p G u l w)

include matchAxis

theorem exclude {m : ℕ} (hm : 3 ≤ m) (live : 0 < Z p 3)
    (small : Tendsto (fun i => ratio (u i)) l (𝓝 0)) :
    ∀ᶠ i in l, room (u i) (m+1) → ∀ D g, uses (u i) D g m →
      measured (probeAt (u i) g) (2^m) < 72*signal (sample (u i) G) (2^m) := by
  have a : Tendsto (fun i => (weights m * ratio (u i)) *
      (w i^2 * pair G (u i).beta (location (u i) 0))) l (𝓝 ((weights m * 0) * Z p 0)) :=
    (small.const_mul _).mul (matchAxis 0)
  have b : Tendsto (fun i => 72*H 8 * (w i^2 * pair G (u i).beta (location (u i) 3)))
      l (𝓝 (72*H 8 * Z p 3)) := (matchAxis 3).const_mul _
  have k : (weights m * 0) * Z p 0 < 72 * H 8 * Z p 3 := by
    rw [mul_zero,zero_mul]
    exact mul_pos (by norm_num [H]) live
  filter_upwards [a.eventually_lt b k] with i hi
  intro ok D g t
  by_contra! bad
  have r := Columns.necessary (u i) ok t hm bad
  rw [Dyadic.diagonal,Dyadic.diagonal] at r
  linarith only [hi,mul_le_mul_of_nonneg_left r (sq_nonneg (w i))]

theorem obstruction {m : ℕ} (hm : 3 ≤ m) (live : 0 < Z p 3)
    (success : ∃ᶠ i in l, room (u i) (m+1) ∧ ∃ D g, uses (u i) D g m ∧
      72*signal (sample (u i) G) (2^m) ≤ measured (probeAt (u i) g) (2^m)) :
    ∃ ε : ℝ, 0 < ε ∧ ∃ᶠ i in l, ε ≤ ratio (u i) := by
  by_contra! h
  have pos (i : ι) : 0 ≤ ratio (u i) := by
    unfold ratio Response.penalty
    have := cost_nn (u i).beta (periodN (u i)) (half (u i))
    positivity
  have sm : Tendsto (fun i => ratio (u i)) l (𝓝 0) :=
    tendsto_order.mpr ⟨fun _ ha => Eventually.of_forall fun i => ha.trans_le (pos i),h⟩
  obtain ⟨i,⟨ok,D,g,t,r⟩,s⟩ := (success.and_eventually (exclude u l w p matchAxis hm live sm)).exists
  exact not_lt.mpr r (s ok D g t)

#print axioms exclude
#print axioms obstruction

end ObliqueWilson.Time.Columns
