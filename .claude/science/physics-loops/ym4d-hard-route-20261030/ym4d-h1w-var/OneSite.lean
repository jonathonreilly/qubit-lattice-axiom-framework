import Init

-- This file asks the kernel to check two strict integer inequalities.
-- They enclose the degree 24 Haar polynomial integrals with the stated
-- error allowance at beta = 2. The derivation from the Wilson integral,
-- the angular projection formula and the Taylor bound are hand arguments.

namespace OneSite

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

def fac : Nat → Nat
  | 0 => 1
  | k + 1 => (k + 1) * fac k

-- oddProduct k is 1 * 3 * ... * (2*k-1), including the empty product.
def oddProduct : Nat → Nat
  | 0 => 1
  | k + 1 => (2*k + 1) * oddProduct k

def degree : Nat := 24
def x : Nat := 4
def largest : Nat := 2 * degree + 1 + (degree + 1) / 2
def radialScale : Nat := fac degree * 2^largest * fac (largest + 1)
def angularScale : Nat := oddProduct (2 * degree + 1)

def radial (p : Nat) (s : Nat) : Int :=
  let total : Nat := (List.range (degree + 1)).foldl (fun (acc : Nat) (u : Nat) =>
    if (u + s) % 2 = 0 then
      let v : Nat := (u + s) / 2
      let order : Nat := p + v
      acc + x^u * (fac degree / fac u) * oddProduct (p+1) * oddProduct v
        * 2^(largest - order) * (fac (largest + 1) / fac (order + 1))
    else acc) 0
  Int.ofNat total

def angular (j : Nat) (k : Nat) : Int :=
  if k < j then 0 else
    let binomial : Nat := fac (2*j) / (fac j * fac j)
    let mag : Nat := x^k * 2^(k-j) * binomial * (fac k / fac (k-j))
      * (angularScale / oddProduct (k+j+1))
    if (k+j) % 2 = 0 then Int.ofNat mag else -(Int.ofNat mag)

def mode (r : Array Int) (f : Array Int) (j : Nat) : Int × Int :=
  let indices : List Nat := (List.range (degree+1-j)).map (fun (i : Nat) => i+j)
  let ang : Array Int := ((List.range (degree+1)).map (fun (k : Nat) => angular j k)).toArray
  indices.foldl (fun (outer : Int × Int) (k : Nat) =>
    indices.foldl (fun (middle : Int × Int) (ell : Nat) =>
      let pair : Int := Int.ofNat (4*j+1) * ang[k]! * ang[ell]! * r[k+ell]!
      indices.foldl (fun (inner : Int × Int) (m : Nat) =>
        let common : Int := pair * ang[m]! * r[ell+m]!
        (inner.1 + common*r[k+m]!, inner.2 + common*f[k+m]!)) middle) outer)
    (0, 0)

def totals : Int × Int :=
  let r : Array Int :=
    ((List.range (2*degree+2)).map (fun (p : Nat) => radial p 0)).toArray
  let f : Array Int := ((List.range (2*degree+1)).map (fun (p : Nat) =>
    6*r[p]! - 12*radial p 1 + 8*r[p+1]!)).toArray
  (List.range (degree+1)).foldl (fun (acc : Int × Int) (j : Nat) =>
    let m : Int × Int := mode r f j
    (acc.1 + m.1, acc.2 + m.2)) (0, 0)

def errorNum : Nat := 7 * 3^(3*x) * x^(degree+1)
def errorDen : Nat := fac (degree+1)
def scale : Nat := (angularScale * radialScale)^3

def checks : Bool :=
  let sums : Int × Int := totals
  let z : Int := sums.1
  let u : Int := sums.2
  let d : Int := Int.ofNat errorDen
  let e : Int := Int.ofNat (errorNum*scale)
  decide (100*x^(degree+1) ≤ errorDen) &&
    decide (e < z*d) &&
    decide ((40*26+3)*e < (40*u+3*z)*d) &&
    decide ((50*26+3)*e < -(50*u+3*z)*d)

theorem oneSiteBetaTwoArithmetic : checks = true := by decide

#print axioms oneSiteBetaTwoArithmetic

end OneSite
