namespace Row2329

-- At x=b/d the components are n! d^n and that denominator times
-- the degree-n Taylor sum for exp(x).
def expPartial (b d : Nat) : Nat → Nat × Nat
  | 0 => (1, 1)
  | j+1 =>
    let (den, total) := expPartial b d j
    let scale := (j+1)*d
    (scale*den, scale*total + b^(j+1))

-- Test P_n(x) + x^(n+1)/(n+1)! / (1-x/(n+2)) < hi/lo,
-- clearing the positive denominators.
def expBelow (b d n hi lo : Nat) : Bool :=
  let (den, total) := expPartial b d n
  let scale := (n+1)*((n+2)*d - b)
  Nat.blt b ((n+2)*d) &&
    Nat.blt (lo * (scale*total + (n+2)*b^(n+1))) (hi*scale*den)

theorem handConstants :
    (expBelow 1351 1000 16 3863 1000 &&
     Nat.blt (3863^2 - 1000^2) (2*1803*3863) &&
     Nat.blt (749*1803) (1351*1000) &&
     Nat.blt (13*1000^2) (4*1803^2) &&
     Nat.blt (8992*50^2) (49*(2*339)^2) &&
     expBelow 339 50 32 881 1 &&
     Nat.ble (100*8*441) (898*393)) = true := by decide
#print axioms handConstants

theorem traceConstants :
    (expBelow 3 2 16 9 2 &&
     Nat.blt (2*13^4) (12^2*20^2) &&
     Nat.blt (13^2*6) (32^2) &&
     Nat.blt (21^3) (75*5^3) &&
     Nat.blt ((75*4097+1)*3^13) (8^13) &&
     Nat.blt (239^2) (64*4096)) = true := by decide
#print axioms traceConstants

-- Lower bound on a one-particle weight at mr=L=12 and spatial sides 24.
-- For N = sum n_i^2, use 2 cosh w <= b/d, then evaluate 2 cosh(12w)
-- at that upper endpoint by tripling once and doubling twice.
def occupationUnits (normSq : Nat) : Nat :=
  let d := 1764
  let b := 3*d + 121*normSq
  let triple := b^3 - 3*b*d^2
  let sextuple := triple^2 - 2*d^6
  let twelve := sextuple^2 - 2*d^12
  10^12 * d^12 / twelve

-- Sum over one signed coordinate with absolute value <= radius.
def signedSum (f : Nat → Nat) : Nat → Nat
  | 0 => f 0
  | i+1 => signedSum f i + 2 * f (i+1)

def restrictedSum (radius : Nat) : Nat :=
  signedSum (fun i => signedSum (fun j => signedSum
    (fun k => occupationUnits (i^2+j^2+k^2)) radius) radius) radius

theorem traceAtTwelve : Nat.blt (10^12) (4096 * restrictedSum 5) = true := by decide
#print axioms traceAtTwelve
#reduce restrictedSum 5

end Row2329
