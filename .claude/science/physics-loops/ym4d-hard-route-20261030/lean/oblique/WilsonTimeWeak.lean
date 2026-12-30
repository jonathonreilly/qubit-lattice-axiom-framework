import WilsonTimeCold
import WilsonTimeFace

/-!
Volume-independent estimates for the bare stress pair. Positions
and periods may be chosen after the coupling. A diverging
normalization can defeat this estimate.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Filter Real
namespace ObliqueWilson.Time.Pressure

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (unit : G.normalizedRealTrace 1 = 1)
  (tr : ∀ x, |G.normalizedRealTrace x| ≤ 1)

include ct tr

theorem estimate {N : ℕ} [NeZero N] {β δ : ℝ} (bp : 0 < β)
    {O : Set G.Carrier} (s : small G O δ) (p : 0 ≤ δ) (o : IsOpen O) (one : 1 ∈ O)
    (y : Site N) :
    |pair G β y| ≤ 256*δ - 64*log ((haar G).real O)/β := by
  apply le_of_mul_le_mul_left _ (count_pos N)
  refine (all_pairs tr ct β y).trans ?_
  exact (mul_le_mul_of_nonneg_left (cost (N := N) ct bp s p o one)
    (by norm_num : (0:ℝ) ≤ 16)).trans_eq (by ring)

include unit

theorem uniform {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ β : ℝ in atTop, ∀ N : ℕ, ∀ [NeZero N], ∀ y : Site N, |pair G β y| < ε := by
  obtain ⟨O,o,one,s⟩ := patch ct unit (show 0 < ε/512 by positivity)
  filter_upwards [eventually_gt_atTop (0:ℝ),
    eventually_gt_atTop (-128*log ((haar G).real O)/ε)] with β bp b
  intro N h y
  apply lt_of_le_of_lt (estimate ct tr bp s (by positivity) o one y)
  have a := (div_lt_iff₀ ep).mp b
  field_simp
  linarith only [a]

theorem tends {ι : Type*} (l : Filter ι) (u : ι → Cutoff)
    (cold : Tendsto (fun i => (u i).beta) l atTop)
    (y : ∀ i, Site (Fold.periodN (u i))) :
    Tendsto (fun i => pair G (u i).beta (y i)) l (nhds 0) := by
  apply Metric.tendsto_nhds.mpr
  intro ε ep
  filter_upwards [cold.eventually (uniform ct unit tr ep)] with i h
  rw [Real.dist_eq,sub_zero]
  exact h _ (y i)

#print axioms estimate
#print axioms uniform
#print axioms tends
end ObliqueWilson.Time.Pressure
