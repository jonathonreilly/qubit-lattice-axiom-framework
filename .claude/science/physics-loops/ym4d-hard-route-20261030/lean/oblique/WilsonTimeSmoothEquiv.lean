import WilsonTimeSmoothGap

/-!
The signed sum can be tested on any cofinal selection at
each sufficiently late scale. A spectral gap forces the
strict bound eventually at each of those scales.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Filter StressCharge
namespace ObliqueWilson.Time.Angular
open ObliqueWilson.Time.Dyadic

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Window)
  {G : GaugeModel} {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)
  {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  (sup : supported p A) (live : p.law.μ ≠ 0)
  (matched : Matches p L u l w G)
include sup live matched

theorem required (g : Gap A) :
    ∀ᶠ k : ℕ in atTop, ∀ᶠ i in l, 257 * bare G L (u i) (k+1) < bare G L (u i) k := by
  have h := strict p L sup live (fun k => (integrate L p (matched k).1).1) g
  filter_upwards [h] with k e
  have a := ((convergence p L u l w matched (k+1)).const_mul 257).eventually_lt
    (convergence p L u l w matched k) e
  filter_upwards [a] with i b
  apply lt_of_mul_lt_mul_left _ (sq_nonneg (w i))
  rwa [mul_left_comm]

include P hd curl in
theorem criterion [l.NeBot] :
    Gap A ↔ ∀ᶠ k : ℕ in atTop, ∃ᶠ i in l,
      257 * bare G L (u i) (k+1) ≤ bare G L (u i) k := by
  refine ⟨fun g => ?_,sufficient p L u l w P hd curl matched⟩
  filter_upwards [required p L u l w sup live matched g] with k h
  exact (h.mono (fun _ t => t.le)).frequently

#print axioms required
#print axioms criterion
end ObliqueWilson.Time.Angular
