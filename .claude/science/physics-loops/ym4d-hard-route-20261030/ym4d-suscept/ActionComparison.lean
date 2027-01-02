import Init

/-! Polynomial identities for the Wilson action comparison.
The analytic estimates and measure constructions are in the research note. -/
namespace ActionComparison

open Lean.Grind

section Algebra
variable {R : Type} [CommRing R]

/-- Order of the four slots: Ln, n, LM, M. -/
def contrast (w large small auxLarge auxSmall : R) : R :=
  large - small - w * (auxLarge - auxSmall)

/-- The pair numerators on a simplex vanish after any common shape shift.
    A common denominator and the factor 2 in the Wilson exponent are cleared. -/
theorem simplexCancellation (w volume scale h : R) :
    contrast w (9*(scale*(w*volume))-3+2*h) (9*(w*volume)-3+2*h)
      (9*(scale*volume)-3+2*h) (9*volume-3+2*h) = 0 := by
  unfold contrast
  grind

/-- Raw moments after taking two independent copies. -/
theorem squaredPair (mass first second : R) :
    second*mass - 2*first*first + mass*second =
      2*(second*mass-first^2) := by grind

/-- The two-edge minor of the cubic vertex, with the quarters cleared. -/
theorem cubicMinor (g plus minus : R) :
    4*(g^2 - plus*minus) =
      -4*g*(plus+minus-2*g) + (plus-minus)^2 - (plus+minus-2*g)^2 := by grind

/-- Sum of the four plaquette terms with their colour multiplicities. -/
theorem wilsonQuartic (g h : R) :
    -30*g^2 + (54*g^2+12*h^2) - 72*g*h - 12*h^2 =
      24*(g^2-3*g*h) := by grind

/-- Expansion of the ordered-axis sums, after summing over sites.
    The edge identity is the sum of the lattice Laplacian of G cubed. -/
theorem cubicAndGhost (h x y z fourth : R) (edge : y+z = -2*h) :
    -48*h-4*x+4*y+12*(z-y)-4*z+fourth =
      -64*h-4*x-16*y+fourth := by grind

/-- Collect the local g-dependent terms of the vacuum coefficient.
    Replace 8V(g-h) by V-1 only after clearing denominators. -/
theorem vacuumLocal (v g h : R) (edge : 8*v*(g-h) = v-1) :
    8*(9*v*(g^2-3*g*h) + 12*v*g^2) + (3*v+9)*g - 6*(v-2)*g =
      8*v*(-6*g^2+3*g)-6*g := by
  have hm := congrArg (fun z : R => 27*z*g) edge
  grind

/-- Constant Green-function shift in the position-space vacuum graphs. -/
theorem vacuumShift (g t energy curvature : R) :
    (-6*(g+t)^2+3*(g+t)-3*(energy+t*curvature)) -
      (-6*g^2+3*g-3*energy) =
        t*(-12*g+3-3*curvature)-6*t^2 := by grind

/-- The integrated periodic derivative has exactly the coefficient needed above. -/
theorem noQuadraticSize (g curvature : R)
    (periodic : 8*g-1 = 4*g-curvature) :
    -12*g+3-3*curvature = 0 := by grind

/-- The two elementary sine identities used in the Brillouin-zone integral. -/
theorem sineSquare (c : R) :
    4*(1-c^2) = 4*(2*(1-c)) - (2*(1-c))^2 := by grind

/-- Difference of inverse-log curvatures after the denominators are cleared.
    The denominators correspond to log B + k on the two sides. -/
theorem logTowerDifference (x y : R) :
    -(x+1)*y^2 + (y+1)*x^2 = (x-y)*(x*y+x+y) := by grind

end Algebra

section Budgets
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
  [Std.LawfulOrderLT R] [OrderedRing R]

theorem sourceBudget (a kept high : R)
    (hk : 16*kept ≤ a) (hh : 16*high ≤ a) : 8*(kept+high) ≤ a := by grind

theorem energyGrid (a floor atNode atPoint kept move allowance : R)
    (nonnegative : 0 ≤ allowance)
    (node : 32*kept ≤ a*atNode)
    (step : 32*move + 2*allowance ≤ a*floor)
    (shift : a*atNode ≤ a*atPoint + allowance)
    (lower : a*floor ≤ a*atPoint) : 16*(kept+move) ≤ a*atPoint := by grind

end Budgets

#print axioms simplexCancellation
#print axioms squaredPair
#print axioms cubicMinor
#print axioms wilsonQuartic
#print axioms cubicAndGhost
#print axioms vacuumLocal
#print axioms vacuumShift
#print axioms noQuadraticSize
#print axioms sineSquare
#print axioms logTowerDifference
#print axioms sourceBudget
#print axioms energyGrid

end ActionComparison
