import Std

namespace Trace2518
-- Integer contractions in three spatial dimensions. Q = I and Q = e_1 e_1^t.
theorem massiveWeights :
    (1 + 1 + 1 : Nat)^2 = 9 ∧
    (3 : Int) * 3 - 3^2 = 0 ∧
    (3 : Int) * 1 - 1^2 = 2 := by decide +kernel
#print axioms massiveWeights

-- Differentiating r^{-4} and then r^{-6}. Wick pair factor and 1/4 from two traces.
theorem canonicalScalar :
    (2 : Nat) * 4 * (4-2) * 6 * (6-2) = 4 * 96 ∧
    (4 : Nat) - 2 = 2 ∧ (4 : Nat) - 1 = 3 := by decide +kernel
#print axioms canonicalScalar

theorem laplaceAndPowers :
    (4 : Nat) * 3 * 2 * 1 = 24 ∧ 2 * 12 = 24 ∧
    (3 : Int) + 2 * 1 = 5 ∧ (2 : Int) + 4 = 6 ∧
    (2 : Int) - 1 + 3 + 4 = 8 ∧ (7 : Int) - 8 = -1 ∧
    (3 : Int) - 1 + 4 = 6 := by decide +kernel
#print axioms laplaceAndPowers

theorem tailExponents :
    (5 : Int) - 2 * 3 = -1 ∧ (4 : Int) - 3 * 2 = -2 ∧
    (2 : Int) - 4 < 0 ∧ (5 : Int) - 2 * 3 < 0 ∧
    (8 : Int) - 6 - 3 < 0 := by decide +kernel
#print axioms tailExponents

-- Increasingly ordered face pairs in four dimensions.
def axes : List Nat := [0,1,2,3]
def faces : List (Nat × Nat) := axes.flatMap fun i =>
    (axes.filter (fun j => i < j)).map fun j => (i,j)
def kr (i j : Nat) : Int := if i = j then 1 else 0
def second (k i j : Nat) : Int := 8 * kr i k * kr j k - 2 * kr i j
def edge (k : Nat) (p q : Nat × Nat) : Int :=
  kr p.2 q.1 * second k p.1 q.2 - kr p.2 q.2 * second k p.1 q.1 -
  kr p.1 q.1 * second k p.2 q.2 + kr p.1 q.2 * second k p.2 q.1
def reflectionSign (k : Nat) (p : Nat × Nat) := 1 - 2 * (kr p.1 k + kr p.2 k)

theorem axisKernel :
    faces.length = 6 ∧ (axes.all fun k => faces.all fun p => faces.all fun q =>
      edge k p q == (if p = q then 4 * reflectionSign k p else 0)) = true := by
  decide +kernel
#print axioms axisKernel

theorem axisNorm :
    (axes.all fun k => (faces.map fun p => 2 * (reflectionSign k p)^2).sum == (12 : Int))
      = true := by decide +kernel
#print axioms axisNorm

-- Complementary face signs are opposite, verifying Hodge anticommutation
-- in a basis with the normal along one axis. The general step uses covariance.
theorem complementary :
    (axes.all fun k => faces.all fun p => faces.all fun q =>
      if p.1 != q.1 && p.1 != q.2 && p.2 != q.1 && p.2 != q.2 then
        reflectionSign k p + reflectionSign k q == (0 : Int)
      else true) = true := by decide +kernel
#print axioms complementary

-- Center derivative and local flux coefficients. One identity per formal order.
theorem wardCoefficients (d f l flux : Int)
    (eq : flux = 8*f - d - 2*l) :
    flux = -d + 2*(4*f-l) := by omega
#print axioms wardCoefficients

theorem innerOrders :
    (2 : Int) * 4 = 8 ∧ (2 : Int) * (-1) = -2 ∧
    (4 : Int) + 1 - 8 + 4 = 1 ∧ (4 : Int) + 4 - 8 = 0 ∧
    (8 : Int) - 4 = 4 := by decide +kernel
#print axioms innerOrders

theorem errorMargins :
    (8 : Int) - 20 / 2 = -2 ∧ (8 : Int) - 40 / 2 = -12 ∧
    (8 : Int) + 1 - 11 = -2 ∧ (8 : Nat) / 2 = 4 ∧
    (6 : Nat) + 2 = 2*4 := by decide +kernel
#print axioms errorMargins

-- Cleared coefficients of u H_p and u H_q, x = -u f', y = f.
theorem collar (x y : Int) :
   (20*x + 2*y) - (20*x+y) = y ∧
   42*(20*x+y) - 41*(20*x+2*y) = 20*(x-2*y) := by omega
#print axioms collar

theorem critical :
    (2/20 : Rat) - 2/40 = 1/20 ∧ (2/40 : Rat) - 41/20 = -2 ∧
    (2/40 : Rat) - 21/20 = -1 ∧ (2/40 : Rat) - 1/20 = 0 := by
  decide +kernel
#print axioms critical

