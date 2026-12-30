import WilsonSums

/-!
A finite diagnostic for the delay argument, independent of the
Wilson law. Dropping the bound on the movement of the delay can
break the conclusion even for two walls with four states each.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Wave.Leak

def e : ℝ := 1 / 2^32
def S (a b : Bool) : ℝ := if a = b then 1-e else e
def t (b : Bool) : ℝ := if b then 1-e else 1/2
def sign (x : Bool) : ℝ := if x then 1 else -1
def mass (a x b y : Bool) := S a b * (1 + t b * sign x * sign y) / 8

theorem positive (a x b y : Bool) : 0 < mass a x b y := by
  cases a <;> cases b <;> cases x <;> cases y <;> norm_num [mass,S,e,t,sign]

theorem marginals (a x : Bool) :
    (∑ b : Bool, ∑ y : Bool, mass a x b y) = 1/4 ∧
    (∑ b : Bool, ∑ y : Bool, mass b y a x) = 1/4 := by
  cases a <;> cases x <;> constructor <;> simp [mass,S,t,sign] <;> ring

def q (a x b y : Bool) :=
  (mass a x b y - mass a (!x) b y) / (mass a x b y + mass a (!x) b y)

theorem response (a x b y : Bool) : q a x b y = t b * sign x * sign y := by
  rw [q,div_eq_iff (add_pos (positive _ _ _ _) (positive _ _ _ _)).ne']
  cases x <;> cases y <;> simp [mass,sign] <;> ring

def A (a : Bool) := ∑ b : Bool, S a b * (1 - t b ^ 2)^2
def w (a : Bool) : ℝ := if a then 320/e else 320

theorem margin (a x : Bool) :
    (∑ b : Bool, ∑ y : Bool, 4 * mass a x b y * (1 - q a x b y ^ 2)^2) = A a := by
  apply sum_congr rfl
  intro b _
  simp only [response,Fintype.sum_bool]
  cases x <;> simp [mass,sign] <;> ring

theorem lower (a : Bool) (j : ℕ) : 160 ≤ (w a + (j:ℝ) + 1) * A a := by
  have p : 160 ≤ w a * A a ∧ 0 ≤ A a := by
    cases a <;> norm_num [w,A,S,t,e,Fintype.sum_bool]
  exact p.1.trans (mul_le_mul_of_nonneg_right
    (by linarith only [Nat.cast_nonneg (α := ℝ) j]) p.2)

/-- Conditional row mean given the column, then conditional column
mean given the row. Both marginals are 1/4. -/
def update (f : Bool → Bool → ℝ) (a x : Bool) :=
  ∑ b : Bool, ∑ y : Bool, 4 * mass a x b y *
    (∑ c : Bool, ∑ z : Bool, 4 * mass c z b y * f c z)

def mode (u v : ℝ) (a x : Bool) := (if a then v else u) * sign x
def r := (1-e)^2/4 + e^2*(1-e)^2
def s := e*(1-e)/4 + e*(1-e)^3
def h := e^2/4 + (1-e)^4

theorem on_signs (u v : ℝ) (a x : Bool) :
    update (mode u v) a x = mode (r*u+s*v) (s*u+h*v) a x := by
  cases a <;> cases x <;> simp [update,mass,S,t,mode,sign,r,s,h] <;> ring

def state : ℕ → ℝ × ℝ
  | 0 => (1,0)
  | j+1 => (r*(state j).1 + s*(state j).2, s*(state j).1 + h*(state j).2)

theorem iterate (j : ℕ) :
    update^[j] (mode 1 0) = mode (state j).1 (state j).2 := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [Function.iterate_succ_apply',ih]
    funext a x
    exact on_signs _ _ a x

def c (j : ℕ) :=
  ∑ a : Bool, ∑ x : Bool, (1/4:ℝ) * mode 1 0 a x * mode (state j).1 (state j).2 a x

theorem corr (j : ℕ) : c j = (state j).1/2 := by
  simp [c,mode,sign]
  ring

theorem transferred (j : ℕ) :
    0 ≤ (state j).1 ∧ 0 ≤ (state j).2 ∧
    e/2 * (1-4*e*(j:ℝ)) ≤ (state (j+1)).2 := by
  have rp : 0 ≤ r := by norm_num [r,e]
  have sp : 0 ≤ s := by norm_num [s,e]
  have hp : 0 ≤ h := by norm_num [h,e]
  induction j with
  | zero => norm_num [state,s,h,e]
  | succ j ih =>
    have xp : 0 ≤ (state (j+1)).1 :=
      add_nonneg (mul_nonneg rp ih.1) (mul_nonneg sp ih.2.1)
    have yp : 0 ≤ (state (j+1)).2 :=
      add_nonneg (mul_nonneg sp ih.1) (mul_nonneg hp ih.2.1)
    refine ⟨xp,yp,?_⟩
    have p : 0 ≤ 1 - 4*e := by norm_num [e]
    have l : 1 - 4*e ≤ h := by norm_num [h,e]
    change _ ≤ s*(state (j+1)).1 + h*(state (j+1)).2
    rw [Nat.cast_succ]
    linarith only [mul_nonneg sp xp,mul_le_mul_of_nonneg_right l yp,
      mul_le_mul_of_nonneg_left ih.2.2 p,
      mul_nonneg (pow_nonneg (by norm_num [e] : 0 ≤ e) 3) (Nat.cast_nonneg (α := ℝ) j)]

theorem persists (j : ℕ) (hj : j < 2^29) : e^2/16 ≤ c j := by
  rw [corr]
  match j with
  | 0 => norm_num [state,e]
  | 1 => norm_num [state,e,r,s]
  | k+2 =>
    have le : (k:ℝ) ≤ 2^29 := by exact_mod_cast (show k ≤ 2^29 by omega)
    have p : 0 < e := by norm_num [e]
    have a : e/4 ≤ (state (k+1)).2 := by
      have q : e/4 ≤ e/2 * (1-4*e*(k:ℝ)) := by unfold e; linarith only [le]
      exact q.trans (transferred k).2.2
    have b : e/2 ≤ s := by norm_num [s,e]
    have d := mul_le_mul b a (by positivity) (by norm_num [s,e])
    change _ ≤ (r*(state (k+1)).1 + s*(state (k+1)).2)/2
    linarith only [d,mul_nonneg (show 0 ≤ r by norm_num [r,e]) (transferred (k+1)).1]

theorem obstruction :
    16 * (∑ a : Bool, ∑ x : Bool, (1/4:ℝ) * w a ^ 4 * (mode 1 0 a x)^2) <
      ∑ j ∈ range (2^29), count 4 j * c j := by
  have total (n : ℕ) : (∑ j ∈ range n, count 4 j) = (n:ℝ)^4 := by
    induction n with
    | zero => simp
    | succ n ih => rw [sum_range_succ,ih,Nat.cast_succ,count]; ring
  refine lt_of_lt_of_le ?_ (sum_le_sum (s := range (2^29)) fun j hj =>
    mul_le_mul_of_nonneg_left (persists j (mem_range.mp hj)) (count_nn 4 j))
  rw [← sum_mul,total]
  norm_num [mode,w,sign,e,Fintype.sum_bool]

#print axioms positive
#print axioms marginals
#print axioms response
#print axioms margin
#print axioms lower
#print axioms on_signs
#print axioms iterate
#print axioms corr
#print axioms transferred
#print axioms persists
#print axioms obstruction
end ObliqueWilson.Wave.Leak
