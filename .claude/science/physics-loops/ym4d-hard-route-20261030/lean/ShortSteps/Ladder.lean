import Band
import Passage

namespace GapChain.ShortSteps
noncomputable section

def reaches (k : ℕ) (b : ℝ) := 0 < b ∧ high ≤ pressure (size k) b

def firstTimes (τ : ℕ → ℝ) : Prop := ∀ k, 1/2000 < τ k ∧ pressure (size k) (τ k) = high ∧
  ∀ b, 0 < b → b < τ k → pressure (size k) b < high

theorem first_all (h : ∀ k, ∃ b, reaches k b) : ∃ τ, firstTimes τ := by
  have hx (k : ℕ) :
      ∃ t, 1/2000 < t ∧ pressure (size k) t = high ∧
        ∀ b, 0 < b → b < t → pressure (size k) b < high := by
    obtain ⟨b,hb,hh⟩ := h k
    have hs : (1/2000:ℝ) < b := by
      by_contra! hsmall
      linarith [start hb hsmall k,spread]
    have hc : Continuous (pressure (size k)) := continuous_iff_continuousAt.mpr
      fun x => (pressure_deriv _ x).continuousAt
    obtain ⟨t,ht,he,hp⟩ := first_hit hc hs.le
      (by linarith [spread,start (by norm_num : (0:ℝ) < 1/2000) le_rfl k] :
        pressure (size k) (1/2000) < high) hh
    refine ⟨t,ht,he,fun y hy hyt => ?_⟩
    rcases le_total (1/2000) y with h₁ | h₂
    · exact hp y h₁ hyt
    · linarith [spread,start hy h₂ k]
  exact ⟨fun k => (hx k).choose, fun k => (hx k).choose_spec⟩

def slopeAt (σ : ℕ → ℝ) (k : ℕ) : ℝ := excess (size (k+1)) (σ k)

def windows (τ σ : ℕ → ℝ) : Prop := ∀ k, τ k < σ k ∧ σ k < τ (k+1) ∧
  low < pressure (size (k+1)) (σ k) ∧ pressure (size (k+1)) (σ k) < high ∧
  0 < slopeAt σ k ∧ (high-low) / slopeAt σ k ≤ τ (k+1)-τ k

theorem ordered {τ : ℕ → ℝ} (ht : firstTimes τ) : ∃ σ, windows τ σ := by
  have between (k : ℕ) : ∃ x, τ k < x ∧ x < τ (k+1) ∧
      low < pressure (size (k+1)) x ∧ pressure (size (k+1)) x < high ∧
      0 < excess (size (k+1)) x ∧
      (high-low) / excess (size (k+1)) x ≤ τ (k+1)-τ k := by
    obtain ⟨ha,hea,hpa⟩ := ht k
    obtain ⟨hb,heb,hpb⟩ := ht (k+1)
    obtain ⟨hn,hm,hr⟩ := sizes k
    have hab : τ k < τ (k+1) := by
      by_contra! hrev
      have hp : pressure (size k) (τ (k+1)) ≤ high := by
        rcases hrev.eq_or_lt with he | he
        · rw [he,hea]
        · exact (hpa _ (by linarith) he).le
      linarith [spread,band_step (by linarith : 0 < τ (k+1)) hn hm hr hp]
    exact band_point (pressure_deriv (size (k+1))) hab (by linarith [spread] : low < high)
      (band_step (by linarith) hn hm hr hea.le) heb
      (fun y hy => hpb y (by linarith))
  exact ⟨fun k => (between k).choose,fun k => (between k).choose_spec⟩

theorem cumulative {τ σ : ℕ → ℝ} (hw : windows τ σ) (k : ℕ) :
    ∑ i ∈ Finset.range k, (high-low) / slopeAt σ i ≤ τ k - τ 0 := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ]
    linarith only [ih,(hw k).2.2.2.2.2]

/-- In the first ceil(14 β) steps fewer than half the selected
couplings can have total action difference at most 1/60. -/
theorem majority {τ σ : ℕ → ℝ} (hw : windows τ σ) {β : ℝ} {N : ℕ}
    (hN : 14*β ≤ N)
    (h : (∑ i ∈ Finset.range N, (high-low) / slopeAt σ i) < β) :
    2 * ((Finset.range N).filter fun i => slopeAt σ i ≤ 1/60).card < N := by
  let s := (Finset.range N).filter fun i => slopeAt σ i ≤ 1/60
  have hsum : (s.card:ℝ) * (1/7) < β := calc
    _ = ∑ _i ∈ s, (1/7:ℝ) := by rw [Finset.sum_const, nsmul_eq_mul]
    _ ≤ ∑ i ∈ s, (high-low) / slopeAt σ i := by
      apply Finset.sum_le_sum
      intro i hi
      apply (le_div_iff₀ (hw i).2.2.2.2.1).mpr
      have hh : slopeAt σ i ≤ 1/60 := (Finset.mem_filter.mp hi).2
      linarith [spread]
    _ ≤ ∑ i ∈ Finset.range N, (high-low) / slopeAt σ i :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _) fun i _ _ =>
        div_nonneg (by linarith [spread]) (hw i).2.2.2.2.1.le
    _ < β := h
  have : (2:ℝ) * s.card < N := by linarith
  exact_mod_cast this

#print axioms majority
#print axioms first_all
#print axioms ordered
#print axioms cumulative
end
end GapChain.ShortSteps
