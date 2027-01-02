/-!
FiniteCounts.lean  (cmtey-crux-fable.md, section 5; Lean 4.36.0, core only, no Mathlib)

Exact counts in two finite subgroups of SU(2) that contain the centre {1, -1}:
the quaternion group Q_8 and the binary tetrahedral group 2T.

What the kernel checks in this file (arithmetic and finite enumeration only):
  (1) the coded multiplications are group laws on the listed elements (closure, associativity, unit, inverses),
      with -1 central of order two, and i^2 = j^2 = k^2 = ijk = -1;
  (2) `count t01 t02 t03 t12 t13 t23 = N`: the number of 4-tuples (g0, g1, g2, g3) of group elements with
      g_a g_b = g_b g_a when t_ab = false and g_a g_b = -(g_b g_a) when t_ab = true, for all a < b.
It does not check any statement about lattice gauge theory.  The step from these counts to partition functions at
beta = infinity is the hand proof of Proposition 5.1 in the note.

Q_8 coding: code = 2 * axis + sign; axis 0 = 1, 1 = i, 2 = j, 3 = k; sign 0 = plus, 1 = minus.
2T coding: a Hurwitz unit (a + b i + c j + d k)/2 with doubled integer coordinates (a, b, c, d) in {0, +-1, +-2}
is coded by the residues of its coordinates modulo 5, code = a + 5 b + 25 c + 125 d.  The doubled coordinates of
a product p q are B(p, q)/2 with B the integer quaternion product; modulo 5 this is 3 * B(p, q).  The residues
determine the coordinates because -2..2 are distinct modulo 5.
-/

set_option maxRecDepth 1000000

namespace Q8

def axT : List Nat := [0,1,2,3, 1,0,3,2, 2,3,0,1, 3,2,1,0]
def sgT : List Nat := [0,0,0,0, 0,1,0,1, 0,1,1,0, 0,0,1,1]

def mul (x y : Nat) : Nat :=
  2 * axT.getD (4 * (x / 2) + y / 2) 0 + (x % 2 + y % 2 + sgT.getD (4 * (x / 2) + y / 2) 0) % 2

def neg (x : Nat) : Nat := 2 * (x / 2) + (x % 2 + 1) % 2

def els : List Nat := [0,1,2,3,4,5,6,7]

theorem closed : ∀ x ∈ els, ∀ y ∈ els, mul x y ∈ els := by decide
#print axioms closed
theorem assoc : ∀ x ∈ els, ∀ y ∈ els, ∀ z ∈ els, mul (mul x y) z = mul x (mul y z) := by decide
#print axioms assoc
theorem unit : ∀ x ∈ els, mul 0 x = x ∧ mul x 0 = x := by decide
#print axioms unit
theorem inv : ∀ x ∈ els, ∃ y ∈ els, mul x y = 0 ∧ mul y x = 0 := by decide
#print axioms inv
/-- code 1 is -1: central, of order two, and `neg` is multiplication by it. -/
theorem minus_one : mul 1 1 = 0 ∧ ∀ x ∈ els, neg x = mul 1 x ∧ neg x = mul x 1 := by decide
#print axioms minus_one
/-- i = 2, j = 4, k = 6: i^2 = j^2 = k^2 = ijk = -1. -/
theorem relations : mul 2 2 = 1 ∧ mul 4 4 = 1 ∧ mul 6 6 = 1 ∧ mul (mul 2 4) 6 = 1 := by decide
#print axioms relations

def rel (t : Bool) (x y : Nat) : Bool :=
  if t then mul x y == neg (mul y x) else mul x y == mul y x

def count (t01 t02 t03 t12 t13 t23 : Bool) : Nat :=
  els.foldl (fun n a =>
    els.foldl (fun n b =>
      if rel t01 a b then
        els.foldl (fun n c =>
          if rel t02 a c && rel t12 b c then
            els.foldl (fun n d =>
              if rel t03 a d && rel t13 b d && rel t23 c d then n + 1 else n) n
          else n) n
      else n) n) 0

/-- commuting 4-tuples -/
theorem c4 : count false false false false false false = 736 := by decide
#print axioms c4
/-- the seven non-zero time-space twists v = (v1, v2, v3): planes (0,1), (0,2), (0,3) -/
theorem tw100 : count true false false false false false = 96 := by decide
#print axioms tw100
theorem tw010 : count false true false false false false = 96 := by decide
#print axioms tw010
theorem tw001 : count false false true false false false = 96 := by decide
#print axioms tw001
theorem tw110 : count true true false false false false = 96 := by decide
#print axioms tw110
theorem tw101 : count true false true false false false = 96 := by decide
#print axioms tw101
theorem tw011 : count false true true false false false = 96 := by decide
#print axioms tw011
theorem tw111 : count true true true false false false = 96 := by decide
#print axioms tw111
/-- the three spatial single-plane twists -/
theorem sp12 : count false false false true false false = 96 := by decide
#print axioms sp12
theorem sp13 : count false false false false true false = 96 := by decide
#print axioms sp13
theorem sp23 : count false false false false false true = 96 := by decide
#print axioms sp23

end Q8

namespace BT

/-- quaternion product of doubled coordinates modulo 5, divided by 2 (times 3 modulo 5); -1 is 4 modulo 5. -/
def mul (x y : Nat) : Nat :=
  let a1 := x % 5; let b1 := x / 5 % 5; let c1 := x / 25 % 5; let d1 := x / 125 % 5
  let a2 := y % 5; let b2 := y / 5 % 5; let c2 := y / 25 % 5; let d2 := y / 125 % 5
  let a := 3 * (a1 * a2 + 4 * (b1 * b2) + 4 * (c1 * c2) + 4 * (d1 * d2)) % 5
  let b := 3 * (a1 * b2 + b1 * a2 + c1 * d2 + 4 * (d1 * c2)) % 5
  let c := 3 * (a1 * c2 + 4 * (b1 * d2) + c1 * a2 + d1 * b2) % 5
  let d := 3 * (a1 * d2 + b1 * c2 + 4 * (c1 * b2) + d1 * a2) % 5
  a + 5 * b + 25 * c + 125 * d

/-- coordinatewise negation modulo 5 -/
def neg (x : Nat) : Nat :=
  (5 - x % 5) % 5 + 5 * ((5 - x / 5 % 5) % 5) + 25 * ((5 - x / 25 % 5) % 5) + 125 * ((5 - x / 125 % 5) % 5)

/-- 1 = (2,0,0,0) -> 2;  -1 -> 3;  i = (0,2,0,0) -> 10;  -i -> 15;  j -> 50;  -j -> 75;  k -> 250;  -k -> 375;
then the sixteen (+-1, +-1, +-1, +-1) with residues in {1, 4}. -/
def els : List Nat :=
  [2, 3, 10, 15, 50, 75, 250, 375,
   156, 159, 171, 174, 231, 234, 246, 249, 531, 534, 546, 549, 606, 609, 621, 624]

theorem length : els.length = 24 := by decide
#print axioms length
theorem nodup : els.Nodup := by decide
#print axioms nodup
theorem closed : ∀ x ∈ els, ∀ y ∈ els, mul x y ∈ els := by decide
#print axioms closed
theorem assoc : ∀ x ∈ els, ∀ y ∈ els, ∀ z ∈ els, mul (mul x y) z = mul x (mul y z) := by decide
#print axioms assoc
theorem unit : ∀ x ∈ els, mul 2 x = x ∧ mul x 2 = x := by decide
#print axioms unit
theorem inv : ∀ x ∈ els, ∃ y ∈ els, mul x y = 2 ∧ mul y x = 2 := by decide
#print axioms inv
/-- code 3 is -1: central, of order two, and `neg` is multiplication by it. -/
theorem minus_one : mul 3 3 = 2 ∧ ∀ x ∈ els, neg x = mul 3 x ∧ neg x = mul x 3 := by decide
#print axioms minus_one
/-- i = 10, j = 50, k = 250: i^2 = j^2 = k^2 = ijk = -1. -/
theorem relations : mul 10 10 = 3 ∧ mul 50 50 = 3 ∧ mul 250 250 = 3 ∧ mul (mul 10 50) 250 = 3 := by decide
#print axioms relations

def rel (t : Bool) (x y : Nat) : Bool :=
  if t then mul x y == neg (mul y x) else mul x y == mul y x

def count (t01 t02 t03 t12 t13 t23 : Bool) : Nat :=
  els.foldl (fun n a =>
    els.foldl (fun n b =>
      if rel t01 a b then
        els.foldl (fun n c =>
          if rel t02 a c && rel t12 b c then
            els.foldl (fun n d =>
              if rel t03 a d && rel t13 b d && rel t23 c d then n + 1 else n) n
          else n) n
      else n) n) 0

theorem c4 : count false false false false false false = 5856 := by decide
#print axioms c4
theorem tw100 : count true false false false false false = 96 := by decide
#print axioms tw100
theorem tw010 : count false true false false false false = 96 := by decide
#print axioms tw010
theorem tw001 : count false false true false false false = 96 := by decide
#print axioms tw001
theorem tw110 : count true true false false false false = 96 := by decide
#print axioms tw110
theorem tw101 : count true false true false false false = 96 := by decide
#print axioms tw101
theorem tw011 : count false true true false false false = 96 := by decide
#print axioms tw011
theorem tw111 : count true true true false false false = 96 := by decide
#print axioms tw111
theorem sp12 : count false false false true false false = 96 := by decide
#print axioms sp12
theorem sp13 : count false false false false true false = 96 := by decide
#print axioms sp13
theorem sp23 : count false false false false false true = 96 := by decide
#print axioms sp23

end BT
