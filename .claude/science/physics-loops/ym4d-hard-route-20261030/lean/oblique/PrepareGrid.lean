import Mathlib

/-! A finite difference version of the spatial energy argument in AO.
A bound on each sum of squared increments controls the average on a cube.
Use only the positive octant. No smoothness or continuum interpolation. -/

noncomputable section
open Finset Filter
namespace StressCharge.Preparation

abbrev Site := ℕ × ℕ × ℕ

def cube (n : ℕ) : Finset Site := range n ×ˢ range n ×ˢ range n

theorem size (n : ℕ) : (cube n).card = n^3 := by
  simp [cube, pow_succ, mul_assoc]

def block (p : Site → ℝ) (n x y z : ℕ) : ℝ :=
  ∑ a ∈ cube n, p (x + a.1, y + a.2.1, z + a.2.2)

theorem flat (n x y z : ℕ) (v : ℝ) : block (fun _ => v) n x y z = (n:ℝ)^3 * v := by
  simp [block, size]

theorem split (p : Site → ℝ) (n x y z : ℕ) :
    block p (n+n) x y z =
      block p n x y z + block p n x y (z+n) +
      block p n x (y+n) z + block p n x (y+n) (z+n) +
      block p n (x+n) y z + block p n (x+n) y (z+n) +
      block p n (x+n) (y+n) z + block p n (x+n) (y+n) (z+n) := by
  simp only [block, cube, sum_product, sum_range_add, sum_add_distrib, add_assoc]
  abel

def AxisStep (a : Site) : Prop :=
  a = (1,0,0) ∨ a = (0,1,0) ∨ a = (0,0,1)

def Grid (p : Site → ℝ) (M : ℝ) : Prop :=
  ∀ a, AxisStep a → ∀ n x y z,
    block (fun u => (p u - p (u+a))^2) n x y z ≤ M

variable {p : Site → ℝ} {M c : ℝ} {n : ℕ}

theorem jump (g : Grid p M) (hc : 0 ≤ c) (h : (n:ℝ)^3 * M ≤ c^2)
    (x y z : ℕ) (a : Site) (e : AxisStep a) :
    block p n x y z ≤ block p n (x+a.1) (y+a.2.1) (z+a.2.2) + c := by
  let f : Site → ℝ := fun b => p (x+b.1,y+b.2.1,z+b.2.2) -
    p ((x+b.1,y+b.2.1,z+b.2.2) + a)
  have b : (∑ i ∈ cube n, f i)^2 ≤ c^2 := by
    refine sq_sum_le_card_mul_sum_sq.trans ?_
    rw [size, Nat.cast_pow]
    exact (mul_le_mul_of_nonneg_left (g a e n x y z) (by positivity)).trans h
  have k : ∑ i ∈ cube n, f i ≤ c := (le_abs_self _).trans
    ((sq_le_sq₀ (abs_nonneg _) hc).mp (by rwa [sq_abs]))
  rcases a with ⟨a,b',d⟩
  simp only [f, sum_sub_distrib, Prod.mk_add_mk] at k
  rw [sub_le_iff_le_add'] at k
  simpa only [block, add_right_comm x _ a, add_right_comm y _ b',
    add_right_comm z _ d] using k

theorem travel (g : Grid p M) (hc : 0 ≤ c) (h : (n:ℝ)^3 * M ≤ c^2)
    (x y z i j k : ℕ) :
    block p n x y z ≤ block p n (x+i) (y+j) (z+k) + (i+j+(k:ℝ))*c := by
  have a := jump g hc h
  induction k with
  | succ k ih =>
    have e := a (x+i) (y+j) (z+k) (0,0,1) (Or.inr (Or.inr rfl))
    simp only [Nat.cast_succ, ← Nat.add_assoc, Nat.add_zero] at e ⊢
    linarith
  | zero =>
    induction j with
    | succ j ih =>
      have e := a (x+i) (y+j) z (0,1,0) (Or.inr (Or.inl rfl))
      simp only [Nat.cast_succ, ← Nat.add_assoc, Nat.add_zero] at e ih ⊢
      linarith
    | zero =>
      induction i with
      | zero => simp
      | succ i ih =>
        have e := a (x+i) y z (1,0,0) (Or.inl rfl)
        simp only [Nat.cast_succ, ← Nat.add_assoc, Nat.add_zero] at e ih ⊢
        linarith

#print axioms split
#print axioms jump
#print axioms travel
end StressCharge.Preparation
