import Thermal.ChannelForm

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
variable {X : Type} [TopologicalSpace X] [CompactSpace X]
  [MeasurableSpace X] [BorelSpace X] {μ : Measure X} [IsFiniteMeasure μ]

/-- Add the next summand to P and alternate signs in Q, starting
with a positive sign at the newest layer. -/
inductive ChannelSum (A : ℕ → C(X,ℝ) → Prop) : ℕ → C(X,ℝ) → C(X,ℝ) → Prop
  | first {f} (hf : A 0 f) : ChannelSum A 0 f f
  | step {n P Q f} (s : ChannelSum A n P Q) (hf : A (n+1) f) (w : ℝ) :
      ChannelSum A (n+1) (P+w • f) (w • f-Q)

def channelBalance (μ : Measure X) (r : ℝ) (P Q : C(X,ℝ)) : ℝ :=
  (r+1)^2 * channelForm μ Q Q - (r-1)^2 * channelForm μ P P

def ChannelCompare (μ : Measure X) (A : ℕ → C(X,ℝ) → Prop) (r : ℝ) : Prop :=
  ∀ n P Q, ChannelSum A n P Q → 0 ≤ channelBalance μ r P Q

def ChannelNested (μ : Measure X) (h : ℕ → C(X,ℝ)) : Prop :=
  ∀ i j, i ≤ j → channelForm μ (h i) (h j) = channelForm μ (h j) (h j)

variable {A : ℕ → C(X,ℝ) → Prop} {h : ℕ → C(X,ℝ)} {r : ℝ}

/-- The whole interior cancels. The only cost left before the last
step is the difference of the first two second moments. -/
theorem channel_train (ha : ∀ i, A i (h i)) (hn : ChannelNested μ h) (r : ℝ) (n : ℕ) :
    ∃ P Q, ChannelSum A (n+1) P Q ∧
      channelBalance μ r P Q = 4*r*(channelForm μ (h 0) (h 0) - channelForm μ (h 1) (h 1)) ∧
      ∀ j, n+1 ≤ j →
        channelForm μ P (h j) = (r+1)*r^n*channelForm μ (h j) (h j) ∧
        channelForm μ Q (h j) = (r-1)*r^n*channelForm μ (h j) (h j) := by
  induction n with
  | zero =>
    refine ⟨_,_,(ChannelSum.first (ha 0)).step (ha 1) r,?_,?_⟩
    · unfold channelBalance
      rw [channel_minus,channel_plus,hn 0 1 (by decide)]
      ring
    · intro j hj
      rw [channel_add,channel_sub,channel_smul,hn 0 j (by omega),hn 1 j hj]
      constructor <;> ring
  | succ n ih =>
    obtain ⟨P,Q,hc,he,hi⟩ := ih
    let w := (r^2-1)*r^n
    refine ⟨_,_,hc.step (ha (n+2)) w,?_,?_⟩
    · rw [← he]
      unfold channelBalance
      rw [channel_minus,channel_plus,(hi (n+2) (by omega)).1,(hi (n+2) (by omega)).2]
      unfold w
      ring
    · intro j hj
      rw [channel_add,channel_sub,channel_smul,hn (n+2) j hj,
        (hi j (by omega)).1,(hi j (by omega)).2,pow_succ]
      unfold w
      constructor <;> ring

theorem channel_stop (ha : ∀ i, A i (h i)) (hn : ChannelNested μ h)
    (hc : ChannelCompare μ A r) (hr : 1 < r) (n : ℕ) :
    ((r-1)*r^(n+1))^2 * channelForm μ (h (n+2)) (h (n+2)) ≤
      r * channelForm μ (h 0) (h 0) := by
  obtain ⟨P,Q,hs,he,hi⟩ := channel_train ha hn r n
  have hlast := hc _ _ _ (hs.step (ha (n+2)) ((r-1)*r^n))
  unfold channelBalance at he hlast
  rw [channel_minus,channel_plus,(hi (n+2) (by omega)).1,(hi (n+2) (by omega)).2] at hlast
  rw [pow_succ r n]
  linarith only [he,hlast,mul_nonneg (show 0 ≤ r by linarith) (channel_pos μ (h 1))]

#print axioms channel_train
#print axioms channel_stop
end
end GapChain.Thermal
