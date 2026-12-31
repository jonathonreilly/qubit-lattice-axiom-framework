import WilsonSliceAffineGrid

/-!
If the weighted sum of individual plaquette autocorrelations is
small, no affine choice on these supports reaches the critical
reading. The cutoff hypothesis on the autocorrelations is explicit.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Filter Topology Finset StressCharge
namespace ObliqueWilson.Time.Curvature
open Fold Wave Response Wave.Band.Transverse ObliqueWilson.Time.Dyadic
attribute [local instance] Response.countable Response.prob

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (matchAxis : matched p G u l w)
  (D : ∀ i, ℕ → Finset (Face (periodN (u i))))

include matchAxis

theorem below {m : ℕ} (hm : 3 ≤ m) {x : ℝ}
    (cost : Tendsto (fun i => traceCost (u i) (D i) m) l (𝓝 x))
    (small : x * Z p 0 < 72 * H 8 * Z p 3) :
    ∀ᶠ i in l, room (u i) (m+1) → ∀ g, uses (u i) (D i) g m →
      measured (probeAt (u i) g) (2^m) < 72*signal (sample (u i) G) (2^m) := by
  have a : Tendsto (fun i => traceCost (u i) (D i) m *
      (w i^2 * pair G (u i).beta (location (u i) 0))) l (𝓝 (x * Z p 0)) :=
    cost.mul (matchAxis 0)
  have b : Tendsto (fun i => 72*H 8 * (w i^2 * pair G (u i).beta (location (u i) 3)))
      l (𝓝 (72*H 8 * Z p 3)) := (matchAxis 3).const_mul _
  filter_upwards [a.eventually_lt b small] with i hi
  intro ok g t
  by_contra! bad
  have r := necessary (u i) (D i) ok t hm bad
  rw [Dyadic.diagonal,Dyadic.diagonal] at r
  linarith only [hi,mul_le_mul_of_nonneg_left r (sq_nonneg (w i))]

theorem vanishing {m : ℕ} (hm : 3 ≤ m) (live : 0 < Z p 3)
    (loss : ∀ j ∈ Ico 5 (2^m+1), Tendsto (fun i => costAt (u i) (D i) j) l (𝓝 0)) :
    ∀ᶠ i in l, room (u i) (m+1) → ∀ g, uses (u i) (D i) g m →
      measured (probeAt (u i) g) (2^m) < 72*signal (sample (u i) G) (2^m) := by
  apply below u l w p matchAxis D hm (x:=0)
  · have a := tendsto_finsetSum (Ico 5 (2^m+1)) fun j hj => (loss j hj).const_mul (U j)
    simpa only [mul_zero,sum_const_zero,traceCost,measured] using a
  rw [zero_mul]
  exact mul_pos (by norm_num [H]) live

#print axioms below
#print axioms vanishing
end ObliqueWilson.Time.Curvature
