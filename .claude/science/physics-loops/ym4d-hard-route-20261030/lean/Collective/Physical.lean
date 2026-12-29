import Threshold

/-! Pass through limits at fixed physical lags. No uniformity
of the cutoff error in lag or in the reading is needed. -/
open Real Set MeasureTheory Filter
open scoped Topology
namespace Collective
noncomputable section

def noPositiveExcess (f : ℕ → ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ᶠ j in atTop, f j ≤ ε

theorem excessLimit {f : ℕ → ℝ} {x : ℝ} (h : Tendsto f atTop (𝓝 x)) :
    noPositiveExcess f ↔ x ≤ 0 := by
  constructor
  · intro small
    by_contra! pos
    obtain ⟨j,good,bad⟩ := ((small (x/2) (by linarith)).and_eventually
      (h.eventually_const_lt (show x/2 < x by linarith))).exists
    exact (not_lt.mpr good) bad
  · intro nonpos ε he
    exact ((h.eventually_lt_const (nonpos.trans_lt he)).mono
      (fun _ t => le_of_lt t)).frequently

def excess (r : ℕ → ℕ → ℝ) (q : ℝ) (n j : ℕ) :=
  (r (n+1) j - r (n+2) j) - q * (r n j - r (n+1) j)

theorem lagLimit {μ : Measure ℝ} [IsFiniteMeasure μ]
    (spec : ∀ᵐ E ∂μ, 0 ≤ E) {m : ℝ} (hm : 0 < m)
    (r : ℕ → ℕ → ℝ) (conv : ∀ n, Tendsto (r n) atTop (𝓝 (corr μ n))) :
    aboveZero μ m ↔ ∃ᶠ n in atTop, noPositiveExcess (excess r (exp (-m)) n) := by
  rw [lagCriterion spec hm]
  have step (n : ℕ) : noPositiveExcess (excess r (exp (-m)) n) ↔
      dropAt μ (n+1) ≤ exp (-m) * dropAt μ n := by
    have t : Tendsto (excess r (exp (-m)) n) atTop
        (𝓝 (dropAt μ (n+1) - exp (-m) * dropAt μ n)) :=
      ((conv (n+1)).sub (conv (n+2))).sub
        (((conv n).sub (conv (n+1))).const_mul _)
    rw [excessLimit t, sub_nonpos]
  simp only [step]

variable {I : Type*}

def thresholds (μ : I → Measure ℝ) :=
  {m : ℝ | 0 < m ∧ ∀ i, aboveZero (μ i) m}

/-- The common lower bound is positive and its supremum finite
if a single reading has nonzero drop at lag one. -/
theorem physicalThreshold (μ : I → Measure ℝ) [∀ i, IsFiniteMeasure (μ i)]
    (spec : ∀ i, ∀ᵐ E ∂μ i, 0 ≤ E)
    (r : I → ℕ → ℕ → ℝ)
    (conv : ∀ i n, Tendsto (r i n) atTop (𝓝 (corr (μ i) n)))
    {m : ℝ} (hm : 0 < m)
    (test : ∀ i, ∃ᶠ n in atTop, noPositiveExcess (excess (r i) (exp (-m)) n))
    (a : I) (witness : 0 < dropAt (μ a) 1) :
    m ∈ thresholds μ ∧ BddAbove (thresholds μ) ∧
      0 < sSup (thresholds μ) ∧
      sSup (thresholds μ) ≤ log (dropAt (μ a) 0 / dropAt (μ a) 1) := by
  have hit : m ∈ thresholds μ :=
    ⟨hm, fun i => (lagLimit (spec i) hm (r i) (conv i)).mpr (test i)⟩
  have up : log (dropAt (μ a) 0 / dropAt (μ a) 1) ∈ upperBounds (thresholds μ) := by
    intro t ht
    have h := lagForward (spec a) (ht.2 a) 0
    rw [exp_neg, ← div_eq_inv_mul] at h
    have p := (le_div_iff₀ (exp_pos t)).mp h
    have le : exp t ≤ dropAt (μ a) 0 / dropAt (μ a) 1 :=
      (le_div_iff₀ witness).mpr (by rwa [mul_comm])
    simpa using log_le_log (exp_pos t) le
  have bdd : BddAbove (thresholds μ) := ⟨_, up⟩
  exact ⟨hit, bdd, hm.trans_le (le_csSup bdd hit), csSup_le ⟨m,hit⟩ up⟩

#print axioms excessLimit
#print axioms lagLimit
#print axioms physicalThreshold
end
end Collective
