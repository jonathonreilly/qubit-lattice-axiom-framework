import Init

/- Finite arithmetic used in Lemma 6.1. The analytic argument in the report
   identifies these rationals with the truncated Bessel coefficients. -/
namespace CarbonCheckA

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def weight (j : Nat) : Rat :=
  (fact (2*j+2) : Rat) / (fact j * fact (j+1)^2 * fact (j+2) : Nat)

def ratio (j : Nat) : Rat :=
  ((2*j+3 : Nat) : Rat) / (2*(j+2)*(j+3)^2*(j+4) : Nat)

def terms (f : Nat → Rat) : Rat :=
  ((List.range 6).map f).foldl (· + ·) 0

def coeff (m : Nat) : Rat :=
  terms fun j => terms fun k =>
    if j+k == m then ratio j * weight j * weight k * ((j : Rat) + 2 - (k : Rat)) else 0

def truncM (t : Rat) : Rat :=
  terms (fun j => ratio j * weight j * (t/4)^j) /
    terms (fun j => weight j * (t/4)^j)

def leaf (b : Rat) : Rat :=
  25*b^4/24 * (5*truncM (26*b^2) + 6*truncM (21*b^2) + truncM (16*b^2))

def endpointDomain : Prop :=
  let b : Rat := 53/100
  let D := leaf b
  let Ds := b^2 * (b + 3/4)^2 / 96
  let E := b^2 * 3*D / (4*(1-3*D))
  0 < D ∧ 4*D < 1 ∧ 4*D+E ≤ 1/16 ∧ Ds+E ≤ 1/16 ∧
    (1 + 7/90*(D+E))/(1-D/4-E) ≤ 100/99

theorem positiveCoefficients : ((List.range 11).all (fun m => decide (0 < coeff m))) = true := by
  decide +kernel

theorem endpointDomainChecked : endpointDomain := by
  unfold endpointDomain
  decide +kernel

#print axioms positiveCoefficients
#print axioms endpointDomainChecked
end CarbonCheckA
