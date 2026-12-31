import WilsonPlanePeriodize

/-! A countable table of centered plaquette products, for any
second-countable gauge model with continuous trace. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave

abbrev Tuple := Σ k : ℕ, Fin k → Cell

def fluctuation {N : ℕ} [NeZero N] (G : GaugeModel) (β : ℝ) (v : Cell) (U : Field G N) :=
  YangMills.Wilson.energy G U (torus N v) -
    ∫ V, YangMills.Wilson.energy G V (torus N v) ∂law G N β

def table (G : GaugeModel) (L K m : ℕ) [NeZero L] (β : ℝ) (x : Tuple) :=
  ∫ U, ∏ i, fluctuation G β (x.2 i) U ∂law G (siteCount L m K) β

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) {N : ℕ} [NeZero N] (β : ℝ)

def bound := 1 + ‖(⟨G.normalizedRealTrace,ct⟩ : C(G.Carrier,ℝ))‖

include ct

omit [SecondCountableTopology G.Carrier] in
theorem fluctuation_cont (v : Cell) :
    Continuous (fluctuation (N:=N) G β v) :=
  (face_cont G ct _).sub continuous_const

theorem expectation {g : Field G N → ℝ} (h : Continuous g) {M : ℝ} (v : ∀ U, |g U| ≤ M) :
    |∫ U, g U ∂law G N β| ≤ M := by
  let := probability (N:=N) G ct β
  have a := integral_mono (Information.integrable (law G N β) h).abs (integrable_const M) v
  rw [integral_const,probReal_univ,one_smul] at a
  exact abs_integral_le_integral_abs.trans a

theorem fluctuation_bound (v : Cell) (U : Field G N) :
    |fluctuation G β v U| ≤ 2 * bound ct := by
  have h (V : Field G N) : |YangMills.Wilson.energy G V (torus N v)| ≤ bound ct := by
    unfold YangMills.Wilson.energy bound
    apply (abs_sub _ _).trans
    rw [abs_one,← Real.norm_eq_abs]
    exact add_le_add le_rfl ((⟨_,ct⟩ : C(G.Carrier,ℝ)).norm_coe_le_norm _)
  rw [two_mul]
  exact (abs_sub _ _).trans (add_le_add (h U) (expectation ct β (face_cont _ ct _) h))

#print axioms expectation
#print axioms fluctuation_bound
end ObliqueWilson.Time.Smeared
