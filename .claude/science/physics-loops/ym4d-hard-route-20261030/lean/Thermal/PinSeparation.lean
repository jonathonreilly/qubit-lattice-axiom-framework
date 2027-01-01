import Thermal.PinFloor

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Filter Wilson.Assembly ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

/-- Two collars next to opposite slices fit even with a fixed
positive physical distance between their closest links. -/
theorem pin_separation {a T : ℝ} {d : ℕ} (ha : 0 < a) (hT : 0 < T)
    (hd : 0 < d) (hs : a*d ≤ T/4096) :
    ∃ t l : ℕ, 800 ≤ period t ∧ a*((period t:ℝ)+4) ≤ T ∧
      d < l ∧ l+d = t+1 ∧ T/8 ≤ a*((l:ℝ)-d) := by
  let t := ⌈T/(4*a)⌉₊
  have h1 : T ≤ t * (4*a) := (div_le_iff₀ (by positivity)).mp (Nat.le_ceil _)
  have h2 : ((t:ℝ)-1)*(4*a) < T := (lt_div_iff₀ (by positivity)).mp
    (sub_lt_iff_lt_add.mpr (Nat.ceil_lt_add_one (by positivity)))
  have hd' : (1:ℝ) ≤ d := by exact_mod_cast hd
  have hp := le_mul_of_one_le_right ha.le hd'
  have ht : (1024:ℝ) ≤ t := le_of_mul_le_mul_left (by linarith only [hp,hs,h1]) ha
  have ht' : 1024 ≤ t := by exact_mod_cast ht
  have hh : (2:ℝ)*d ≤ t := le_of_mul_le_mul_left (by linarith only [hs,h1,hT]) ha
  have hh' : 2*d ≤ t := by exact_mod_cast hh
  refine ⟨t,t+1-d,by unfold period; omega,?_,by omega,by omega,?_⟩
  · unfold period
    push_cast
    linarith only [hp,hs,h2,hT]
  rw [Nat.cast_sub (by omega : d ≤ t+1)]
  push_cast
  linarith only [hs,h1,hT,ha]

def pinSignal (β : ℝ) (t l d : ℕ) (c : ℝ) :=
  let N := sides (t+t+2) (testCube t)
  ∃ (ι : Type) (_ : Fintype ι) (_ : Nonempty ι) (F G : ι → Config N → ℝ),
    (∀ i, pinReads (stripGrid N) (pinMid t t) 0 d (F i)) ∧
    (∀ i, pinReads (stripGrid N) (pinMid t t) l d (G i)) ∧ c < pinScore β F G

theorem pin_signal {β c : ℝ} {t l d : ℕ} (h : ¬ pinSmall β t c)
    (hd : pinDepth β ≤ d) (hs : d < l) (he : l+d = t+1) : pinSignal β t l d c := by
  by_contra hn
  refine h ⟨0,l,d,hd,by omega,he.le,?_⟩
  intro ι fi ni F G hf hg
  exact le_of_not_gt fun hgt => hn ⟨ι,fi,ni,F,G,hf,hg,hgt⟩

#print axioms pin_separation
#print axioms pin_signal
end
end GapChain.Thermal
