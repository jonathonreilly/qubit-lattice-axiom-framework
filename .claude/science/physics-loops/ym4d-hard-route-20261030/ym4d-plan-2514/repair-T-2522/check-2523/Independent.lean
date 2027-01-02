/- Arithmetic only. In the free calculation strip pi^(-5) at rest
and pi^(-4) at points. Work first in the opposite-momentum pair.
Check polynomial identities by interpolation in xi and c. -/
namespace Audit2523
set_option maxRecDepth 4096
set_option maxHeartbeats 1600000

def fact : Nat → Nat | 0 => 1 | (n+1) => (n+1)*fact n

-- Unreduced quotients. Equality checks both denominators and cross products.
-- All divisors used below are positive.
structure Frac where
  a : Int
  b : Int
instance (n : Nat) : OfNat Frac n := ⟨⟨n,1⟩⟩
instance : Neg Frac := ⟨fun x => ⟨-x.a,x.b⟩⟩
instance : Add Frac := ⟨fun x y => ⟨x.a*y.b+x.b*y.a,x.b*y.b⟩⟩
instance : Sub Frac := ⟨fun x y => x + -y⟩
instance : Mul Frac := ⟨fun x y => ⟨x.a*y.a,x.b*y.b⟩⟩
instance : Div Frac := ⟨fun x y => ⟨x.a*y.b,x.b*y.a⟩⟩
def powF (x : Frac) : Nat → Frac | 0 => 1 | (n+1) => x * powF x n
instance : Pow Frac Nat := ⟨powF⟩
instance : BEq Frac := ⟨fun x y => decide (0 < x.b ∧ 0 < y.b ∧ x.a*y.b = x.b*y.a)⟩
infix:50 " ==~ " => fun (x y : Frac) => (x == y) = true

def u : Frac := 1/3
def v : Frac := 1/5
def w : Frac := (u-v)/2
def diff2 := 2*(v-w)
def pair := (2*4:Frac)/(2^6*2^2) * (Frac.mk (fact 4) 1)/2^5
def d (x : Frac) := -2+12*x
def b (x : Frac) := -1+4*x
def spin := pair*diff2
def trace (x : Frac) := pair * (d x)^2
def mix (x : Frac) := pair * (w+2*u*b x+(b x)^2)
def points : List Frac := [-1,1/3,1]
def slopes : List Frac := [1/2,2]

theorem pairMoments :
    w ==~ 1/15 ∧ 2*u ==~ 2/3 ∧ diff2 ==~ 4/15 ∧ pair ==~ 3/128 ∧
    spin ==~ 1/160 ∧ trace 0 ==~ 3/32 ∧ mix 0 ==~ 3/320 ∧
    trace (1/6) ==~ 0 ∧ mix (1/6) ==~ -1/960 ∧ mix (1/12) ==~ 1/640 := by decide
#print axioms pairMoments

theorem pairPolys :
    points.all (fun x =>
      (d x == 1+3*b x) && (d x == -2*(1-6*x)) &&
      (trace x == 3*(1-6*x)^2/32) &&
      (mix x == (120*x^2-40*x+3)/320) &&
      (spin == 2/3*trace x-6*mix x) &&
      slopes.all (fun c => (960*(mix x+c*trace x) == (10+90*c)*(1-6*x)^2-1))) = true :=
  by decide
#print axioms pairPolys

-- Spectral density and point normalization at the time axis
def axis := (2:Frac)*(3*2^2+6^2)/4^2
def bessel := (2:Frac)^5 * (Frac.mk (fact 3) 1)*(Frac.mk (fact 2) 1)
def density := trace 0 / (Frac.mk (fact 4) 1)
theorem densityCheck :
    axis ==~ 6 ∧ 3*2^2+6^2 = 48 ∧ bessel ==~ 384 ∧
    density ==~ 1/256 ∧ 4*bessel*density ==~ axis ∧
    (9:Frac)/(64*(Frac.mk (fact 4) 1)) ==~ 3/512 ∧
    (Frac.mk (fact 4) 1)/2 ==~ 12 ∧ (1:Frac)/2/5 ==~ 1/10 := by decide
#print axioms densityCheck

-- t=1, R^2=1+rho^2, U=1/R^2.  Weight R^(-8).
def norm : Frac := 2*(1/2)*(3/4)/(Frac.mk (fact 3) 1)
def m1 : Frac := (5/2)/4
def m2 : Frac := m1*(7/2)/5
def q1 := 1-m1
def q2 := 1-2*m1+m2
theorem betaValues :
    norm ==~ 1/8 ∧ norm*m1 ==~ 5/64 ∧ norm*m2 ==~ 7/128 ∧
    norm*q1 ==~ 3/64 ∧ norm*q2 ==~ 3/128 ∧ norm/8 ==~ 1/64 ∧
    axis*norm/8 ==~ trace 0 := by decide
#print axioms betaValues

