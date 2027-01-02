import Std
/- Row 2568, check C.  Own statements for the finite algebra used in check.md.  No analytic statement is formalized. -/
namespace Check2568

structure Q where
  a : Int
  b : Int
  c : Int
  d : Int
deriving DecidableEq

def mul (p q : Q) : Q :=
  ⟨p.a*q.a - p.b*q.b - p.c*q.c - p.d*q.d, p.a*q.b + p.b*q.a + p.c*q.d - p.d*q.c,
   p.a*q.c - p.b*q.d + p.c*q.a + p.d*q.b, p.a*q.d + p.b*q.c - p.c*q.b + p.d*q.a⟩
def dot (p q : Q) : Int := p.a*q.a + p.b*q.b + p.c*q.c + p.d*q.d
def E : Fin 3 → Q
  | 0 => ⟨0,1,0,0⟩
  | 1 => ⟨0,0,1,0⟩
  | 2 => ⟨0,0,0,1⟩
def eps (i j k : Fin 3) : Int :=
  if (i,j,k) = (0,1,2) ∨ (i,j,k) = (1,2,0) ∨ (i,j,k) = (2,0,1) then 1
  else if (i,j,k) = (2,1,0) ∨ (i,j,k) = (1,0,2) ∨ (i,j,k) = (0,2,1) then -1 else 0
/-- mixed block: A a b = (E_a Y).(E_b U), c b = Y.(E_b U) -/
def A (Y U : Q) (a b : Fin 3) : Int := dot (mul (E a) Y) (mul (E b) U)
def c (Y U : Q) (b : Fin 3) : Int := dot Y (mul (E b) U)

theorem units (i k : Fin 3) :
    mul (E i) (E k) = ⟨if i = k then -1 else 0, eps i k 0, eps i k 1, eps i k 2⟩ := by
  revert i k; decide
#print axioms units

theorem eps_cyclic (i k l : Fin 3) : eps l i k = eps i k l ∧ -2 * eps l i k + eps i k l = - eps i k l := by
  revert i k l; decide
#print axioms eps_cyclic

theorem gram (Y U : Q) : ∀ b b' : Fin 3,
    A Y U 0 b * A Y U 0 b' + A Y U 1 b * A Y U 1 b' + A Y U 2 b * A Y U 2 b' + c Y U b * c Y U b'
      = if b = b' then dot Y Y * dot U U else 0 := by
  intro b b'
  match b, b' with
  | 0, 0 => simp [A, c, dot, mul, E]; grind
  | 0, 1 => simp [A, c, dot, mul, E]; grind
  | 0, 2 => simp [A, c, dot, mul, E]; grind
  | 1, 0 => simp [A, c, dot, mul, E]; grind
  | 1, 1 => simp [A, c, dot, mul, E]; grind
  | 1, 2 => simp [A, c, dot, mul, E]; grind
  | 2, 0 => simp [A, c, dot, mul, E]; grind
  | 2, 1 => simp [A, c, dot, mul, E]; grind
  | 2, 2 => simp [A, c, dot, mul, E]; grind
#print axioms gram

/-- the second turn in the Y slot: X_{Y,1} A_{1b} = -c_b -/
theorem slot (Y U : Q) (b : Fin 3) : dot (mul (E 0) (mul (E 0) Y)) (mul (E b) U) = - c Y U b := by
  match b with
  | 0 => simp [c, dot, mul, E]; grind
  | 1 => simp [c, dot, mul, E]; grind
  | 2 => simp [c, dot, mul, E]; grind
#print axioms slot

/-- sums over the three directions used for (20) -/
theorem heights (Y U : Q) :
    dot (mul (E 0) Y) U ^ 2 + dot (mul (E 1) Y) U ^ 2 + dot (mul (E 2) Y) U ^ 2 = dot Y Y * dot U U - dot Y U ^ 2 ∧
    dot (mul (E 0) (mul (E 0) Y)) U + dot (mul (E 1) (mul (E 1) Y)) U + dot (mul (E 2) (mul (E 2) Y)) U = -3 * dot Y U := by
  constructor
  · simp [dot, mul, E]; grind
  · simp [dot, mul, E]; grind
#print axioms heights

/-- exact squared chord of (x^2, y^2, sqrt 2 x y) -/
theorem chord_exact (x y u v : Int) :
    (x^2-u^2)^2 + (y^2-v^2)^2 + 2*(x*y-u*v)^2 = (x^2+y^2-u^2-v^2)^2 + 2*(x*v-y*u)^2 := by grind
#print axioms chord_exact

/-- ((k-1)/k) / ((2k+1)/(2k)) = (2k-2)/(2k+1), and 4-(2-1/k) = 2+1/k, denominators cleared -/
theorem exponents (k : Int) :
    ((k-1)*(2*k))*(2*k+1) = (2*k-2)*(k*(2*k+1)) ∧ 4*k-(2*k-1) = 2*k+1 := by
  constructor <;> grind
#print axioms exponents

/-- constants of A.3: 3 sqrt2 < 4.2427, 24*(4+4.2427) = 197.8248, sqrt 96 < 9.8, sum < 208 -/
theorem step_constant : 9*2*10000^2 < 42427^2 ∧ 24*(40000+42427) = 1978248 ∧ 96*10^2 < 98^2 ∧
    1978248 + 98000 < 2080000 := by decide
#print axioms step_constant

/-- m=5, T_5 = 4+2 sqrt3.  Loose cost 2+5K: K=1.09 passes, K=1.10 fails.
    Sharp cost 1+2 sqrt(2K)+3K: K=1.145 passes, K=1.15 fails.  Brackets for the roots are checked by squares. -/
theorem five_loose : (5*109-200)^2 < 3*200^2 ∧ 3*200^2 < (5*110-200)^2 := by decide
#print axioms five_loose
theorem five_sharp :
    (2290*10^5 < 15133^2 ∧ 173205^2 < 3*100000^2 ∧ 10000+2*15133+34350 < 40000+34641) ∧
    (1516^2 < 2300000 ∧ 3*10000^2 < 17321^2 ∧ 40000+2*17321 < 10000+2*15160+34500) := by decide
#print axioms five_sharp

/-- at K=1 the sharp cost 4+2 sqrt2 exceeds T_3 = 2+sqrt2 and T_4 = 3+sqrt5, and is below T_5 -/
theorem short_lists : 5 < 3^2 ∧ (2:Int) < 3 ∧ 14^2 < 2*10^2 ∧ 10+2*14 > 3*10 := by decide
#print axioms short_lists

/-- pins 1 ≤ i < m: the smaller distance index is at most m/2, a value is hit by at most two cuts -/
theorem cuts (m i j k : Nat) (hi : i < j) (hj : j < k) (hk : k < m) :
    ¬ (min i (m-i) = min j (m-j) ∧ min j (m-j) = min k (m-k)) := by omega
#print axioms cuts

end Check2568
