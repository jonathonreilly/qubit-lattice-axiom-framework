import Physical

/-! A limit of errors on correlation differences suffices.
An additive constant may diverge along the approximating grids. -/
open Real Set MeasureTheory Filter
open scoped Topology
namespace Collective
noncomputable section

def changeAt (r : ℕ → ℕ → ℝ) (n j : ℕ) := r n j - r (n+1) j

/-- Only first differences are assumed convergent. The value
at lag zero of the adjusted sequence is fixed by construction. -/
theorem restoreLags (μ : Measure ℝ) (r : ℕ → ℕ → ℝ)
    (conv : ∀ n, Tendsto (changeAt r n) atTop (𝓝 (dropAt μ n))) (n : ℕ) :
    Tendsto (fun j => r n j - r 0 j + corr μ 0) atTop (𝓝 (corr μ n)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    convert ih.sub (conv n) using 1
    · funext j
      simp only [changeAt]
      ring
    · simp [dropAt]

/-- Hand inputs for the Wilson application are convergence to
one phase, the slab bound, its decay on the chosen grids, and
the two actual tests on r. The latter remain open. -/
theorem wallThreshold {I : Type*} (μ : I → Measure ℝ) [∀ i, IsFiniteMeasure (μ i)]
    (spec : ∀ i, ∀ᵐ E ∂μ i, 0 ≤ E)
    (f r err : I → ℕ → ℕ → ℝ)
    (conv : ∀ i n, Tendsto (changeAt (f i) n) atTop (𝓝 (dropAt (μ i) n)))
    (slabBound : ∀ i n, ∀ᶠ j in atTop, |r i n j - f i n j| ≤ err i n j)
    (vanish : ∀ i n, Tendsto (err i n) atTop (𝓝 0))
    {m : ℝ} (hm : 0 < m)
    (test : ∀ i, ∃ᶠ n in atTop, noPositiveExcess (excess (r i) (exp (-m)) n))
    (a : I) {w : ℝ} (hw : 0 < w)
    (witness : ∃ᶠ j in atTop, w ≤ changeAt (r a) 1 j) :
    m ∈ thresholds μ ∧ BddAbove (thresholds μ) ∧
      0 < sSup (thresholds μ) ∧
      sSup (thresholds μ) ≤ log (dropAt (μ a) 0 / dropAt (μ a) 1) := by
  have d (i : I) (n : ℕ) :
      Tendsto (fun j => r i n j - f i n j) atTop (𝓝 0) := by
    have b := slabBound i n
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le'
      (by simpa using (vanish i n).neg) (vanish i n) ?_ ?_
    · exact b.mono fun j h => (abs_le.mp h).1
    · exact b.mono fun j h => (abs_le.mp h).2
  have converge (i : I) (n : ℕ) :
      Tendsto (changeAt (r i) n) atTop (𝓝 (dropAt (μ i) n)) := by
    have h := (conv i n).add ((d i n).sub (d i (n+1)))
    rw [sub_zero, add_zero] at h
    convert h using 1
    funext j
    simp only [changeAt]
    ring
  have present : 0 < dropAt (μ a) 1 := by
    apply hw.trans_le
    by_contra! lt
    obtain ⟨j,g,b⟩ := (witness.and_eventually ((converge a 1).eventually_lt_const lt)).exists
    exact (not_lt.mpr g) b
  let s := fun i n j => r i n j - r i 0 j + corr (μ i) 0
  apply physicalThreshold μ spec s (fun i => restoreLags _ _ (converge i)) hm _ a present
  intro i
  apply (test i).mono
  intro n hn
  have eq : excess (s i) (exp (-m)) n = excess (r i) (exp (-m)) n := by
    funext j
    unfold excess s
    ring
  rwa [eq]

#print axioms restoreLags
#print axioms wallThreshold
end
end Collective
