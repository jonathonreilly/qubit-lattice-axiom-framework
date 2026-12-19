import Init

/-! Rational coefficients and polynomial identities for the cubic pressure step.
The limiting estimates for Wilson integrals and the scalar determinant are hand proofs. -/
namespace CubicPressure
open Lean.Grind

section Algebra
variable {R : Type} [CommRing R]

/-- Values are supplied in the order N, LN, qN, qLN. -/
def step (Q small next big nextBig : R) : R :=
  Q * (next - small) - (nextBig - big)

theorem bulkAndLog (Q V scale f b c x y z r s t u : R) :
    step Q (f*V + b*x + c + r) (f*scale*V + b*(x+y) + c + s)
      (f*Q*V + b*(x+z) + c + t) (f*Q*scale*V + b*(x+z+y) + c + u) =
      (Q-1)*b*y + step Q r s t u := by
  unfold step
  grind

theorem inversePower (Q invQ invScale invV : R) :
    step Q invV (invScale*invV) (invQ*invV) (invScale*invQ*invV) =
      -(Q-invQ)*(1-invScale)*invV := by
  unfold step
  grind

theorem abelianWilson (Q V scale invQ invV invScale : R) :
    step Q (3*(V-2+invV)) (3*(scale*V-2+invScale*invV))
      (3*(Q*V-2+invQ*invV)) (3*(Q*scale*V-2+invScale*invQ*invV)) =
      -3*(Q-invQ)*(1-invScale)*invV := by
  unfold step
  grind

theorem radialTrace (d : R) :
    3*d*(d-2)*d - 6*(d-2)*d*(d+2) = -3*(d-2)*d*(d+4) := by grind

/-- Clear (d+2) in the harmonic theta sum. The factor theta^(d-2) is common. -/
theorem thetaFourthMoment (d theta m2 m4 : R) :
    (d+2)*d*theta*m4 - 3*(d*theta*m4 + d*(d-1)*m2^2) =
      d*(d-1)*(theta*m4 - 3*m2^2) := by grind
end Algebra

section Signs
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
  [Std.LawfulOrderLT R] [OrderedRing R]

