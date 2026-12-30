import WilsonClock

/-!
A single field-dependent waiting time w. At time j its square after
adding j is the multiplier. Two one-step inequalities suffice, one
for the available loss and one for the movement of the weight.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit

private theorem fourth_inc {x t : ℝ} (xp : 0 ≤ x) (l : x + 1 ≤ t) :
    (x+1)^4 - x^4 ≤ 4*t^3 := by
  have a := pow_le_pow_left₀ (by positivity : 0 ≤ x+1) l 3
  linarith only [a,xp,sq_nonneg x]

theorem delay_step {j : ℕ} {t A L : ℝ} (tp : (j:ℝ) + 1 ≤ t)
    (lower : 160 ≤ t * A) (motion : L ≤ t^3) :
    16 * count 4 j + (8*(t^2*t^2 + 4*L) + 8*(t^2*t^2) - A * (t^2*t^2)) ≤
      16 * ((t-1)^2)^2 := by
  have p := Nat.cast_nonneg (α := ℝ) j
  have a := fourth_inc p tp
  have b := fourth_inc (show 0 ≤ t-1 by linarith) (show t-1+1 ≤ t by linarith)
  have c := mul_le_mul_of_nonneg_right lower (pow_nonneg (by linarith : 0 ≤ t) 3)
  unfold count
  linarith only [a,b,c,motion]

def delay (w : Obs G N) (j : ℕ) : Obs G N :=
  ⟨fun U => (w U + (j:ℝ))^2,(w.continuous.add continuous_const).pow 2⟩

variable (symm : SymmTrace G) {K : ℕ → Bool} {b n : ℕ}

def slow (b n : ℕ) (w : Obs G N) : Prop :=
  let B := compress d ct β b 1
  ∀ j < n, ∀ U,
    let z := delay w (j+1)
    B (z*z) U - z U * B z U ≤ (w U + (j:ℝ) + 1)^3

theorem delay_clock {w : Obs G N} (wp : ∀ U, 0 ≤ w U)
    (wk : Kept d (walls b 0) w)
    (fix : ∀ j < n, ∀ U, w (flip d (2*(j+2)*b) U) = w U)
    (lower : ∀ j < n, ∀ U, 160 ≤
      (w U + (j:ℝ) + 1) * available d ct β symm K b (j+2) U)
    (motion : slow d ct β b n w) : clock d ct β symm K b n (delay w) := by
  intro j hj
  refine ⟨fun U V => ?_,fun U => ?_,fun U => ?_⟩
  · simp only [delay,ContinuousMap.coe_mk,wk U V]
  · simp only [delay,ContinuousMap.coe_mk,fix j hj U]
  let z := delay w (j+1)
  let B := compress d ct β b 1
  let t := w U + (j:ℝ) + 1
  have e : z U = t^2 := by
    simp only [z,t,delay,ContinuousMap.coe_mk,Nat.cast_succ,add_assoc]
  have f : delay w j U = (t-1)^2 := by
    simp only [t,delay,ContinuousMap.coe_mk,add_sub_cancel_right]
  have a := delay_step (j := j) (t := t) (by unfold t; linarith only [wp U])
    (lower j hj U) (motion j hj U)
  change 16 * count 4 j + (8 * (z U*z U - 4*(z U*B z U) + 4*B (z*z) U) +
    8 * (z U*z U) - available d ct β symm K b (j+2) U * (z U*z U)) ≤
      16 * (delay w j U)^2
  rw [f]
  change 16 * count 4 j + (8*(t^2*t^2 + 4*(B (z*z) U - z U*B z U)) +
    8*(t^2*t^2) - available d ct β symm K b (j+2) U * (t^2*t^2)) ≤ _ at a
  rw [e] at a ⊢
  linarith only [a]

#print axioms delay_step
#print axioms delay_clock
end Orbit
end ObliqueWilson.Wave
