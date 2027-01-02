import Thermal.RotateDegree

namespace GapChain.Thermal
open Wilson
noncomputable section
open Function
variable {I : Type} [DecidableEq I] {s : Finset I} {f : (I → SU2) → ℝ}
  {p d : ℕ} {M : ℝ}

/-- Configurations obtained by at most d small replacements from the identity. -/
inductive RotateNear (p : ℕ) : ℕ → (I → SU2) → Prop where
  | start : RotateNear p 0 1
  | stay {k x} : RotateNear p k x → RotateNear p (k+1) x
  | step {k x} (i : I) (u : SU2) : RotateNear p k x →
      ((2:ℝ)^p)^2 * (1-halfTrace u) ≤ 2 → RotateNear p (k+1) (update x i u)

theorem rotate_walk (h : RotateReads s f) (hm : 0 ≤ M)
    (hd : ∀ x i v, |rotateDiff f i v x| ≤ M) (u : I → SU2) :
    |f u - f 1| ≤ s.card*M := by
  have hw (t : Finset I) (x : I → SU2) (hx : ∀ i ∈ s, i ∉ t → x i = 1) :
      |f x - f 1| ≤ t.card*M := by
    induction t using Finset.induction_on generalizing x with
    | empty =>
      rw [h x 1 (fun i hi => hx i hi (by simp)),sub_self,abs_zero]
      positivity
    | @insert i t hi ih =>
      have hl := hd x i (x i)
      rw [rotateDiff,update_eq_self] at hl
      have hh := ih (update x i 1) (by
        intro j hj hne
        by_cases he : j = i
        · simp [he]
        rw [update_of_ne he,hx j hj (by simp [he,hne])])
      rw [Finset.card_insert_of_notMem hi,Nat.cast_add,Nat.cast_one]
      linarith only [(abs_sub_le (f x) (f (update x i 1)) (f 1)),hl,hh]
  exact hw s u (fun i hi hn => (hn hi).elim)

def rotatePrice (n p : ℕ) : ℝ := 1 + 18*n*4^p

theorem rotate_price (n p : ℕ) : 1 ≤ rotatePrice n p := by
  unfold rotatePrice
  exact le_add_of_nonneg_right (by positivity)

theorem rotate_spread (hd : RotateDegree d f) (hl : RotateLinear f) (hs : RotateReads s f)
    (hm : 0 ≤ M) (hn : ∀ x, RotateNear p d x → |f x - f 1| ≤ M) (u : I → SU2) :
    |f u - f 1| ≤ rotatePrice s.card p ^ d * M := by
  induction d generalizing f M u with
  | zero => simpa [rotate_constant hd u 1] using hm
  | succ d ih =>
    let A := rotatePrice s.card p
    let B := 3*4^p*(2*M)
    have ha : 1 ≤ A := rotate_price _ _
    have hb : 0 ≤ B := by unfold B; positivity
    have ht : 1 ≤ A^d := one_le_pow₀ ha
    have hz (x : I → SU2) (hx : RotateNear p d x) (i : I) (v : SU2) :
        |rotateDiff f i v x| ≤ B := by
      refine rotate_global (hl x i) (M := 2*M) (p := p) (by positivity) (fun w hw => ?_) v
      have h₁ := hn (update x i w) (.step i w hx hw)
      have h₂ := hn (update x i 1) (.step i 1 hx (by
        have he : halfTrace 1 = 1 := by simpa using align_self 1
        simp [he]))
      exact (abs_sub_le _ (f 1) _).trans (by rw [abs_sub_comm (f 1)]; linarith only [h₁,h₂])
    have hr (k : ℕ) : RotateNear p k (1 : I → SU2) := by
      induction k with
      | zero => exact .start
      | succ _ h => exact .stay h
    have hi (x : I → SU2) (i : I) (v : SU2) : |rotateDiff f i v x| ≤ A^d * (3*B) := by
      let F := rotateDiff f i v
      have he : RotateReads s F := fun a b h => rotate_diff_reads hs i v a b
        (fun j hj => h j (Finset.mem_of_mem_erase hj))
      have h₁ : |F 1| ≤ B := hz _ (hr d) i v
      have h₂ : |F x - F 1| ≤ A^d*(2*B) := by
        apply ih (rotate_lower hd i v) (rotate_linear_diff hl i v) he (by positivity)
        intro y hy
        exact (abs_sub _ _).trans (by linarith only [h₁,show |F y| ≤ B from hz y hy i v])
      change |F x| ≤ _
      linarith only [h₁,h₂,abs_sub_abs_le_abs_sub (F x) (F 1),mul_le_mul_of_nonneg_right ht hb]
    refine (rotate_walk hs (by have := ht; positivity) hi u).trans ?_
    change s.card*(A^d*(3*B)) ≤ A^(d+1)*M
    rw [pow_succ]
    have hp : 0 ≤ A^d*M := mul_nonneg (zero_le_one.trans ht) hm
    unfold B A rotatePrice
    unfold A rotatePrice at hp
    linarith only [hp]

#print axioms rotate_walk
#print axioms rotate_price
#print axioms rotate_spread
end
end GapChain.Thermal
