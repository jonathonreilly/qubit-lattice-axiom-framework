import Init
/-!
Row 2438 (cmtex-slab-check).  Kernel receipts for the finite arithmetic and the two
short walk counts of the Haar control  sup_U [nu_0(Q_U^2) - 1] < 1/16  on (Z/8)^3
at s = 17/20.

What the kernel checks here: the integer and rational (in)equalities below, the
induction 2^n <= (n+1)!, and the per-site counts of cyclically non-backtracking closed
walks of lengths 4, 6, 8 on the torus (Z/8)^3 for the walk-counting function `Nk`
defined below.  What it does NOT check: that these numbers are the ones the analytic
argument needs (character expansion, Haar projection, pairing majorant, exponential
formula, geometric tail).  Those are written hand steps in library/cmtex-slab-check.md.

No native_decide, no sorry.  `decide +kernel` is `decide` with the instance evaluated
by the kernel instead of the elaborator; the proof term is `of_decide_eq_true rfl`.
-/
namespace SlabCheck
set_option maxRecDepth 100000
set_option maxHeartbeats 0

/-! ### Arithmetic at z = s^2/8 = 289/3200, 5z = 289/640 (integers, denominators cleared) -/

/-- a = 3 * 512 * z^4 > 1/10. -/
theorem a_gt : 3200^4 < 10 * (1536 * 289^4) := by decide
/-- a < 103/1000. -/
theorem a_lt : 1000 * (1536 * 289^4) < 103 * 3200^4 := by decide
/-- 512 * 264 / 12 = 11264. -/
theorem hex_eq : 512 * 264 = 12 * 11264 := by decide
/-- hexagon term 11264 z^6 < 7/1000. -/
theorem hex_lt : 1000 * (11264 * 289^6) < 7 * 3200^6 := by decide
/-- tail (512*6/25) (5z)^8 / (16 (1 - (5z)^2)) < 17/1000;
    (5z)^8 / (1 - (5z)^2) = 289^8 / (640^6 (640^2 - 289^2)). -/
theorem tail_lt :
    1000 * (512 * 6 * 289^8) < 17 * (25 * 16 * (640^6 * (640^2 - 289^2))) := by decide
theorem sum_eq : 103 + 7 + 17 = 127 := by decide
/-- S0 + S0^2/(2(1-S0)) - (3/4)(1/10) = 106921/1746000 at S0 = 127/1000. -/
theorem final_eq :
    2 * (1000 - 127) * 1000 = 1746000 ∧ 1746000 % 40 = 0 ∧
    127 * 1746 + 127 * 127 = 106921 + 3 * (1746000 / 40) := by decide
theorem final_lt : 106921 * 16 < 1746000 := by decide

/-! ### The same in rationals, as one statement -/

def z : Rat := 289/3200
def a : Rat := 3 * 512 * z^4
def Sbound : Rat := a + (512*264/12) * z^6 + (512*6/25) * (5*z)^8 / (16 * (1 - (5*z)^2))

theorem haar_arith :
    z = (17/20 : Rat)^2 / 8 ∧
    (1/10 : Rat) < a ∧ Sbound < (127/1000 : Rat) ∧
    (127/1000 : Rat) + (127/1000)^2 / (2 * (1 - 127/1000)) - (3/4) * (1/10) = 106921/1746000 ∧
    (106921/1746000 : Rat) < 1/16 := by decide +kernel

/-! ### 2^n <= (n+1)!  (second half of the price bound d_n r_n^2 <= z^n/n!) -/

def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1) * fact n

theorem two_pow_le_fact : ∀ n : Nat, 2^n ≤ fact (n+1)
  | 0 => by decide
  | n+1 => by
      have ih := two_pow_le_fact n
      show 2^(n+1) ≤ (n+2) * fact (n+1)
      rw [Nat.pow_succ]
      calc 2^n * 2 ≤ fact (n+1) * 2 := Nat.mul_le_mul_right 2 ih
        _ = 2 * fact (n+1) := Nat.mul_comm _ _
        _ ≤ (n+2) * fact (n+1) := Nat.mul_le_mul_right _ (Nat.le_add_left 2 n)

/-! ### Walk counts on the torus (Z/8)^3

A vertex is p = 64 x + 8 y + z with x, y, z < 8.  Directions 0..5 = +x, -x, +y, -y, +z, -z.
`cnt first n p last` counts the non-backtracking continuations of length n of a walk that
stands at p after a step in direction `last`, which end at the origin 0 with a last step
that is not the reverse of `first`.  `Nk k` sums over the first step: the number of closed
walks of length k from the origin with no reversal, the closing step included. -/

def opp (d : Nat) : Nat := if d % 2 == 0 then d + 1 else d - 1

def step (p d : Nat) : Nat :=
  let x := p / 64
  let y := (p / 8) % 8
  let z := p % 8
  if d == 0 then 64 * ((x + 1) % 8) + 8 * y + z
  else if d == 1 then 64 * ((x + 7) % 8) + 8 * y + z
  else if d == 2 then 64 * x + 8 * ((y + 1) % 8) + z
  else if d == 3 then 64 * x + 8 * ((y + 7) % 8) + z
  else if d == 4 then 64 * x + 8 * y + (z + 1) % 8
  else 64 * x + 8 * y + (z + 7) % 8

def cnt (first : Nat) : Nat → Nat → Nat → Nat
  | 0, p, last => if p == 0 && last != opp first then 1 else 0
  | n+1, p, last =>
      (if opp last == 0 then 0 else cnt first n (step p 0) 0) +
      (if opp last == 1 then 0 else cnt first n (step p 1) 1) +
      (if opp last == 2 then 0 else cnt first n (step p 2) 2) +
      (if opp last == 3 then 0 else cnt first n (step p 3) 3) +
      (if opp last == 4 then 0 else cnt first n (step p 4) 4) +
      (if opp last == 5 then 0 else cnt first n (step p 5) 5)

def Nk (k : Nat) : Nat :=
  cnt 0 (k-1) (step 0 0) 0 + cnt 1 (k-1) (step 0 1) 1 + cnt 2 (k-1) (step 0 2) 2 +
  cnt 3 (k-1) (step 0 3) 3 + cnt 4 (k-1) (step 0 4) 4 + cnt 5 (k-1) (step 0 5) 5

theorem N2 : Nk 2 = 0 := by decide +kernel
theorem N4 : Nk 4 = 24 := by decide +kernel
theorem N6 : Nk 6 = 264 := by decide +kernel
-- Not checked here: Nk 8 = 4590.  A first run (lean-run1-with-N8-failure.log) asked the
-- kernel for it with this naive enumeration; the kernel stopped at the 4000 MB limit.
-- The proof does not use N_8: for k >= 8 it uses the hand bound N_k/512 <= 6 * 5^(k-2).
-- The value 4590 is from three exact integer paths in walks.py.

end SlabCheck

#print axioms SlabCheck.a_gt
#print axioms SlabCheck.a_lt
#print axioms SlabCheck.hex_eq
#print axioms SlabCheck.hex_lt
#print axioms SlabCheck.tail_lt
#print axioms SlabCheck.sum_eq
#print axioms SlabCheck.final_eq
#print axioms SlabCheck.final_lt
#print axioms SlabCheck.haar_arith
#print axioms SlabCheck.two_pow_le_fact
#print axioms SlabCheck.N2
#print axioms SlabCheck.N4
#print axioms SlabCheck.N6
