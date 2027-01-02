import Std
/-! Check 0 of row 2558 (FINISH row 2559), own file B: one exact instance of (4), (5), (6) and (20).
Two-state circle with 2L = 8 steps, step kernel U = [[2,1],[1,3]] (symmetric, positive, determinant 5), mark X = (1,-2) at row 1,
bounded reading F = (1,-1), u = 2 steps. For (20): shift n = 1, mark offset p = 1, move d = 2.
The kernel checks these numbers only. The general statements are the hand proofs in check.md. -/
namespace CheckB
structure M where (a b c d : Rat) deriving DecidableEq
def mul (x y : M) : M := ⟨x.a*y.a+x.b*y.c, x.a*y.b+x.b*y.d, x.c*y.a+x.d*y.c, x.c*y.b+x.d*y.d⟩
def U : M := ⟨2,1,1,3⟩
/-- literal powers U^0 .. U^10, verified by `table` -/
def P : Nat → M
  | 0 => ⟨1,0,0,1⟩ | 1 => ⟨2,1,1,3⟩ | 2 => ⟨5,5,5,10⟩ | 3 => ⟨15,20,20,35⟩ | 4 => ⟨50,75,75,125⟩
  | 5 => ⟨175,275,275,450⟩ | 6 => ⟨625,1000,1000,1625⟩ | 7 => ⟨2250,3625,3625,5875⟩
  | 8 => ⟨8125,13125,13125,21250⟩ | 9 => ⟨29375,47500,47500,76875⟩ | _ => ⟨106250,171875,171875,278125⟩
theorem table : ∀ i : Fin 10, P (i.1+1) = mul (P i.1) U := by decide +kernel
#print axioms table
def e (x : M) (i j : Fin 2) : Rat := if i = 0 then (if j = 0 then x.a else x.b) else (if j = 0 then x.c else x.d)
def s2 (g : Fin 2 → Rat) : Rat := g 0 + g 1
def X (i : Fin 2) : Rat := if i = 0 then 1 else -2
def F (i : Fin 2) : Rat := if i = 0 then 1 else -1
def Z : Rat := (P 8).a + (P 8).d
/-- E[A(y_0) B(y_s)] -/
def K (A B : Fin 2 → Rat) (s : Nat) : Rat := (s2 fun y => s2 fun w => A y * e (P s) y w * B w * e (P (8-s)) w y) / Z
/-- prediction of X(y_1) from y_{-j} = x and y_4 = r -/
def f (j : Nat) (x r : Fin 2) : Rat := (s2 fun y => e (P (1+j)) x y * X y * e (P 3) y r) / e (P (4+j)) x r
def S (j : Nat) : Rat := (s2 fun x => s2 fun r => e (P (4+j)) x r * e (P (4-j)) r x * (f j x r * f j x r)) / Z
/-- mean square of f_j - f_{j+1} under the law of rows -j-1, -j, 4 -/
def loss (j : Nat) : Rat := (s2 fun x' => s2 fun x => s2 fun r =>
  e U x' x * e (P (4+j)) x r * e (P (3-j)) r x' * ((f j x r - f (j+1) x' r) * (f j x r - f (j+1) x' r))) / Z

theorem four : S 0 = K X X 2 ∧ S 0 - S 1 = loss 0 ∧ S 1 - S 2 = loss 1 := by decide +kernel
#print axioms four
theorem five : S 1 ≤ K X X 4 ∧ S 2 ≤ K X X 6 ∧ S 1 ≠ K X X 4 ∧ S 2 ≠ K X X 6 := by decide +kernel
#print axioms five
/-- sup|F| = 1; centre -1 for S_0, centre -3 for S_1 and S_2 (m = 1, m u = 2 ≥ j) -/
theorem six : K F X 2 * K F X 2 ≤ S 0 ∧ K F X 4 * K F X 4 ≤ S 1 ∧ K F X 4 * K F X 4 ≤ S 2 := by decide +kernel
#print axioms six

/-! (20): D0 = U^4, k = U, B+ = U^5, E = U^6, A = U X U^3, g = A/D0, total length 2L+2n = 10. -/
def A (x z : Fin 2) : Rat := s2 fun y => e U x y * X y * e (P 3) y z
def g (x z : Fin 2) : Rat := A x z / e (P 4) x z
def var (x r : Fin 2) : Rat := (s2 fun z => e (P 4) x z * e U z r * (g x z * g x z)) / e (P 5) x r
  - ((s2 fun z => A x z * e U z r) / e (P 5) x r) * ((s2 fun z => A x z * e U z r) / e (P 5) x r)
/-- the whole pair moved by d = 2: marks at rows 1 and 3 of the first arc -/
def moved (x z : Fin 2) : Rat := (s2 fun y => s2 fun w => e U x y * X y * e (P 2) y w * X w * e U w z) / e (P 4) x z
def lhs : Rat := (s2 fun x => s2 fun r => e (P 5) x r * e (P 5) x r * var x r) / Z
def rhs : Rat := (s2 fun x => s2 fun z => e (P 4) x z * e (P 6) x z * (g x z * g x z - moved x z)) / Z
theorem twenty : lhs = rhs ∧ 0 < lhs := by decide +kernel
#print axioms twenty
/-- using the ordinary long arc U^5 in place of E = U^6 breaks the identity, so the arc length is tested -/
def wrong : Rat := (s2 fun x => s2 fun z => e (P 4) x z * e (P 5) x z * (g x z * g x z - moved x z)) / Z
theorem arc_matters : lhs ≠ wrong := by decide +kernel
#print axioms arc_matters
end CheckB
