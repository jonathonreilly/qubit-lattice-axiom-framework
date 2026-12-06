import Init

/-! Algebra for the transported SU(2) twist and the ceiling in FINISH row 2228.
    The measure, differentiation, and sewing arguments are in the check note. -/

namespace TwistCheck2228
open Lean.Grind

section Colour

structure Vec (R : Type) where
  x : R
  y : R
  z : R

variable {R : Type} [CommRing R]

def dot (a b : Vec R) : R := a.x * b.x + a.y * b.y + a.z * b.z

def cross (a b : Vec R) : Vec R :=
  ⟨a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x⟩

theorem spatialFirst (a v w : Vec R) : dot (cross a v) w = dot a (cross v w) := by
  dsimp [dot, cross]
  grind
#print axioms spatialFirst

theorem spatialSecond (a v w : Vec R) :
    dot (cross a (cross a v)) w = dot a v * dot a w - dot a a * dot v w := by
  dsimp [dot, cross]
  grind
#print axioms spatialSecond

theorem threeAxes (v w : Vec R) :
    (dot v w - v.x * w.x) + (dot v w - v.y * w.y) + (dot v w - v.z * w.z) =
      2 * dot v w := by
  dsimp [dot]
  grind
#print axioms threeAxes

end Colour

/- The closed integer checks use the chordal radius 1 / (2 sqrt β).
   They bound Haar volume, plaquette energy, entropy, and the two transverse
   orientations. All denominators in comparisons are cleared. -/
theorem ceilingConstants :
    6 * 4 ≤ (32 : Nat) ∧ 32 * 2^3 = (2^8 : Nat) ∧
    6 * 4^2 = (2 * 48 : Nat) ∧ 48 = (12 * 2^2 : Nat) ∧
    3 * 8 + 12 = (36 : Nat) ∧ 36 ≤ (40 : Nat) ∧ 3 * 3 ≤ (2 * 9 : Nat) ∧
    2 * (3 * 2) = (12 : Nat) ∧ 3 + 1 = (4 : Nat) ∧ 4 ≤ (12 : Nat) := by decide
#print axioms ceilingConstants

/-- The integer numerator before division by the squared height. -/
def weightedPrefix (d : Int) : Nat → Int
  | 0 => 0
  | k + 1 => weightedPrefix d k + (k : Int) * (d - k)^2

/-- Discrete antiderivative, scaled by twelve. -/
def primitive (d k : Int) : Int :=
  6 * d^2 * k * (k - 1) - 4 * d * k * (k - 1) * (2*k - 1) + 3 * k^2 * (k - 1)^2

theorem primitiveStep (d k : Int) :
    primitive d (k + 1) = primitive d k + 12 * (k * (d - k)^2) := by
  unfold primitive
  grind
#print axioms primitiveStep

theorem prefixIdentity (d : Int) (k : Nat) :
    12 * weightedPrefix d k = primitive d k := by
  induction k with
  | zero => simp [weightedPrefix, primitive]
  | succ k ih =>
    simp only [weightedPrefix, Int.natCast_succ, Int.mul_add, ih, primitiveStep]
#print axioms prefixIdentity

theorem profileSum (d : Nat) :
    12 * weightedPrefix d d = (d : Int)^2 * ((d : Int)^2 - 1) := by
  rw [prefixIdentity]
  unfold primitive
  grind
#print axioms profileSum

end TwistCheck2228
