import Std
/-!
Check 3c (row 2552), file 1: exact finite models, computed from the joint law by enumeration.
No `sorry`, no `native_decide`. Statements are written from the text of the source, not from its Lean files.

Part 1: the three-sign model of the source, section 1, as a joint law on (X, Z, R).
Part 2: the one-spin periodic chain with the flip mark, by enumeration of all 2^8 closed paths:
        the squared norms Y (cut x, z) and S (cut x, r) from their definitions as norms of
        conditional expectations, against the closed form (S16) of the source.
Part 3: the same for two spins on a circle of six steps (4^6 closed paths): S is the square of
        the one-spin value.
-/
namespace CheckS1

/-! ## Part 1: three independent fair signs, mark X·Z -/

def sgn (b : Bool) : Int := if b then 1 else -1
def mark (x z : Bool) : Int := sgn x * sgn z
def bools : List Bool := [false, true]
def sumB (f : Bool → Int) : Int := bools.foldl (fun acc b => acc + f b) 0

/-- Unnormalized conditional sums under the uniform law on (x, z, r). Each pair has weight 2. -/
def numXZ (x z : Bool) : Int := sumB (fun _r => mark x z)
def numXR (x _r : Bool) : Int := sumB (fun z => mark x z)
def numX (x : Bool) : Int := sumB (fun z => sumB (fun _r => mark x z))
def numZ (z : Bool) : Int := sumB (fun x => sumB (fun _r => mark x z))
def numR (_r : Bool) : Int := sumB (fun x => sumB (fun z => mark x z))

/-- Y = (1/8)·Σ_{x,z} numXZ²/2 = 1, S = (1/8)·Σ_{x,r} numXR²/2 = 0, and every one-row prediction is 0. -/
theorem signModel :
    sumB (fun x => sumB (fun z => numXZ x z ^ 2)) = 2 * 8 * 1 ∧
    sumB (fun x => sumB (fun r => numXR x r ^ 2)) = 0 ∧
    (∀ x r, numXR x r = 0) ∧
    (∀ x, numX x = 0) ∧ (∀ z, numZ z = 0) ∧ (∀ r, numR r = 0) := by decide
#print axioms signModel

/-! ## Part 2: one spin, eight steps, flip mark, by path enumeration -/

def bit (i t : Nat) : Bool := Nat.testBit i t

/-- One-step weight: `pw` if the two states agree, `qw` otherwise. -/
def stepW (pw qw : Nat) (a b : Bool) : Nat := if a == b then pw else qw

/-- Weight of the closed path `i` (bits = states at times 0..T-1). At step `s0` the transfer is
replaced by the flipped one when `marked` is true: that is the weight times the mark U(y,Fy')/U(y,y'). -/
def pathW (T pw qw s0 : Nat) (marked : Bool) (i : Nat) : Nat :=
  (List.range T).foldl (fun acc t =>
    acc * (if marked && t == s0 then stepW qw pw (bit i t) (bit i ((t + 1) % T))
           else stepW pw qw (bit i t) (bit i ((t + 1) % T)))) 1

def total (T pw qw s0 : Nat) (marked : Bool) : Nat :=
  (List.range (2 ^ T)).foldl (fun acc i => acc + pathW T pw qw s0 marked i) 0

/-- Sum over the paths with prescribed states at the two times t1, t2. -/
def cond2 (T pw qw s0 : Nat) (marked : Bool) (t1 : Nat) (v1 : Bool) (t2 : Nat) (v2 : Bool) : Nat :=
  (List.range (2 ^ T)).foldl (fun acc i =>
    if bit i t1 == v1 && bit i t2 == v2 then acc + pathW T pw qw s0 marked i else acc) 0

def cond1 (T pw qw s0 : Nat) (marked : Bool) (t1 : Nat) (v1 : Bool) : Nat :=
  (List.range (2 ^ T)).foldl (fun acc i =>
    if bit i t1 == v1 then acc + pathW T pw qw s0 marked i else acc) 0

def pairs : List (Bool × Bool) := [(false, false), (false, true), (true, false), (true, true)]

/-- For a list of (M_i, W_i): Σ_i M_i² Π_{j≠i} W_j and Π_j W_j, so that Σ M_i²/W_i = fst/snd. -/
def crossSum (l : List (Nat × Nat)) : Nat × Nat :=
  l.foldl (fun acc mw => (acc.1 * mw.2 + mw.1 ^ 2 * acc.2, acc.2 * mw.2)) (0, 1)

/-- T = 8, L = 4, n = 1; one-step weights 3 : 1 (so p = 3/4, q = 1/4, p - q = 1/2); x is time 7
(that is -1), z is time 3 = L-n, r is time 4 = L; the marked step is (0,1). -/
def mwXZ : List (Nat × Nat) :=
  pairs.map fun v => (cond2 8 3 1 0 true 7 v.1 3 v.2, cond2 8 3 1 0 false 7 v.1 3 v.2)
def mwXR : List (Nat × Nat) :=
  pairs.map fun v => (cond2 8 3 1 0 true 7 v.1 4 v.2, cond2 8 3 1 0 false 7 v.1 4 v.2)

