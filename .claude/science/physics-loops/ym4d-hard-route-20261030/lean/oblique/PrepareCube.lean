import PrepareGrid

/-! Three-dimensional capacity by translated subcubes. At scale n the
loss of average is at most 4 √(M/n). Iterate from the indicated scale
towards infinity with no rate of convergence assumed there. -/

noncomputable section
open Finset Filter
namespace StressCharge.Preparation
variable {p : Site → ℝ} {M c : ℝ} {n : ℕ}

def total (p : Site → ℝ) (n : ℕ) := block p n n 0 0

theorem spread (g : Grid p M) (hc : 0 ≤ c) (h : (n:ℝ)^3 * M ≤ c^2) :
    8 * (total p n - 4 * n * c) ≤ total p (n+n) := by
  have b (i j k : ℕ) (s : i+j+k ≤ 3*n) :
      total p n - 4 * n * c ≤ block p n (n+n+i) j k := by
    have r := travel g hc h n 0 0 (n+i) j k
    rw [← Nat.add_assoc, zero_add, zero_add, Nat.cast_add] at r
    have d : (i:ℝ)+j+k ≤ 3*n := by exact_mod_cast s
    unfold total
    linarith only [r, mul_le_mul_of_nonneg_right d hc]
  unfold total
  rw [split]
  have z := b 0 0 0 (by omega)
  have a := b n 0 0 (by omega)
  have t := b 0 n 0 (by omega)
  have u := b n n 0 (by omega)
  have v := b 0 0 n (by omega)
  have w := b n 0 n (by omega)
  have x := b 0 n n (by omega)
  have y := b n n n (by omega)
  simp only [total, Nat.add_zero, zero_add] at z a t u v w x y ⊢
  linarith only [z,a,t,u,v,w,x,y]

theorem climb (g : Grid p M) {d : ℝ} (hd : 0 < d)
    (small : 4096 * M ≤ (n:ℝ) * d^2)
    (start : (n:ℝ)^3 * (1/2+d/4) ≤ total p n) :
    4096 * M ≤ ((n+n:ℕ):ℝ) * (3*d/4)^2 ∧
    ((n+n:ℕ):ℝ)^3 * (1/2+(3*d/4)/4) ≤ total p (n+n) := by
  rw [Nat.cast_add]
  constructor
  · exact small.trans (by nlinarith [mul_nonneg (Nat.cast_nonneg (α:=ℝ) n) (sq_nonneg d)])
  have e := spread (n:=n) g (show 0 ≤ (n:ℝ)^2*d/64 by positivity)
    (by linarith only [mul_le_mul_of_nonneg_left small (show 0 ≤ (n:ℝ)^3 by positivity)])
  linarith only [e,start]

theorem high (g : Grid p M) (hn : 0 < n) (small : 4096*M ≤ n)
    (start : (n:ℝ)^3 * (3/4) ≤ total p n) (R : ℕ) :
    ∃ k, R ≤ k ∧ (k:ℝ)^3 * (1/2) < total p k := by
  have aux (r : ℕ) : ∃ (k : ℕ) (d : ℝ), 0 < k ∧ r ≤ k ∧ 0 < d ∧
      4096*M ≤ (k:ℝ) * d^2 ∧ (k:ℝ)^3 * (1/2+d/4) ≤ total p k := by
    induction r with
    | zero =>
      refine ⟨n,1,hn, Nat.zero_le _, one_pos,by simpa using small,?_⟩
      convert start using 2
      norm_num
    | succ r ih =>
      obtain ⟨k,d,hk,hr,hd,h,s⟩ := ih
      exact ⟨k+k,3*d/4,by omega,by omega,by positivity,climb g hd h s⟩
  obtain ⟨k,d,hk,hr,hd,_,s⟩ := aux R
  exact ⟨k,hr,lt_of_lt_of_le (mul_lt_mul_of_pos_left (by linarith) (by positivity)) s⟩

def patch (n : ℕ) (a : Site) : Site := (n+a.1,a.2.1,a.2.2)

/-- The ambient theory supplies the large distance limit, with no rate. -/
theorem capacity (g : Grid p M) (hn : 0 < n)
    (near : ∀ a ∈ cube n, 3/4 ≤ p (patch n a))
    (far : ∀ᶠ k in atTop, ∀ a ∈ cube k, p (patch k a) ≤ 1/2) :
    (n:ℝ) < 4096 * M := by
  by_contra! s
  have start : (n:ℝ)^3 * (3/4) ≤ total p n := by
    rw [← flat n n 0 0 (3/4), total,block,block]
    simpa only [zero_add,patch] using
      sum_le_sum (s := cube n) (f := fun _ => (3/4:ℝ)) (g := fun a => p (patch n a)) near
  obtain ⟨R,r⟩ := eventually_atTop.1 far
  obtain ⟨k,hk,e⟩ := high g hn s start R
  apply e.not_ge
  rw [← flat k k 0 0 (1/2),total,block,block]
  simpa only [zero_add,patch] using
    sum_le_sum (s := cube k) (f := fun a => p (patch k a)) (g := fun _ => (1/2:ℝ)) (r k hk)

#print axioms spread
#print axioms climb
#print axioms high
#print axioms capacity
end StressCharge.Preparation
