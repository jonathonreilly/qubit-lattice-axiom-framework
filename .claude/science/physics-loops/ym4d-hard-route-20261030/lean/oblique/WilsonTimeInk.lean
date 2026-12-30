import WilsonTimeLocal

/-!
A bounded control on a one-dimensional ring. A letter has
three possible values. Products of the symmetric matrices below
give its word weights after taking a trace. No gauge law enters.
-/
noncomputable section
open Matrix Finset
namespace ObliqueWilson.Time.Ink

abbrev Mat := Matrix (Fin 2) (Fin 2) ℝ
abbrev Letter := Fin 3
abbrev Word (n : ℕ) := Fin n → Letter

def T (r : ℝ) : Mat :=
  !![(1+r)/2,(1-r)/2; (1-r)/2,(1+r)/2]

def M (r : ℝ) (i : Letter) : Mat :=
  let a := (1+r)/2
  let b := (1-r)/2
  if i = 1 then !![6*a/16,10*b/16; 10*b/16,6*a/16] else
    let d := if i = 0 then -4*b else 4*b
    !![(5*a+d)/16,3*b/16; 3*b/16,(5*a-d)/16]

def line (r : ℝ) : (n : ℕ) → Word n → Mat
  | 0, _ => 1
  | n+1, w => M r (w 0) * line r n (fun i => w i.succ)

def mass (r : ℝ) (n : ℕ) (w : Word n) := trace (line r n w) / (1+r^n)

theorem symmetric (r : ℝ) (i : Letter) : (M r i)ᵀ = M r i := by
  ext j k
  fin_cases j <;> fin_cases k <;> simp [M] <;> split_ifs <;> rfl

def Dom (A : Mat) := A 0 1 = A 1 0 ∧ 0 ≤ A 0 1 ∧ A 0 1 ≤ A 0 0 ∧ A 0 1 ≤ A 1 1

variable {r : ℝ} (lo : 1/2 ≤ r) (hi : r ≤ 1)
include lo hi

theorem dom (i : Letter) : Dom (M r i) := by
  fin_cases i <;> norm_num [Dom,M] <;> constructor <;> try constructor
  all_goals linarith

theorem entries (i : Letter) (j k : Fin 2) : 0 ≤ M r i j k := by
  obtain ⟨a,b,c,d⟩ := dom lo hi i
  fin_cases j <;> fin_cases k <;> first | exact b.trans c | exact b | exact b.trans_eq a | exact b.trans d

theorem line_nn (n : ℕ) (w : Word n) (j k : Fin 2) : 0 ≤ line r n w j k := by
  induction n generalizing j with
  | zero => simp [line,Matrix.one_apply]; split <;> norm_num
  | succ n ih =>
    rw [line,Matrix.mul_apply]
    exact sum_nonneg fun l _ => mul_nonneg (entries lo hi _ _ _) (ih _ l)

theorem positive (n : ℕ) (w : Word n) : 0 ≤ mass r n w := by
  have rp : 0 < r := by linarith
  rw [mass,trace_fin_two]
  exact div_nonneg (add_nonneg (line_nn lo hi _ _ _ _) (line_nn lo hi _ _ _ _)) (by positivity)

#print axioms symmetric
#print axioms dom
#print axioms positive
end ObliqueWilson.Time.Ink
