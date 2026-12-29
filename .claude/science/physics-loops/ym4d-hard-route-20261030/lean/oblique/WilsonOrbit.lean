import WilsonIterate
import WilsonTilt

/-!
Average over one exchange at a time with its two Wilson weights.
Before cut i, all earlier cuts have been averaged. At two cuts
acting alike on the original function, consecutive odd parts are
related by the response of the first cut.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit
variable (K : ℕ → Bool) (b : ℕ)

def q (i : ℕ) (U : Field G N) := response d K β (i*b) U

def avg (f : Field G N → ℝ) : ℕ → Field G N → ℝ
  | 0 => f
  | i+1 => fun U =>
    let l := avg f i U
    let r := avg f i (flip d (i*b) U)
    (l+r)/2 + q d β K b i U * ((l-r)/2)

def inc (f : Field G N → ℝ) (i : ℕ) (U : Field G N) :=
  (avg d β K b f i U - avg d β K b f i (flip d (i*b) U))/2

def loss (f : Field G N → ℝ) (n : ℕ) (U : Field G N) :=
  ∑ i ∈ range n, (1-q d β K b i U ^ 2) * inc d β K b f i U ^ 2

omit [SecondCountableTopology G.Carrier] in
theorem inc_sub (f g : Field G N → ℝ) (i : ℕ) (U : Field G N) :
    inc d β K b (fun V => f V - g V) i U = inc d β K b f i U - inc d β K b g i U := by
  have a (j : ℕ) (V : Field G N) :
      avg d β K b (fun W => f W - g W) j V = avg d β K b f j V - avg d β K b g j V := by
    induction j generalizing V with
    | zero => rfl
    | succ j ih =>
      simp only [avg,ih]
      ring
  simp only [inc,a]
  ring

variable {K b} (h : Grid K b) (symm : SymmTrace G) (f : Field G N → ℝ)
include ct symm h

theorem q_other {i j : ℕ} (ne : i ≠ j) (U : Field G N) :
    q d β K b i (flip d (j*b) U) = q d β K b i U := by
  have a := (model d K ct symm β).q_fixed
    (show i*b ≠ j*b from fun eq => ne (Nat.eq_of_mul_eq_mul_right h.pos eq)) U
  change q d β K b i (Fold.shift d K (j*b) U) = _ at a
  rw [Fold.shift,if_pos (h.keep j)] at a
  exact a

theorem avg_same (i j k : ℕ) (ki : k ≤ i) (kj : k ≤ j)
    (same : ∀ U, f (flip d (i*b) U) = f (flip d (j*b) U)) (U : Field G N) :
    avg d β K b f k (flip d (i*b) U) = avg d β K b f k (flip d (j*b) U) := by
  induction k generalizing U with
  | zero => exact same U
  | succ k ih =>
    have a := ih (by omega) (by omega)
    simp only [avg,flip_comm d (k*b) (i*b),flip_comm d (k*b) (j*b),a,
      q_other d ct β h symm (show k ≠ i by omega),q_other d ct β h symm (show k ≠ j by omega)]

theorem inc_next (i : ℕ)
    (same : ∀ U, f (flip d ((i+1)*b) U) = f (flip d (i*b) U)) (U : Field G N) :
    inc d β K b f (i+1) U = q d β K b i U * inc d β K b f i U := by
  have a := avg_same d ct β h symm f (i+1) i i (by omega) le_rfl same
  simp only [inc,avg,q_other d ct β h symm (show i ≠ i+1 by omega),
    flip_comm d (i*b) ((i+1)*b),a,Fold.flip_flip]
  ring

theorem terminal (i : ℕ) (odd : ∀ U, f (flip d (i*b) U) = - f U) (U : Field G N) :
    avg d β K b f (i+1) U = q d β K b i U * inc d β K b f i U := by
  have a (j : ℕ) (hj : j ≤ i) (V : Field G N) :
      avg d β K b f j (flip d (i*b) V) = - avg d β K b f j V := by
    induction j generalizing V with
    | zero => exact odd V
    | succ j ih =>
      simp only [avg,flip_comm d (j*b) (i*b),ih (by omega),q_other d ct β h symm (show j ≠ i by omega)]
      ring
  simp only [avg,inc,a i le_rfl,add_neg_cancel,zero_div,zero_add]

#print axioms inc_next
#print axioms terminal
end Orbit
end ObliqueWilson.Wave