def angular (a : Frac) := 2-4*a*u*q1+a^2*diff2*q2
def conf := norm*angular 2 / 8
def hSpin := norm*4*angular 4
def hMix := norm*(64*w*q2-128*u*(m1-m2)+4-32*m1+64*m2)
theorem angularCheck :
    conf ==~ 3/160 ∧ -conf/6 ==~ -1/320 ∧ conf/3 ==~ spin ∧
    hSpin ==~ 2/5 ∧ hMix ==~ 3/5 ∧ hSpin/64 ==~ spin ∧ hMix/64 ==~ mix 0 ∧
    64*w*q2*norm ==~ 1/10 ∧ 128*u*(m1-m2)*norm ==~ 1 ∧
    (4-32*m1+64*m2)*norm ==~ 3/2 := by decide
#print axioms angularCheck

def avg4 : Frac := (1/2)*(3/2)/(2*3)
def timeFactor := avg4 / (2*2^3)
def flow := timeFactor*(2^9*3)
theorem moments :
    avg4 ==~ 1/8 ∧ timeFactor ==~ 1/128 ∧ 2*timeFactor*axis ==~ trace 0 ∧
    flow ==~ 12 ∧ (1:Frac)/(2*(Frac.mk (fact 4) 1))*2*8 ==~ 1/3 ∧
    (1:Frac)/(2*(Frac.mk (fact 4) 1)) ==~ 1/48 := by decide
#print axioms moments

theorem diagonal :
    (1:Int)-4 = -3 ∧ (2:Frac)/3*3 ==~ 2 ∧ (2:Frac)/3*6-6 ==~ -2 ∧
    (1:Frac)/9*3-2/6 ==~ 0 ∧ (1:Frac)/9*6+2/6 ==~ 1 ∧
    (1:Frac)/9*9 ==~ 1 ∧ (1:Frac)-1/3 ==~ 2/3 := by decide
#print axioms diagonal

def photon := (4:Frac) * (6/5)/64
theorem calibrations :
    photon ==~ 12*spin ∧ photon ==~ 3/40 ∧ 3*photon ==~ 9/40 ∧ 3*photon ==~ 36*spin ∧
    2^2-1 = 3 ∧ 3^2-1 = 8 ∧ (4^2-1)-2*(2*2+1) = 5 ∧ (2^2-1)-1 = 2 ∧
    3*trace 0 ==~ 9/32 ∧ 8*trace 0 ==~ 3/4 ∧ 5*trace 0 ==~ 15/32 ∧ 2*trace 0 ==~ 3/16 ∧
    62*3 = 186 ∧ 186*trace 0 ==~ 279/16 := by decide
#print axioms calibrations

theorem powers :
    ((1:Frac)+2)/(1+8) ==~ 1/3 ∧ 1-2*((1:Frac)/3) ==~ 1/3 ∧ (2:Int) < 3 ∧
    (5:Int) < 3*2 ∧ (4:Frac)+1 ==~ 5 ∧ ((1:Frac)/2)*(-6) ==~ -3 := by decide
#print axioms powers


-- Additional cross-checks for the scope and correction calculations
theorem uvTransfer :
    angular 2 ==~ 6/5 ∧ 4*conf ==~ photon ∧
    -(3*photon)/6 / ((3:Frac)*3/64) ==~ -4/15 ∧
    (1:Frac)/4*4 ==~ 1 ∧ (6:Frac)/2 ==~ 3 ∧ (4:Frac)*3 ==~ 12 ∧
    (2:Frac)*(3-1) ==~ 4 ∧ (4:Int)*(4-2)*6*(6-2) = 192 ∧
    (2:Frac)*(7/4) ==~ 7/2 ∧ (7:Frac)/4-2 ==~ -1/4 ∧
    (2:Frac)*(7/4)+4 ==~ 15/2 ∧ (4:Frac)-2*(7/4) ==~ 1/2 ∧
    (10:Int)-4 = 6 ∧ (10:Int)-3 = 7 ∧ (2:Int)*(3+2) = 10 := by decide
#print axioms uvTransfer

theorem densityWindows :
    (2:Frac)*(1/4)/4 ==~ 1/8 ∧ (1:Frac)/4/4 ==~ 1/16 ∧
    (5:Frac)/2-2 ==~ 1/2 ∧ (4:Frac)-7/2 ==~ 1/2 ∧ (7:Frac)/2-5/2 ==~ 1 ∧
    (6:Frac)/2 ==~ 3 ∧ (6:Frac)/7*(7/2) ==~ 3 ∧
    (2:Frac)*2 ==~ 4 ∧ (5:Frac)/2-3 ==~ -1/2 ∧
    (4:Frac)/3-2 ==~ -2/3 ∧ (1:Frac)/(1-2/3) ==~ 3 := by decide
#print axioms densityWindows

-- The two coefficients of f, B_0 in the collinear combination.
theorem priorMargins :
    1-9*((1:Frac)/3) ==~ -2 ∧ 2+9*((2:Frac)/3) ==~ 2*4 ∧
    (1:Frac)+2/4 ==~ 3/2 ∧ ((1:Frac)-2/4)/3 ==~ 1/6 ∧
    (3:Frac)/2-9/6 ==~ 0 ∧ (2:Frac)/40 ==~ 1/20 ∧ (2:Frac)/20-2/40 ==~ 1/20 ∧
    (1:Frac)-1/2 ==~ 1/2 ∧ (1:Frac)-3/2 ==~ -1/2 ∧
    (2:Frac)*4 ==~ 8 ∧ 3*2^9 = 2*(3*2^8) := by decide