theorem oneSpin_Z : total 8 3 1 0 false = 4 ^ 8 + 4 ^ 8 / 2 ^ 8 := by decide +kernel
#print axioms oneSpin_Z

/-- Y = 1: Σ_{x,z} M²/W = Z. -/
theorem oneSpin_Y : (crossSum mwXZ).1 = total 8 3 1 0 false * (crossSum mwXZ).2 := by decide +kernel
#print axioms oneSpin_Y

/-- S = 86613/87637: 87637·Σ_{x,r} M²/W = 86613·Z. -/
theorem oneSpin_S :
    87637 * (crossSum mwXR).1 = 86613 * (total 8 3 1 0 false * (crossSum mwXR).2) := by decide +kernel
#print axioms oneSpin_S

/-- The closed form (S16) at a' = (1/2)^3, b = (1/2)^5, with denominators cleared (a' = 4/32, b = 1/32):
(1 - s₁)(1 - b²)(1 + a'b) = 4b(a' - b), where 1 - s₁ = 1024/87637. -/
theorem oneSpin_closedForm :
    (87637 - 86613) * ((32 ^ 2 - 1) * (32 ^ 2 + 4 * 1)) * (32 ^ 2) = 4 * 1 * (4 - 1) * 87637 * (32 ^ 2 * 32 ^ 2) := by
  decide
#print axioms oneSpin_closedForm

/-- Every single row predicts the same scalar m = 255/257 = (1 - 2⁻⁸)/(1 + 2⁻⁸). -/
theorem oneSpin_oneRow :
    ∀ t ∈ [7, 3, 4, 0], ∀ v ∈ bools, 257 * cond1 8 3 1 0 true t v = 255 * cond1 8 3 1 0 false t v := by
  decide +kernel
#print axioms oneSpin_oneRow

/-- The centred ratio (S - m²)/(Y - m²) with Y = 1, S = 86613/87637, m = 255/257 equals 84/341. -/
theorem oneSpin_centred :
    341 * ((86613 : Int) * 257 ^ 2 - 255 ^ 2 * 87637) = 84 * ((257 ^ 2 - 255 ^ 2) * 87637) := by decide
#print axioms oneSpin_centred

/-! ## Part 3: two spins, six steps -/

/-- State at time t of path i, as two bits. -/
def st (i t : Nat) : Nat := (i / 4 ^ t) % 4
def spinW (pw qw : Nat) (a b : Nat) : Nat :=
  stepW pw qw (Nat.testBit a 0) (Nat.testBit b 0) * stepW pw qw (Nat.testBit a 1) (Nat.testBit b 1)

def pathW2 (T pw qw s0 : Nat) (marked : Bool) (i : Nat) : Nat :=
  (List.range T).foldl (fun acc t =>
    acc * (if marked && t == s0 then spinW qw pw (st i t) (st i ((t + 1) % T))
           else spinW pw qw (st i t) (st i ((t + 1) % T)))) 1

def total2 (T pw qw s0 : Nat) : Nat :=
  (List.range (4 ^ T)).foldl (fun acc i => acc + pathW2 T pw qw s0 false i) 0

def cond22 (T pw qw s0 : Nat) (marked : Bool) (t1 v1 t2 v2 : Nat) : Nat :=
  (List.range (4 ^ T)).foldl (fun acc i =>
    if st i t1 == v1 && st i t2 == v2 then acc + pathW2 T pw qw s0 marked i else acc) 0

def pairs4 : List (Nat × Nat) :=
  (List.range 4).flatMap fun a => (List.range 4).map fun b => (a, b)

/-- T = 6, L = 3, n = 1; weights 7 : 1 (p - q = 3/4); x is time 5, z is time 2, r is time 3. -/
def mw2XZ : List (Nat × Nat) :=
  pairs4.map fun v => (cond22 6 7 1 0 true 5 v.1 2 v.2, cond22 6 7 1 0 false 5 v.1 2 v.2)
def mw2XR : List (Nat × Nat) :=
  pairs4.map fun v => (cond22 6 7 1 0 true 5 v.1 3 v.2, cond22 6 7 1 0 false 5 v.1 3 v.2)

theorem twoSpin_Y : (crossSum mw2XZ).1 = total2 6 7 1 0 * (crossSum mw2XZ).2 := by decide +kernel
#print axioms twoSpin_Y

/-- S = s₁² with s₁ = 28706689/40650625, the one-spin value at a' = (3/4)², b = (3/4)⁴. -/
theorem twoSpin_S :
    40650625 ^ 2 * (crossSum mw2XR).1 = 28706689 ^ 2 * (total2 6 7 1 0 * (crossSum mw2XR).2) := by
  decide +kernel
#print axioms twoSpin_S

/-- The one-spin closed form at a' = 9/16 = 144/256, b = 81/256:
(1 - s₁)(1 - b²)(1 + a'b) = 4b(a' - b) with 1 - s₁ = (40650625 - 28706689)/40650625. -/
theorem twoSpin_closedForm :
    (40650625 - 28706689) * ((256 ^ 2 - 81 ^ 2) * (256 ^ 2 + 144 * 81)) * (256 ^ 2) =
      4 * 81 * (144 - 81) * 40650625 * (256 ^ 2 * 256 ^ 2) := by decide
#print axioms twoSpin_closedForm

end CheckS1