theorem primitive (f endpoint initial : Int) :
    - ((-endpoint+initial) + f - 2*f) = endpoint - initial + f := by omega
#print axioms primitive

end Trace2518

namespace Trace2518
-- [K_1,J] and [K_1,K_2] in the spatial 1,2 and time basis.
abbrev M3 := Nat → Nat → Int
def product (A B : M3) (i j : Nat) := (([0,1,2] : List Nat).map fun l => A i l * B l j).sum
def comm (A B : M3) (i j : Nat) := product A B i j - product B A i j
def rot (i j : Nat) := kr i 1 * kr j 0 - kr i 0 * kr j 1
def boost (n i j : Nat) := kr i n * kr j 2 + kr i 2 * kr j n
theorem lorentzBrackets :
    (([0,1,2] : List Nat).all fun i => [0,1,2].all fun j =>
       comm (boost 0) rot i j == -boost 1 i j &&
       comm (boost 0) (boost 1) i j == -rot i j) = true := by decide +kernel
#print axioms lorentzBrackets

theorem higherMargins :
    (10 : Int)+1-8+4=7 ∧ (6 : Int)-8+4=2 ∧
    (3 : Rat) - (2-1/16)*(8/5) = -1/10 ∧
    (8 : Rat) - (7-1/16)*(8/5) < -1/10 ∧
    (3 : Rat) - (2-1/16)*32 < -1/10 ∧
    (8 : Rat) - (7-1/16)*32 < -1/10 := by decide +kernel
#print axioms higherMargins

theorem pairs :
    (2/2 : Rat) - 2/4 = 1/2 ∧ (2/4 : Rat) - 5/2 = -2 ∧
    (2/(8/5) : Rat) - 2/32 = 19/16 ∧
    (2/32 : Rat) - 19/16 = -9/8 ∧
    (17/16 : Rat) > 1 ∧ (17/16 : Rat) < 9/8 ∧ (9/8 : Rat) - 1 = 1/8 := by decide +kernel
#print axioms pairs

-- 4 choices of a cross edge and the coefficient of each face in the stress.
theorem singleEdge :
    (axes.all fun k => faces.all fun p =>
       2 * (4 * reflectionSign k p) == 8 * (1 - 2 * (kr p.1 k+kr p.2 k))) = true ∧
    (3/12 : Rat)*8 = 2 ∧ (4 : Nat) * (4 - 1) = 12 := by decide +kernel
#print axioms singleEdge

-- Shape coefficients in pi^2 times the negative double-trace limit.
theorem twoDirections (c h : Int) :
    (c+2*h)+3*c-2*(c+h) = 2*c ∧
    3*(c-2*h) - (c+2*h) = -2*(4*h-c) ∧
    c+2*h - 2*h = c ∧ 3*c-2*(c+h) = c-2*h := by omega
#print axioms twoDirections

theorem positiveGuide :
    (1 : Rat) + 2/4 = 3/2 ∧ ((1 : Rat) - 2/4)/3 = 1/6 ∧
    (9 : Rat)/6 = 3/2 ∧ (4 : Rat) - 2 = 2 ∧
    (6 : Int) - 10 = -4 ∧ (4 : Int) - 10 = -6 ∧ (5 : Int) - 10 = -5 ∧
    (4 : Int) - 6 = -2 := by decide +kernel
#print axioms positiveGuide

end Trace2518

namespace Trace2518
-- Coefficients of the independent integral identity from k^3 E exp(-r E).
theorem angularIntegral (x y : Int) :
    4*x - (3*(x+y) + x) = -3*y ∧ (3 : Int) * (-1) * (-1) = 3 := by omega
#print axioms angularIntegral

theorem endpointSigns (s t m n : Int) :
    2*(s-t) - 2*n + (m+2*n) = m + 2*s - 2*t ∧
    4*n = (4*n-m)+m := by omega
#print axioms endpointSigns

theorem finiteScaleExponents :
    ([2,4,8] : List Nat).Pairwise (· < ·) ∧
    (3 : Rat) - 2*(2-1/16) < -1/2 ∧
    (8 : Rat) - 2*(7-1/16) < -1/2 ∧
    (-2 : Rat)*(1-1/16) < -1/2 ∧
    (-3/2 : Rat)+1 = -1/2 ∧ (4/3 : Rat)-2 < 0 ∧
    (2 : Int) * 2 = 4 ∧ (5 : Int)-2=3 := by decide +kernel
#print axioms finiteScaleExponents

theorem controls :
    (4 : Int)-4=0 ∧ (5 : Int)-4=1 ∧ (5 : Int)-2+2=5 ∧
    (4 : Int)-2+2=4 ∧ (4 : Int)+4-2*5 = -2 ∧
    (5 : Int)+4-2*5 = -1 ∧ (4 : Int)+3-2*4 = -1 ∧
    (3 : Int)-2*4 = -5 ∧ (3 : Int)-2*5 = -7 := by decide +kernel
#print axioms controls
end Trace2518
