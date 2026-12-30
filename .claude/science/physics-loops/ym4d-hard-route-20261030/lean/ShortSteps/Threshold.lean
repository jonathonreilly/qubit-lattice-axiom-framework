import Ceiling
import Rescale
import Excitation.Rich

namespace GapChain.ShortSteps
open Filter
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

def SmallBox (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (B j : ℕ) : Prop :=
  ∃ n : ℕ, 800 ≤ n ∧ B*n ≤ L^(K j : ℕ) ∧
    (ordinary (betaAt L M (K j) g₀) n ∨ signedTest (betaAt L M (K j) g₀) n)

theorem scales_grow (hL : 2 ≤ L) (h : StrictMono K) :
    Tendsto (fun j => L^(K j : ℕ)) atTop atTop := by
  have hm : StrictMono fun j => (K j : ℕ) := fun _ _ hij => h hij
  exact (tendsto_pow_atTop_atTop_of_one_lt (show 1 < L by omega)).comp hm.tendsto_atTop

theorem rescaled_gap (hL : Conventions.IsAdmissibleBlockingFactor L) (h : Inputs L M g₀ K ν S)
    {D : ℕ} (hd : 0 < D)
    (hpass : ∃ᶠ j in atTop, SmallBox L M g₀ K (D*131072) j) :
    HasMassGap (centredOf S) (D*gain) := by
  have hp : 2 ≤ L := by have := hL.2; omega
  have hm : 0 < (D:ℝ)*gain := mul_pos (by positivity) gain_pos
  have hlate := scales_grow hp h.strictMono (eventually_ge_atTop (D*131072*2^52))
  apply Stage2.massGap_of_expClusters hL h hm
  intro Z
  refine (hpass.and_eventually hlate).mono ?_
  rintro j ⟨⟨n,hn,hroom,ht⟩,hj⟩
  change D*131072*2^52 ≤ L^(K j:ℕ) at hj
  let b := max n (2^52)
  have hr : D*(131072*b) ≤ L^(K j : ℕ) := by
    rw [← mul_assoc]
    rcases le_total n (2^52) with hle | hle
    · simpa only [b,max_eq_right hle] using hj
    · simpa only [b,max_eq_left hle] using hroom
  have hN : 3 ≤ 131072*b := by have : n ≤ b := le_max_left ..; omega
  exact slab hL (K j) (h.beta_pos j) (h.isLimit j) hN
    (both_seeds (h.beta_pos j) hn (le_max_left ..) (le_max_right ..) ht)
    hm (scale_room (by omega) (by omega) hr) Z

/-- On these cutoffs, neither test can succeed at arbitrarily small
physical lengths. B is chosen once, before j and n. -/
def Threshold (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) : Prop :=
  ∃ B : ℕ, 0 < B ∧ ∀ᶠ j in atTop, ¬ SmallBox L M g₀ K B j

theorem lower_size (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    Threshold L M g₀ K := by
  obtain ⟨D,hd,hbad⟩ := ceiling hr.2.1 gain_pos
  exact ⟨D*131072,by positivity,not_frequently.mp fun hp => hbad (rescaled_gap hL h hd hp)⟩

#print axioms scales_grow
#print axioms rescaled_gap
#print axioms lower_size
end
end GapChain.ShortSteps
