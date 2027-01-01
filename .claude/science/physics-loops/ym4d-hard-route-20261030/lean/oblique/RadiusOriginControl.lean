import RadiusOriginFinite

/-! A subsequence with bounded earlier ratios at arbitrarily small physical times has one common nonzero limit represented on the whole open time half-line. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

open Shear.Smear Shear.Probe Shear.Probe.LocalTime Real
variable (L : Mesh)

def control (φ : ℕ → ℕ) := ∀ t : ℝ, 0 < t → ∃ δ : ℝ, 0 < δ ∧ δ < 1 ∧ δ < t ∧ bounded L φ δ

def all_times (φ : ℕ → ℕ) (f : ℝ → ℝ) := ∀ t : ℝ, 0 < t →
  ∀ a : ℕ → ℕ, Averages.AtTime L a t →
    Tendsto (fun n => value L (φ n) (a (φ n))) atTop (𝓝 (f t))

theorem unit_heat (μ : Weights) : signal μ 1 = 1 := by
  rw [signal,original,weighted _ measurable_energy.exp (fun x => (exp_pos _).le)]
  apply integral_eq_const
  refine Eventually.of_forall fun x => ?_
  rw [neg_one_mul,← exp_add,add_neg_cancel,exp_zero]

theorem strict {μ : Weights} (h : ready μ) {t : ℝ} (a : 0 < t) : 0 < signal μ t := by
  have z : NeZero (original μ) := by
    constructor
    intro e
    have k := unit_heat μ
    rw [signal,e,integral_zero_measure] at k
    exact zero_ne_one k
  exact integral_exp_pos (h _ a)

variable {φ : ℕ → ℕ} {u : ℝ → ℝ} {μ : Weights} (i : StrictMono φ) (l : realizes L φ u)
  (rep : produces μ u)
include i l rep

variable (c : control L φ)
include c

theorem construction : ready μ ∧ all_times L φ (signal μ) := by
  constructor
  · intro t a
    obtain ⟨δ,p,r,d,h⟩ := c t a
    exact finite_from_bound L p i l rep r h d
  intro t a k x
  obtain ⟨δ,p,r,d,h⟩ := c t a
  exact earlier_limit L p i l rep r h d x

#print axioms unit_heat
#print axioms strict
#print axioms construction
end ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin
