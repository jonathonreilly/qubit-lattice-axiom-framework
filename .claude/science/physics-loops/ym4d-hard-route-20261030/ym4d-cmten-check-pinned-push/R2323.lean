/-
Row 2323: exact finite facts used by the check of row 2320.
Core Lean 4 only. Plain `decide` or explicit proof terms; no native_decide, no sorry.

1. The block tree for b = 3 ("move the first nonzero centred coordinate one step
   toward zero") on the 81 sites of {-1,0,1}^4: every non-root moves by one unit
   step, reaches the root in at most 4 parent steps, and distinct non-roots give
   distinct unordered trunk bonds.  Free links per block: 4*81 - 80 = 3*81 + 1.
2. The replica gluing in the cut direction (ring of length L = 8, cuts after
   positions 7 and 3): component counts (2,1,1,2) for swaps (00,10,01,11), and
   the explicit relabelling that turns the 11 gluing into the 00 gluing.
3. Count cancellations between the box of side l and its double.
-/

namespace R2323

/-- digit i (0,1,2 meaning -1,0,1) of a site code s < 81. -/
def dig (s i : Nat) : Nat := (s / (3 ^ i)) % 3

/-- parent: first coordinate (in order 0..3) with digit ≠ 1 moves one step toward 1. -/
def parent (s : Nat) : Nat :=
  if dig s 0 ≠ 1 then (if dig s 0 = 0 then s + 1 else s - 1)
  else if dig s 1 ≠ 1 then (if dig s 1 = 0 then s + 3 else s - 3)
  else if dig s 2 ≠ 1 then (if dig s 2 = 0 then s + 9 else s - 9)
  else if dig s 3 ≠ 1 then (if dig s 3 = 0 then s + 27 else s - 27)
  else s

/-- the root (all digits 1) has code 1 + 3 + 9 + 27 = 40. -/
def root : Nat := 40

/-- number of coordinates in which two codes differ. -/
def hamming (s t : Nat) : Nat :=
  (List.range 4).foldl (fun acc i => if dig s i = dig t i then acc else acc + 1) 0

/-- each coordinate of s and t differs by at most one. -/
def near (s t : Nat) : Bool :=
  (List.range 4).all fun i => (dig s i + 1 == dig t i) || (dig t i + 1 == dig s i) || (dig s i == dig t i)

def iter (k s : Nat) : Nat := Nat.repeat parent k s

theorem rootFixed : parent root = root := by decide

theorem unitStep : ∀ s, s < 81 → s ≠ root → (hamming s (parent s) = 1 ∧ near s (parent s) = true ∧ parent s < 81) := by
  decide

theorem reachesRoot : ∀ s, s < 81 → iter 4 s = root := by decide

/-- distinct non-roots s ≠ t never give the same unordered bond {s, parent s} = {t, parent t}. -/
def trunkOK : Bool :=
  (List.range 81).all fun s => (List.range 81).all fun t =>
    s == root || t == root || s == t || !(s == parent t && t == parent s)

theorem trunksDistinct : trunkOK = true := by decide

theorem freeCount : 4 * 81 - 80 = 3 * 81 + 1 := by decide

/-! Replica gluing on a ring of length 8 with two copies. -/

def L : Nat := 8

/-- next point; swap bits s1 (cut after L-1) and s2 (cut after L/2-1). -/
def nxt (s1 s2 : Bool) (p : Bool × Nat) : Bool × Nat :=
  let a := p.1
  let x := p.2
  let a1 := if x = L - 1 && s1 then !a else a
  let a2 := if x = L / 2 - 1 && s2 then !a1 else a1
  (a2, (x + 1) % L)

def orbitLen (s1 s2 : Bool) : Nat :=
  if Nat.repeat (nxt s1 s2) L (false, 0) = (false, 0) then L
  else if Nat.repeat (nxt s1 s2) (2 * L) (false, 0) = (false, 0) then 2 * L else 0

/-- number of components = 2L / (orbit length), since all orbits have equal length. -/
theorem components :
    (2 * L / orbitLen false false, 2 * L / orbitLen true false,
     2 * L / orbitLen false true, 2 * L / orbitLen true true) = (2, 1, 1, 2) := by decide

/-- relabel copies on the strip [0, L/2). -/
def sigma (p : Bool × Nat) : Bool × Nat := if p.2 < L / 2 then (!p.1, p.2) else p

theorem relabel : ∀ a : Bool, ∀ x, x < L →
    nxt true true (sigma (a, x)) = sigma (nxt false false (a, x)) := by decide

/-- per-torus multiplier in the mixed difference: 2 - 1 - 1 + 2 = 2 (as integers). -/
theorem torusMixed : (2 : Int) - 1 - 1 + 2 = 2 := by decide

/-! Count cancellations (general l, b). -/

theorem doubleSide (l : Nat) : (2 * l) ^ 4 = 16 * l ^ 4 := Nat.mul_pow 2 l 4

theorem bondCancel (l : Nat) : 16 * (4 * l ^ 4) = 4 * (2 * l) ^ 4 := by
  rw [doubleSide, Nat.mul_left_comm]

theorem sliceCancel (l b : Nat) : 16 * ((3 * b ^ 4 + 1) * l ^ 4) = (3 * b ^ 4 + 1) * (2 * l) ^ 4 := by
  rw [doubleSide, Nat.mul_left_comm]

end R2323

#print axioms R2323.rootFixed
#print axioms R2323.unitStep
#print axioms R2323.reachesRoot
#print axioms R2323.trunksDistinct
#print axioms R2323.freeCount
#print axioms R2323.components
#print axioms R2323.relabel
#print axioms R2323.torusMixed
#print axioms R2323.doubleSide
#print axioms R2323.bondCancel
#print axioms R2323.sliceCancel
