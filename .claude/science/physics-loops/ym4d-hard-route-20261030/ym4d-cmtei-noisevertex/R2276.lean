-- FINISH row 2276. Exact finite sums used in cmtei-noisevertex-opus.md (Lean 4 core only).
set_option maxRecDepth 200000

structure P4 where
  a : Int
  b : Int
  c : Int
  d : Int
deriving DecidableEq

def absI (x : Int) : Int := if x < 0 then -x else x

/-- 1024 * C2(x), C2 = (1+P)^2/16 the per-colour covariance of the level-2 noise field
    (values 9/128, 1/64, 1/512, 1/1024 at the stencil classes; zero elsewhere). -/
def C2s (x : P4) : Int :=
  let l1 := absI x.a + absI x.b + absI x.c + absI x.d
  let li := max (max (absI x.a) (absI x.b)) (max (absI x.c) (absI x.d))
  if l1 = 0 then 72
  else if l1 = 1 then 16
  else if l1 = 2 && li = 1 then 2
  else if l1 = 2 && li = 2 then 1
  else 0

def cov (l m : P4 × Nat) : Int :=
  if l.2 = m.2 then C2s ⟨l.1.a - m.1.a, l.1.b - m.1.b, l.1.c - m.1.c, l.1.d - m.1.d⟩ else 0

/-- The 18 terms (sign, link i, link j) of Y_e for e = (0, direction 0):
    the order-g vertex is -(1/2) <a_e, sum sign * a_i x a_j>. -/
def Yterms : List (Int × (P4 × Nat) × (P4 × Nat)) := [
  (-1, (⟨1,0,0,0⟩, 1), (⟨0,1,0,0⟩, 0)),
  (-1, (⟨1,0,0,0⟩, 1), (⟨0,0,0,0⟩, 1)),
  (1, (⟨0,1,0,0⟩, 0), (⟨0,0,0,0⟩, 1)),
  (-1, (⟨0,-1,0,0⟩, 0), (⟨1,-1,0,0⟩, 1)),
  (-1, (⟨0,-1,0,0⟩, 0), (⟨0,-1,0,0⟩, 1)),
  (-1, (⟨1,-1,0,0⟩, 1), (⟨0,-1,0,0⟩, 1)),
  (-1, (⟨1,0,0,0⟩, 2), (⟨0,0,1,0⟩, 0)),
  (-1, (⟨1,0,0,0⟩, 2), (⟨0,0,0,0⟩, 2)),
  (1, (⟨0,0,1,0⟩, 0), (⟨0,0,0,0⟩, 2)),
  (-1, (⟨0,0,-1,0⟩, 0), (⟨1,0,-1,0⟩, 2)),
  (-1, (⟨0,0,-1,0⟩, 0), (⟨0,0,-1,0⟩, 2)),
  (-1, (⟨1,0,-1,0⟩, 2), (⟨0,0,-1,0⟩, 2)),
  (-1, (⟨1,0,0,0⟩, 3), (⟨0,0,0,1⟩, 0)),
  (-1, (⟨1,0,0,0⟩, 3), (⟨0,0,0,0⟩, 3)),
  (1, (⟨0,0,0,1⟩, 0), (⟨0,0,0,0⟩, 3)),
  (-1, (⟨0,0,0,-1⟩, 0), (⟨1,0,0,-1⟩, 3)),
  (-1, (⟨0,0,0,-1⟩, 0), (⟨0,0,0,-1⟩, 3)),
  (-1, (⟨1,0,0,-1⟩, 3), (⟨0,0,0,-1⟩, 3))
]

/-- sum over term pairs of s s' (C_ik C_jl - C_il C_jk), in units 1024^-2. -/
def Qsum : Int :=
  Yterms.foldl (fun acc t1 =>
    Yterms.foldl (fun acc2 t2 =>
      acc2 + t1.1 * t2.1 * (cov t1.2.1 t2.2.1 * cov t1.2.2 t2.2.2 - cov t1.2.1 t2.2.2 * cov t1.2.2 t2.2.1)) acc) 0

-- E|Y^(2)|^2 = 6 * Qsum / 1024^2 = 6*106896/1048576 = 20043/32768
theorem Qsum_val : Qsum = 106896 := by decide
theorem EY2_val : 6 * 106896 * 32768 = 20043 * 1048576 := by decide
-- per-link coefficient ||h_e||^2 = E|Y|^2/64 >= 20043/2097152
theorem hlink : 20043 * 64 = 1282752 ∧ 32768 * 64 = 2097152 := by decide

/-- private finest links of the cell [0,b)^4: link (z,mu) with every plaquette base
    z and z - e_nu (nu /= mu) inside the cell. Count by brute force for small b. -/
def inCell (b : Nat) (z : List Nat) : Bool := z.all (fun t => t < b)
def privCount (b : Nat) : Nat :=
  ((List.range b).foldl (fun acc z0 =>
   (List.range b).foldl (fun acc z1 =>
   (List.range b).foldl (fun acc z2 =>
   (List.range b).foldl (fun acc z3 =>
     (List.range 4).foldl (fun acc mu =>
       let z := [z0, z1, z2, z3]
       let ok := (List.range 4).all (fun nu => nu == mu || decide (z.getD nu 0 ≥ 1))
       if ok then acc + 1 else acc) acc) acc) acc) acc) 0)
theorem priv3 : privCount 3 = 4 * 3 * 2^3 := by decide
theorem priv4 : privCount 4 = 4 * 4 * 3^3 := by decide

-- fourth-chaos norm of |xi|^4 in R^3: ||d^4 p||^2 / 4! with d^4 p = 8 (dd + dd + dd), sum = 3 d^2 + 6 d
theorem chaos4 : 64 * (3 * 3^2 + 6 * 3) = 24 * 120 := by decide
-- pure one-link quartic coefficient: 6 plaquettes * (1/96) * (1/4)^4 = 1/4096
theorem quartic_coeff : 6 * 4096 = 96 * 256 := by decide

#print axioms Qsum_val
#print axioms EY2_val
#print axioms hlink
#print axioms priv3
#print axioms priv4
#print axioms chaos4
#print axioms quartic_coeff
