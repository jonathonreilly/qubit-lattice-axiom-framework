import Lean

/- Algebra for the blocked SU(2) reading. All identities are polynomial.
   Imaginary coordinates are ordered by i j = k. -/

namespace FrameCheck
variable {R : Type} [Lean.Grind.CommRing R]

structure Quat (R : Type) where
  t : R
  x : R
  y : R
  z : R

def mul (a b : Quat R) : Quat R :=
  ⟨a.t*b.t - a.x*b.x - a.y*b.y - a.z*b.z,
   a.t*b.x + b.t*a.x + a.y*b.z - a.z*b.y,
   a.t*b.y + b.t*a.y + a.z*b.x - a.x*b.z,
   a.t*b.z + b.t*a.z + a.x*b.y - a.y*b.x⟩

def bar (a : Quat R) : Quat R := ⟨a.t,-a.x,-a.y,-a.z⟩
def normSq (a : Quat R) : R := a.t*a.t + a.x*a.x + a.y*a.y + a.z*a.z
def det (a b c : Quat R) : R :=
  (a.y*b.z - a.z*b.y)*c.x + (a.z*b.x - a.x*b.z)*c.y +
    (a.x*b.y - a.y*b.x)*c.z
def crossSq (a b : Quat R) : R :=
  (a.y*b.z-a.z*b.y)^2 + (a.z*b.x-a.x*b.z)^2 + (a.x*b.y-a.y*b.x)^2

theorem alternating (a b c : Quat R) :
    (mul (mul a c) b).t - (mul (mul a b) c).t = 2 * det a b c := by
  simp only [mul, det]
  grind
#print axioms alternating

theorem anchor (a b : Quat R) :
    det a b (mul a b) = crossSq a b := by
  simp only [det, mul, crossSq]
  grind
#print axioms anchor

theorem commutator (a b : Quat R) :
    normSq a * normSq b - (mul (mul (mul a b) (bar a)) (bar b)).t =
      2 * crossSq a b := by
  simp only [mul, normSq, bar, crossSq]
  grind
#print axioms commutator

theorem readTrace (a b c v : Quat R) :
    det a b (mul c v) + det a b (mul c (bar v)) = 2 * v.t * det a b c := by
  simp only [det, mul, bar]
  grind
#print axioms readTrace

theorem squareProbe (a b : Quat R) :
    crossSq (mul a a) b = 4 * a.t^2 * crossSq a b := by
  simp only [mul, crossSq]
  grind
#print axioms squareProbe

theorem dotProbe (a b : Quat R) :
    (mul (bar a) b).t^2 - (mul a b).t^2 =
       4 * a.t * b.t * (a.x*b.x+a.y*b.y+a.z*b.z) := by
  simp only [mul, bar]
  grind
#print axioms dotProbe

theorem overlapTimes (b w : Nat) (h : 4*w ≤ b) (he : b % 2 = 0) :
    b/2 - 2*w + b/2 + 2*w = b ∧ 2*(b/2 - 2*w) = b - 4*w := by
  omega
#print axioms overlapTimes

theorem torusLabels : (2:Nat)^3 = 8 ∧ ((2:Nat)^3 * 2^3)^4 = 2^24 := by
  decide +kernel
#print axioms torusLabels

theorem pressureFactors :
    (2:Rat) - 4/8 = 3/2 ∧ (2:Rat) - 1/8 = 15/8 ∧
    (2:Rat) * 4^3 = 128 ∧ (2:Rat) * 128 = 256 := by
  decide +kernel
#print axioms pressureFactors

end FrameCheck