theorem signedLog (Q b logL : R) (hq : 1 < Q) (hb : 0 < b) (hl : 0 < logL) :
    -(Q-1)*b*logL < 0 := by
  have hq' : 0 < Q-1 := by grind
  have hp := OrderedRing.mul_pos (OrderedRing.mul_pos hq' hb) hl
  grind

theorem signedLattice (Q u v a : R) (hu : u < Q) (hv : v < 1) (ha : 0 < a) :
    -(Q-u)*(1-v)*a < 0 := by
  have h₁ : 0 < Q-u := by grind
  have h₂ : 0 < 1-v := by grind
  have hp := OrderedRing.mul_pos (OrderedRing.mul_pos h₁ h₂) ha
  grind

theorem positiveTheta (theta m2 m4 : R)
    (hm : 0 < m2) (h4 : m2 ≤ m4) (ht : 3*m2 < theta) :
    0 < theta*m4 - 3*m2^2 := by
  have ht' : 0 ≤ theta := by grind
  have hpos := OrderedRing.mul_pos (show 0 < theta-3*m2 by grind) hm
  have hnonneg := OrderedRing.mul_nonneg ht' (show 0 ≤ m4-m2 by grind)
  grind

theorem uniformMargin (Q h a b : R) (hq : 0 ≤ Q) (hh : 0 < h)
    (hs : 4*a ≤ -3*h) (hb : -10*h ≤ 4*b) (hg : 10 < 3*Q) :
    Q*a-b < 0 := by
  have hp := OrderedRing.mul_nonneg hq (show 0 ≤ -3*h-4*a by grind)
  have hgap := OrderedRing.mul_pos (show 0 < 3*Q-10 by grind) hh
  grind
end Signs

theorem replications (q : Nat) (hq : 1 < q) : 1 < q^4 ∧ 1 < q^5 :=
  ⟨Nat.one_lt_pow (by decide) hq, Nat.one_lt_pow (by decide) hq⟩

theorem couplingCoefficient :
    (-9-2 : Rat) / 8 = -(3/2)*(11/12) ∧
    4*(-(11/8 : Rat)) = -(11/2) := by grind

theorem gaussianSlopes :
    (6-3*2 : Rat) = 0 ∧ (2-2 : Rat) = 0 ∧
    (45/4 - (9/2)*2 : Rat) = 9/4 ∧ (3-3/4 : Rat) = 9/4 := by grind

theorem cubeResidues :
    (4*(3+2*(-9))/(4*6) : Rat) = -5/2 ∧
    ((3-(-5/2))/2 : Rat) = 11/4 ∧ ((-9-(-5/2))/2 : Rat) = -13/4 := by grind

theorem threeProbes (u v w : Rat) :
    (-5/2)*u + (11/4)*(w-2*u) - (13/4)*(v-w) = -8*u+6*w-(13/4)*v := by grind

theorem fourthGaussian :
    (6*3/(24*4) : Rat) = 3/16 := by grind

theorem heatConstants :
    (2*4*6*8/(12*4) : Rat) = 8 ∧ (3*5*7*9/(12*8) : Rat) = 315/32 ∧
    (16 : Rat) < 1+3+9/2+27/6+81/24 ∧
    (2*(1/16)*(1+1/16)/(1-1/16)^3 : Rat) = 544/3375 ∧
    (544/3375 : Rat) < 1/3 := by grind

theorem vacuumExpansion {R : Type} [CommRing R] (dim g s a2 b2 mixed : R) :
    (-4*g*s+b2-a2)*(4*(dim-1)*g+s)+4*g*a2-mixed-4*g*b2 =
      -16*(dim-1)*g^2*s+4*(dim-2)*g*(b2-a2)-4*g*s^2+s*(b2-a2)-mixed := by grind

theorem vacuumLogCount :
    (-(3/4)*(6*4-8) : Rat) = -12 ∧ (-12+3-2 : Rat) = -11 := by grind

private structure Jet where
  first : Rat
  second : Rat
  third : Rat
  fourth : Rat

/-- Product modulo degree five, for series with constant coefficient zero. -/
private def product (x y : Jet) : Jet :=
  ⟨0, x.first*y.first, x.first*y.second+x.second*y.first,
   x.first*y.third+x.second*y.second+x.third*y.first⟩

private def logFourth (x : Jet) : Rat :=
  let x₂ := product x x
  let x₃ := product x₂ x
  x.fourth-x₂.fourth/2+x₃.fourth/3-(product x₃ x).fourth/4

theorem halfPowerLog (p b c : Rat) :
    logFourth ⟨p,b,0,c⟩ = c-b^2/2+p^2*b-p^4/4 := by
  unfold logFourth product
  grind

theorem fiveMoments :
    (2*5*(5-4)/(5-8) : Rat) = -10/3 ∧
    ((15*(-10/3)+2*15)/8 : Rat) = -5/2 ∧ (-5/2-15 : Rat) = -35/2 ∧
    ((-5/2+2*(-35/2))/7 : Rat) = -75/14 ∧
    ((-5/2+75/14)/2 : Rat) = 10/7 ∧ ((-35/2+75/14)/2 : Rat) = -85/14 := by grind

theorem fiveProbes (u v w : Rat) :
    (-75/14)*u + (10/7)*(w-2*u) - (85/14)*(v-w) = (-115*u+105*w-85*v)/14 := by grind

/-- All 15 nonconstant modes of the two-site cube have p_i = 0 or pi. -/
private def flatRatios (active : Nat) : List Rat :=
  (List.range 15).map fun i =>
    let mask := i+1
    let count := fun k => (List.range k).countP (fun j => mask.testBit j)
    ((active : Rat) - 2*(count active : Rat)) / (4*(count 4 : Rat))

private def flatQuartic (active : Nat) : Rat :=
  let z := flatRatios active
  let w₂ := (active : Rat)/8 - 2*z.sum
  (active : Rat)/64 + (z.map (fun v => v*v)).sum + w₂*w₂/2

theorem twoSiteFlat : flatQuartic 1 = 367/768 ∧ flatQuartic 2 = 619/576 := by
  decide +kernel

theorem oneSiteHaar :
    (3/128 : Rat)*(-5/2)+(1/64)*(11/4) = -1/64 ∧
    (3/128 : Rat)*(-75/14)+(1/64)*(10/7) = -185/1792 := by grind


/-- A one-axis eigenvalue a+b√3 with its multiplicity. -/
private structure Mode where
  base : Int
  radical : Int
  copies : Nat

private def binomial : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _+1 => 0
  | n+1, k+1 => binomial n k + binomial n (k+1)

/-- Product of algebraic norms of all nonzero sums of five axis eigenvalues.
Group identical choices before multiplying. A zero eigenvalue is omitted. -/
private def normProduct (modes : List Mode) (remaining : Nat) (a b : Int) : Nat :=
  match modes with
  | [] => if remaining != 0 || (a == 0 && b == 0) then 1 else (a*a-3*b*b).toNat
  | m :: ms => (List.range (remaining+1)).foldl (fun acc count =>
      let suffix := normProduct ms (remaining-count)
        (a+(count : Int)*m.base) (b+(count : Int)*m.radical)
      acc * suffix^(binomial remaining count * m.copies^count)) 1

private def norm3 := normProduct [⟨0,0,1⟩, ⟨3,0,2⟩] 5 0 0
private def norm6 := normProduct [⟨0,0,1⟩, ⟨1,0,2⟩, ⟨3,0,2⟩, ⟨4,0,1⟩] 5 0 0
private def norm12 := normProduct
  [⟨0,0,1⟩, ⟨2,-1,2⟩, ⟨1,0,2⟩, ⟨2,0,2⟩, ⟨3,0,2⟩, ⟨2,1,2⟩, ⟨4,0,1⟩] 5 0 0

set_option maxRecDepth 10000 in
set_option maxHeartbeats 6000000 in
theorem finiteFiveSign : 2^155 * norm3^32 * norm12 < norm6^33 := by decide +kernel

theorem quarticVacuum (g h : Rat) :
    -15*g^2/8 + (54*g^2+12*h^2)/16 - 36*g*h/8 - 3*h^2/4 =
    3*(g^2-3*g*h)/2 := by grind

#print axioms bulkAndLog
#print axioms inversePower
#print axioms abelianWilson
#print axioms radialTrace
#print axioms thetaFourthMoment
#print axioms signedLog
#print axioms signedLattice
#print axioms positiveTheta
#print axioms uniformMargin
#print axioms replications
#print axioms couplingCoefficient
#print axioms gaussianSlopes
#print axioms cubeResidues
#print axioms threeProbes
#print axioms fourthGaussian
#print axioms heatConstants
#print axioms vacuumExpansion
#print axioms vacuumLogCount
#print axioms halfPowerLog
#print axioms fiveMoments
#print axioms fiveProbes
#print axioms twoSiteFlat
#print axioms oneSiteHaar
#print axioms finiteFiveSign
#print axioms quarticVacuum
end CubicPressure