#print axioms priorMargins

-- Check the TT coefficient via the squares of all face weights on the time axis.
def faces : List Int := [0,-1,-1,1,1,0]
theorem maxwellAxis :
    2 * (faces.map (fun q => q*q)).sum = 8 ∧
    2*2 = 4 ∧ 4*2 = 8 ∧ (3:Frac)*(1/3) ==~ 1 ∧
    (3:Frac)/32 / (1/160) ==~ 15 ∧ (3:Frac)/32/9 - (1/160)/6 ==~ 3/320 ∧
    (1:Frac)/160 / 6 ==~ 1/960 ∧ (10:Int)-1 > 0 ∧ (0:Int)-1 < 0 := by decide
#print axioms maxwellAxis

-- Kinetic term by coefficients, for grad(psi)^2, psi grad(psi) grad(Omega)/Omega,
-- psi^2 grad(Omega)^2/Omega^2, psi^2 box(Omega)/Omega.
def scale4 (a : Int) (xs : List Int) := xs.map (fun x => a*x)
def combine (xs ys : List Int) := List.zipWith (fun a b => a+b) xs ys
theorem weylTerms :
    combine [1,0,0,1] (scale4 (-1) [0,2,-1,1]) = [1,-2,1,0] ∧
    combine [1,-1] [-1,1] = [0,0] ∧ (1:Int)-6*0 = 1 ∧
    (1:Frac)-6*(1/6) ==~ 0 ∧ (-1:Int)*2*(-1) = 2 ∧
    (1:Frac)/2 * (1-4) ==~ -3/2 ∧ (2:Frac)*(-1/4) ==~ -1/2 ∧
    (-1:Frac)+4/6 ==~ -1/3 ∧ (1:Frac)+3*(-1) ==~ -2 := by decide
#print axioms weylTerms

-- Constants for the conditional consumer only. No spectral or domain theorem here.
theorem consumer :
    (2:Int)*(4+1) = 10 ∧ 10*2 = 20 ∧ (2:Frac)*(1/2) ==~ 1 ∧
    (3:Frac)+2 ==~ 5 ∧ (3:Frac)+4-1 ==~ 6 ∧
    (1:Frac)-(1/8/(1/2))^2 ==~ 15/16 ∧ (15:Frac)/16-1/4 ==~ 11/16 ∧
    (1:Frac)/16 + 1/16 ==~ 1/8 ∧ (1:Frac)/2*4 ==~ 2 ∧
    (2:Int)+4 = 6 ∧ (6:Int)+4 = 10 ∧
    (1:Frac)/4*(2^2) ==~ 1 ∧ (2:Int) - 3 + 1 = 0 := by decide
#print axioms consumer

-- Bookkeeping predicate with named rounds. The input facts and policy are textual.
def attempts : List (Nat × Bool × Bool) :=
  [(2518,true,false),(2519,false,false),(2522,true,false),(2523,false,false)]
theorem countCheck :
    (attempts.filter (fun r => r.2.1)).map Prod.fst = [2518,2522] ∧
    (attempts.filter (fun r => r.2.1)).length = 2 ∧
    (attempts.any (fun r => r.2.1 && r.2.2)) = false := by decide
#print axioms countCheck

-- Exact arithmetic for the comparison estimates, no continuum import.
theorem constants :
    (fact 4 = 24) ∧ 2*(fact 4) = 48 ∧ (9:Frac)/2*48 ==~ 216 ∧
    (3:Frac)*2^8 ==~ 768 ∧ (3:Frac)*2^9 ==~ 1536 ∧
    (4:Frac)*(4-2) ==~ 8 ∧ (6:Frac)*(6-2) ==~ 24 ∧
    (3:Frac)^2 ==~ 9 ∧ (1:Frac)-4/4 ==~ 0 ∧
    (2:Frac)/3 / 6 ==~ 1/9 ∧
    (4:Frac)^5 ==~ 2^10 ∧ (2:Frac)^10 ==~ 1024 ∧
    (1:Frac)/2-(1/4) ==~ 1/4 ∧ (1:Frac)/4/2 ==~ 1/8 ∧
    ((1:Frac)/2)*((3:Frac)/2)/((2:Frac)*3) ==~ 1/8 := by decide
#print axioms constants

-- Implication used in the free control. The sign fails at every
-- nonnegative cost, since its trace coefficient vanishes.
theorem noPrice {α : Type} [OfNat α 0] [Mul α] [Add α] [LT α]
    (mulZero : ∀ a : α, a*0 = 0) (addZero : ∀ a : α, a+0 = a)
    (k z : α) (hk : k < 0) (hz : z = 0) (c : α) : k+c*z < 0 := by
  rw [hz, mulZero, addZero]
  exact hk
#print axioms noPrice

end Audit2523
