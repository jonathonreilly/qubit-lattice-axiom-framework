import Euler

/-! From an ordinary reflected positive bilinear form on half-box
observables to the hierarchy of scalar inequalities used by Euler. -/

namespace Separation
noncomputable section

variable {X : Type*} [AddCommGroup X] [Module ℝ X]

/-- A positive pairing of the translated copies inside one half.
The index i is the offset beyond the first allowed separation.
We only need copies through k, all on the same side of the plane. -/
structure Crossing (X : Type*) [AddCommGroup X] [Module ℝ X]
    (f : ℕ → ℝ) (i k : ℕ) where
  pair : X →ₗ[ℝ] X →ₗ[ℝ] ℝ
  pos : ∀ x, 0 ≤ pair x x
  copies : ℕ → X
  entry : ∀ a b, a ≤ k → b ≤ k →
    pair (copies a) (copies b) = f (i+a+b)

variable {f : ℕ → ℝ} {i k : ℕ}

def Crossing.step (h : Crossing X f i (k+1)) :
    Crossing X (delta (delta f)) i k where
  pair := h.pair
  pos := h.pos
  copies a := h.copies a - h.copies (a+1)
  entry := by
    intro a b ha hb
    simp only [map_sub, LinearMap.sub_apply, delta]
    rw [h.entry a b (by omega) (by omega), h.entry a (b+1) (by omega) (by omega),
        h.entry (a+1) b (by omega) (by omega), h.entry (a+1) (b+1) (by omega) (by omega)]
    rw [show i+a+(b+1) = i+a+b+1 by omega,
        show i+(a+1)+b = i+a+b+1 by omega,
        show i+(a+1)+(b+1) = i+a+b+1+1 by omega]

theorem Crossing.nonneg (h : Crossing X f i k) : 0 ≤ iter k f i := by
  induction k generalizing f with
  | zero => simpa [iter, h.entry 0 0 le_rfl le_rfl] using h.pos (h.copies 0)
  | succ k ih => exact ih h.step

theorem iter_add (f g : ℕ → ℝ) (k i : ℕ) :
    iter k (fun a => f a + g a) i = iter k f i + iter k g i := by
  induction k generalizing f g with
  | zero => rfl
  | succ k ih =>
    simp only [iter]
    rw [show delta (delta (fun a => f a + g a)) =
      (fun a => delta (delta f) a + delta (delta g) a) by funext a; unfold delta; ring, ih]

theorem iter_sub (f g : ℕ → ℝ) (k i : ℕ) :
    iter k (fun a => f a - g a) i = iter k f i - iter k g i := by
  induction k generalizing f g with
  | zero => rfl
  | succ k ih =>
    simp only [iter]
    rw [show delta (delta (fun a => f a - g a)) =
      (fun a => delta (delta f) a - delta (delta g) a) by funext a; unfold delta; ring, ih]

variable {n : ℕ} {V C : ℕ → ℝ}

/-- Different separations can use different reflection forms. -/
theorem polarOfReflection (hv : Sym n V) (hc : Sym n C)
    (hp : ∀ i k, 2*k+i ≤ 2*n → Crossing X (fun r => V r + C r) i k)
    (hm : ∀ i k, 2*k+i ≤ 2*n → Crossing X (fun r => V r - C r) i k) :
    Polar n V C := by
  refine ⟨hv,hc,fun k i e => ?_⟩
  have a := (hp i k e).nonneg
  have b := (hm i k e).nonneg
  rw [iter_add] at a
  rw [iter_sub] at b
  rw [abs_le]
  constructor <;> linarith

#print axioms polarOfReflection
end
end Separation
