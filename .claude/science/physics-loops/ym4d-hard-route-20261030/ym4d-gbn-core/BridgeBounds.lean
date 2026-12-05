import Init

/-! Algebra and closed arithmetic for the diagonal Wilson bridge, row 2028.
The note proves the Fourier, variational, and finite-temperature estimates.
The polynomial identities use the scalar-first Hamilton product. All closed
rational decisions use kernel reduction.
-/
namespace GBNCore

section QuaternionCoordinates

variable {R : Type} [Lean.Grind.CommRing R]

structure Quaternion (R : Type) where
  re : R
  x : R
  y : R
  z : R

def mul (a b : Quaternion R) : Quaternion R :=
  ⟨a.re*b.re - a.x*b.x - a.y*b.y - a.z*b.z,
   a.re*b.x + a.x*b.re + a.y*b.z - a.z*b.y,
   a.re*b.y + a.y*b.re + a.z*b.x - a.x*b.z,
   a.re*b.z + a.z*b.re + a.x*b.y - a.y*b.x⟩

def conj (a : Quaternion R) : Quaternion R := ⟨a.re, -a.x, -a.y, -a.z⟩

def normSq (a : Quaternion R) : R := a.re^2 + a.x^2 + a.y^2 + a.z^2

def crossSq (a b : Quaternion R) : R :=
  (a.y*b.z - a.z*b.y)^2 + (a.z*b.x - a.x*b.z)^2 + (a.x*b.y - a.y*b.x)^2

theorem plaquette_scalar (a b : Quaternion R) :
    (mul (mul (mul a b) (conj a)) (conj b)).re =
      normSq a * normSq b - 2 * crossSq a b := by
  simp only [mul, conj, normSq, crossSq]
  grind

def firstAxis (c s : R) : Quaternion R := ⟨c,s,0,0⟩
def secondAxis (c s : R) : Quaternion R := ⟨c,0,s,0⟩

def cosDiff (c s c' s' : R) : R := c*c' + s*s'
def sinDiff (c s c' s' : R) : R := s*c' - c*s'
def cosSum (c s c' s' : R) : R := c*c' - s*s'
def sinSum (c s c' s' : R) : R := s*c' + c*s'

theorem first_transport (g : Quaternion R) (c s c' s' : R) :
    mul (mul (conj (firstAxis c' s')) g) (firstAxis c s) =
      ⟨cosDiff c s c' s' * g.re - sinDiff c s c' s' * g.x,
       sinDiff c s c' s' * g.re + cosDiff c s c' s' * g.x,
       cosSum c s c' s' * g.y + sinSum c s c' s' * g.z,
       cosSum c s c' s' * g.z - sinSum c s c' s' * g.y⟩ := by
  simp only [mul, conj, firstAxis, cosDiff, sinDiff, cosSum, sinSum, Quaternion.mk.injEq]
  grind

theorem second_transport (g : Quaternion R) (c s c' s' : R) :
    mul (mul (conj (secondAxis c' s')) g) (secondAxis c s) =
      ⟨cosDiff c s c' s' * g.re - sinDiff c s c' s' * g.y,
       cosSum c s c' s' * g.x - sinSum c s c' s' * g.z,
       sinDiff c s c' s' * g.re + cosDiff c s c' s' * g.y,
       cosSum c s c' s' * g.z + sinSum c s c' s' * g.x⟩ := by
  simp only [mul, conj, secondAxis, cosDiff, sinDiff, cosSum, sinSum, Quaternion.mk.injEq]
  grind

theorem pin_shift_factor (a b c e : R) :
    2*b*e*a^2 - 2*a*c*b^2 = 2*a*b*(a*e-c*b) := by grind

end QuaternionCoordinates

/- Unnormalised eigenvectors in the complexified imaginary space.
The two integers at a coordinate are its real and imaginary parts. -/
abbrev Line := List (Int × Int)

def firstLines : List Line :=
  [[(1,0),(0,0),(0,0)], [(0,0),(1,0),(0,1)], [(0,0),(1,0),(0,-1)]]

def secondLines : List Line :=
  [[(0,0),(1,0),(0,0)], [(0,1),(0,0),(1,0)], [(0,-1),(0,0),(1,0)]]

def innerRe (u v : Line) : Int :=
  (u.zipWith (fun a b => a.1*b.1 + a.2*b.2) v).sum

def innerIm (u v : Line) : Int :=
  (u.zipWith (fun a b => a.1*b.2 - a.2*b.1) v).sum

def overlapTest (u v : Line) : Bool :=
  decide (2*((innerRe u v)^2 + (innerIm u v)^2) ≤ innerRe u u * innerRe v v)

theorem eigenline_overlaps :
    firstLines.all (fun u => secondLines.all (overlapTest u)) = true := by decide +kernel

def s : Rat := 3 / 8
def t : Rat := 5 / 16
def d : Rat := s - t
def fluxBound : Rat := 2 * s * t
def radius : Rat := 1 / 2 ^ 14
def coupling : Rat := 2 ^ 23

theorem pin_arguments :
    0 < t ∧ t < s ∧ d = 1/16 ∧
    2*s*t^2 < 1/10 ∧ 2*t*s^2 < 1/10 ∧
    (99/100 : Rat)^2 ≤ 1-(1/10 : Rat)^2 := by decide +kernel

theorem global_energy :
    fluxBound = 15/64 ∧
    1/4 < 99/100 - 3*fluxBound - fluxBound^2/2 ∧
    9 + 3*fluxBound < 10 := by decide +kernel

theorem rotation_separation :
    s + t = 11/16 ∧
    2*((s+t)/2 - ((s+t)/2)^3/6) > 2/3 ∧
    (1/2 : Rat) < (5/7 : Rat)^2 ∧
    (1/9 : Rat)*(1-5/7) = 2/63 := by decide +kernel

theorem orbit_margin :
    (9/10 : Rat) < 1-d^2/2 ∧
    2/63 > (3+4/(9/10))*d^2 := by decide +kernel

theorem entropy_constants :
    (0 : Rat) < radius ∧ radius ≤ 1 ∧
    5*(3+27 : Rat) = 150 ∧ 32/radius^3 = (2 : Rat)^47 ∧
    (2 : Rat) < 1 + 7/10 + (7/10 : Rat)^2/2 + (7/10 : Rat)^3/6 ∧
    4*(150*radius^2 + 4*47*(7/10)/coupling) < (1/120 : Rat)^2 := by
  decide +kernel

theorem pin_contraction :
    39/40 ≤ 1-s^2/6 ∧
    21/100 < 2*s*t*(39/40)^3 ∧ 4*s*t < 1 ∧
    999/1000 < 1-d^2/24 := by decide +kernel

theorem response_margin :
    (7/5 : Rat)^2 < 2 ∧ (1/60 : Rat)/(7/5) = 1/84 ∧
    (999/1000)*d - 1/84 > 2*(51/100)*(79/100)*d ∧
    (1/2 : Rat) < 51/100 ∧ (1011/1000 : Rat) < coupling := by decide +kernel

#print axioms plaquette_scalar
#print axioms first_transport
#print axioms second_transport
#print axioms pin_shift_factor
#print axioms eigenline_overlaps
#print axioms pin_arguments
#print axioms global_energy
#print axioms rotation_separation
#print axioms orbit_margin
#print axioms entropy_constants
#print axioms pin_contraction
#print axioms response_margin

end GBNCore
