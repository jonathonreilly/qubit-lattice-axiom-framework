import Std

/-! Finite contractions used in row 2322. All indices follow the source convention. -/
namespace R2322

def delta (i j : Nat) : Int := if i = j then 1 else 0

/-- Minus the axial Hessian of the photon covariance, in units 1/(4 π² t⁴). -/
def hessian (i j : Nat) : Int := 2 * delta i j - 8 * delta i 3 * delta j 3

def fieldCov (ij kl : Nat × Nat) : Int :=
  let (i, j) := ij
  let (k, l) := kl
  delta j l * hessian i k - delta j k * hessian i l
    - delta i l * hessian j k + delta i k * hessian j l

def stressTerms : List ((Nat × Nat) × Int) :=
  [((1, 0), 1), ((1, 3), 1), ((2, 0), -1), ((2, 3), -1)]

def wickNumerator : Int :=
  (stressTerms.map fun (ij, a) =>
    (stressTerms.map fun (kl, b) => 2 * a * b * (fieldCov ij kl)^2).sum).sum

theorem wickAxial : wickNumerator = 16 * 8 := by decide
#print axioms wickAxial

theorem maxwellDifference : (8 : Nat) * 8 * 9 = 576 := by decide
#print axioms maxwellDifference

/-- Spatial eigenvalues of the difference of the two diagonal probes. -/
def probeAxis (i : Nat) : Int := delta i 1 - delta i 2

theorem spatialTraces : (List.range 3 |>.map probeAxis).sum = 0 ∧
    ((List.range 3).map fun i => (probeAxis i)^2).sum = 2 := by decide
#print axioms spatialTraces

/-- Numerators over fifteen from the spherical second and fourth moments. -/
theorem angularNumerators : (4 : Int) * 2 * 5 = 40 ∧
    4 * (3 + 3 - 2 : Int) = 16 ∧ 30 - 40 + 16 = (6 : Int) := by decide
#print axioms angularNumerators

/-- Orientation tensor in the ordered Pauli basis. -/
def orient (i j k : Nat) : Int :=
  if i = j || j = k || k = i then 0 else if (i+1) % 3 = j then 1 else -1

def sumColors (f : Nat → Int) : Int := f 0 + f 1 + f 2

def minusTraceAdSquares : Int :=
  sumColors fun i => sumColors fun j => sumColors fun k =>
    -((-2 * orient i j k) * (-2 * orient i k j))

theorem colorTrace : minusTraceAdSquares = 3 * 8 := by decide
#print axioms colorTrace

theorem slopeArithmetic : (11 : Nat) * 8 * 3 = 24 * 11 ∧ 2 * 11 < 3 * 3^2 := by decide
#print axioms slopeArithmetic

/-- The affine exponents on a periodic transfer path, in lattice steps.
    Variables are the period, unit time shift, near endpoint and translation. -/
def arcResiduals (v : Int × Int × Int × Int) : List Int :=
  let (n, h, l, k) := v
  let u := h - l
  let w := u - l
  let directGap := 2 * l
  let returnGap := n - 2 * w - directGap
  let signedReturn := n - 2 * u - 2 * h - k
  [returnGap - directGap - (n - 2 * h),
   signedReturn - (directGap + k) - (n - 4 * h - 2 * k),
   returnGap - directGap - k - 2 * h - (n - 4 * h - k)]

/-- All three residuals are linear. Their four columns fix them identically. -/
theorem arcCoefficients :
    ([(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)].map arcResiduals) =
      List.replicate 4 [0, 0, 0] := by decide
#print axioms arcCoefficients

end R2322
