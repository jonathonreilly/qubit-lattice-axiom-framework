import Euler

/-! An obstruction at equal time delay and spatial sample spacing.
The two radial functions include the factor radius squared. -/
open Finset Filter Topology
namespace Separation
noncomputable section

def diag (i : ℕ) : ℝ := ((i:ℝ)^2-1)^2 / (1+(i:ℝ)^2)^3
def off (i : ℕ) : ℝ := 4*(i:ℝ)^2 / (1+(i:ℝ)^2)^3

theorem diag_step (i : ℕ) : diag (i+2+1) ≤ diag (i+2) := by
  simp only [diag, Nat.cast_add, Nat.cast_one, Nat.cast_ofNat]
  field_simp
  apply sub_nonneg.mp
  ring_nf
  positivity

theorem off_step (i : ℕ) : off (i+1+1) ≤ off (i+1) := by
  simp only [off, Nat.cast_add, Nat.cast_one]
  field_simp
  apply sub_nonneg.mp
  ring_nf
  positivity

theorem spin_ratio {q s : ℝ} (hq : 0 ≤ q) (hs : 0 ≤ s) :
    4*(q^2+s*q)/3 ≤ 4/3*(s^2+8*s*q/3+28*q^2/15) ∧
    (8*q^2+20*s*q)/9 ≤ 4/3*(2*s^2/3+4*s*q/9+56*q^2/45) := by
  constructor
  · nlinarith [mul_nonneg hq hs]
  · linarith [sq_nonneg (12*s-11*q), sq_nonneg q]

def Falling (f : ℕ → ℝ) : Prop := ∀ i, 0 ≤ f i ∧ f (i+1) ≤ f i

theorem alt_box {g : ℕ → ℝ} (hg : Falling g) (n : ℕ) :
    0 ≤ alternating g n ∧ alternating g n ≤ g 0 := by
  induction n generalizing g with
  | zero => simpa [alternating] using (hg 0).1
  | succ n ih =>
    have e : alternating g (n+1) = g 0 - alternating (rest g) n := by
      unfold alternating
      rw [sum_range_succ', sub_eq_add_neg, ← sum_neg_distrib, add_comm]
      simp [rest, pow_succ]
    have h' : Falling (rest g) := fun i => hg (i+1)
    obtain ⟨a,b⟩ := ih h'
    rw [e]
    exact ⟨sub_nonneg.mpr (b.trans (hg 0).2), sub_le_self _ a⟩

/-- p begins at the second displacement, v at the first.
The last term of the axial sum occurs only once. -/
theorem resolve {f p v : ℕ → ℝ} (h1 : f 1 = -v 0)
    (h : ∀ i, f (i+2) = p i - v (i+1)) (n : ℕ) :
    axial f (n+2) = f 0 + alternating p (n+1) + alternating p n +
      alternating v (n+2) + alternating v (n+1) := by
  induction n with
  | zero =>
    simp only [axial, alternating, delta, sum_range_succ, sum_range_zero, h1, h]
    ring
  | succ n ih =>
    rw [advance, ih]
    unfold alternating
    rw [sum_range_succ (fun i => (-1:ℝ)^i * p i) (n+1),
        sum_range_succ (fun i => (-1:ℝ)^i * p i) n,
        sum_range_succ (fun i => (-1:ℝ)^i * v i) (n+2),
        sum_range_succ (fun i => (-1:ℝ)^i * v i) (n+1)]
    rw [delta, h n, h (n+1), pow_succ _ (n+1), pow_succ _ n]
    ring

theorem rotated {f P V : ℕ → ℝ} (a : Falling P) (b : Falling V)
    (ratio : V 0 ≤ 4/3 * P 0)
    (ray : ∀ i, f i = diag i * P i - off i * V i)
    (n : ℕ) : f 0 ≤ axial f (n+2) ∧ axial f (n+2) ≤ 5/2 * f 0 := by
  let p := fun i => diag (i+2) * P (i+2)
  let v := fun i => off (i+1) * V (i+1)
  have hp : Falling p := by
    intro i
    have cp : 0 ≤ diag (i+2) := by unfold diag; positivity
    exact ⟨mul_nonneg cp (a _).1, mul_le_mul (diag_step i) (a _).2 (a _).1 cp⟩
  have hv : Falling v := by
    intro i
    have cp : 0 ≤ off (i+1) := by unfold off; positivity
    exact ⟨mul_nonneg cp (b _).1, mul_le_mul (off_step i) (b _).2 (b _).1 cp⟩
  have h1 : f 1 = -v 0 := by rw [ray]; norm_num [v,diag,off]
  have hf : f 0 = P 0 := by rw [ray]; norm_num [diag,off]
  have p0 : p 0 = 9/125 * P 2 := by norm_num [p,diag]
  have v0 : v 0 = 1/2 * V 1 := by norm_num [v,off]
  rw [resolve (p := p) h1 (fun i => ray (i+2)) n]
  have q := alt_box hp (n+1)
  have r := alt_box hp n
  have s := alt_box hv (n+2)
  have t := alt_box hv (n+1)
  constructor <;> linarith [(a 0).1, (a 0).2, (a 1).2, (b 0).2]

theorem matched {f P V : ℕ → ℝ} {D : ℝ} (a : Falling P) (b : Falling V)
    (ratio : V 0 ≤ 4/3 * P 0)
    (ray : ∀ i, f i = diag i * P i - off i * V i)
    (hl : Tendsto (axial f) atTop (𝓝 D)) : f 0 ≤ D ∧ D ≤ 5/2 * f 0 := by
  have he : ∀ᶠ n in atTop, f 0 ≤ axial f n ∧ axial f n ≤ 5/2 * f 0 := by
    filter_upwards [eventually_ge_atTop 2] with n hn
    simpa only [Nat.sub_add_cancel hn] using rotated a b ratio ray (n-2)
  exact ⟨ge_of_tendsto hl (he.mono fun _ h => h.1), le_of_tendsto hl (he.mono fun _ h => h.2)⟩

#print axioms matched
#print axioms spin_ratio
#print axioms alt_box
#print axioms resolve
#print axioms rotated
end
end Separation
