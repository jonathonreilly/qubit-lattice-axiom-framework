import Thermal.LiftSeparation

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

/-- Reserve a third of the separation for each enlargement. The
resulting gauge invariant functions are insensitive to independent
link signs. All means and covariances use the original Wilson law. -/
theorem local_reduction (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) {m : ℝ} (hm : 0 < m)
    (d r : ℕ) :
    ∀ᶠ j in atTop, ∀ (N : Sides) (k : ℕ), 24*(d+r+1) ≤ k → (∀ l, k ≤ N l) →
      ∀ A B : Plaquettes N, (∀ p ∈ A, ∀ q ∈ B, gaps (3*k) p.1 q.1) →
      ∀ f g : C(Config N,ℝ), seesBlock A f → (∀ X, |f X| ≤ 1) →
        seesBlock B g → (∀ X, |g X| ≤ 1) →
        let β := betaAt L M (K j) g₀
        (∀ e ∈ blockLinks k A, ∀ l ∈ blockLinks k B, gaps k e.1 l.1) ∧
        localInvariant (blockLinks k A) (localBlock β k A f) ∧
        localInvariant (blockLinks k B) (localBlock β k B g) ∧
        ∀ t c : ℝ, t ≤ 3 * mesh L K j * k →
          |c| * (2 * (A.card:ℝ) + B.card) * mesh L K j ^ d ≤ 1 →
          |c * wilsonCov β f g - c * wilsonCov β (localBlock β k A f) (localBlock β k B g)| ≤
            mesh L K j ^ r * Real.exp (-m*t) := by
  filter_upwards [block_rate hL hw (show 0 < 3*m by positivity) d r] with j h
  intro N k hk hn A B hs f g hf hf' hg hg'
  refine ⟨link_separation hs,local_invariant _ _ hf hf',local_invariant _ _ hg hg',?_⟩
  intro t c ht hc
  have hN (i l : Dir) (_ : i ≠ l) : canReflect N i ∨ canReflect N l :=
    Or.inl (le_trans (by omega : 2 ≤ k) (hn i))
  have he (p) (hp : p ∈ A) (q) (hq : q ∈ B) : ¬faceBox k p q := by
    obtain ⟨i,hi⟩ := hs p hp q hq
    intro hu
    have := hu i
    omega
  have hr := h N hN k hk hn A B he f g hf hf' hg hg' (t/3) c (by linarith only [ht]) hc
  rwa [show -(3*m)*(t/3) = -m*t by ring] at hr

#print axioms local_reduction
end
end GapChain.Thermal
