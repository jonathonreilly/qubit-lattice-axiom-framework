/-
Row 2343 finite checks (core Lean 4 only; plain decide, omega or proof terms).
Sites of a 4D torus of side N are encoded as s < N^4 with coordinate
i equal to (s / N^i) % N.  Directions are 0..3; direction 3 is "direction four".
A plaquette label is (s, mu, nu) with mu < nu; its links are
(s, mu), (s + e_mu, nu), (s + e_nu, mu), (s, nu)  (FieldsOnATorus.lean 43-44).
-/
set_option maxRecDepth 200000
set_option maxHeartbeats 0

namespace CoarseLinks

def coord (N s i : Nat) : Nat := (s / N ^ i) % N

/-- site s shifted by +1 in direction i on the side-N torus -/
def shift (N s i : Nat) : Nat :=
  let c := coord N s i
  if c + 1 = N then s - c * N ^ i else s + N ^ i

def pairs : List (Nat × Nat) := [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]

def plaquettes (N : Nat) : List (Nat × Nat × Nat) :=
  (List.range (N ^ 4)).flatMap fun s => pairs.map fun pq => (s, pq.1, pq.2)

def links (N : Nat) (p : Nat × Nat × Nat) : List (Nat × Nat) :=
  [(p.1, p.2.1), (shift N p.1 p.2.1, p.2.2), (shift N p.1 p.2.2, p.2.1), (p.1, p.2.2)]

def contains (N : Nat) (p : Nat × Nat × Nat) (e : Nat × Nat) : Bool :=
  (links N p).contains e

/-- number of plaquettes of the side-N torus containing link e -/
def incid (N : Nat) (e : Nat × Nat) : Nat :=
  ((plaquettes N).filter fun p => contains N p e).length

/-- number containing both e and e' -/
def incid2 (N : Nat) (e e' : Nat × Nat) : Nat :=
  ((plaquettes N).filter fun p => contains N p e && contains N p e').length

/-- number containing e or e' -/
def incidU (N : Nat) (e e' : Nat × Nat) : Nat :=
  ((plaquettes N).filter fun p => contains N p e || contains N p e').length

/-- marked links: direction 3 from sites with all coordinates divisible by b -/
def marked (N b : Nat) : List (Nat × Nat) :=
  ((List.range (N ^ 4)).filter fun s =>
    (List.range 4).all fun i => coord N s i % b = 0).map fun s => (s, 3)

def markedCount (N b : Nat) (p : Nat × Nat × Nat) : Nat :=
  ((marked N b).filter fun e => contains N p e).length

/-! ### Part A: arithmetic -/

/-- the large torus has 16 times as many sites -/
theorem volume_ratio (n : Nat) : (2 * n) ^ 4 = 16 * n ^ 4 := Nat.mul_pow 2 n 4

/-- m = floor(n/4) satisfies the observation-box condition 2m+2 < n and 2m+2 < 2n -/
theorem box_condition (n : Nat) (h : 5 ≤ n) : 2 * (n / 4) + 2 < n ∧ 2 * (n / 4) + 2 < 2 * n := by
  omega

/-- reduction mod 3 from the side-6 torus: every small site has exactly 16 preimages
    (checked for the small site 0 and for the site with coordinates (1,2,0,1)) -/
theorem fibre_sixteen_origin :
    ((List.range (6 ^ 4)).filter fun s =>
      (List.range 4).all fun i => coord 6 s i % 3 == 0).length = 16 := by decide

theorem fibre_sixteen_other :
    ((List.range (6 ^ 4)).filter fun s =>
      coord 6 s 0 % 3 == 1 && coord 6 s 1 % 3 == 2 && coord 6 s 2 % 3 == 0 &&
        coord 6 s 3 % 3 == 1).length = 16 := by decide

/-! ### Part B: depth-zero control on the side-4 torus with b = 2 -/

/-- the direction-four link at the origin lies in exactly 6 plaquettes -/
theorem six_plaquettes : incid 4 (0, 3) = 6 := by decide

/-- the adjacent parallel link (e_0, 3) also lies in 6 -/
theorem six_plaquettes' : incid 4 (1, 3) = 6 := by decide

/-- they share exactly one plaquette -/
theorem one_shared : incid2 4 (0, 3) (1, 3) = 1 := by decide

/-- together they lie in 11 plaquettes -/
theorem eleven_total : incidU 4 (0, 3) (1, 3) = 11 := by decide

/-- (n/b)^4 = 16 marked links for n = 4, b = 2 -/
theorem marked_number : (marked 4 2).length = 16 := by decide

/-- no plaquette contains two marked links -/
theorem marked_separated : (plaquettes 4).all (fun p => markedCount 4 2 p ≤ 1) = true := by decide

/-- exactly 6 * 16 = 96 plaquettes contain a marked link -/
theorem marked_plaquettes :
    ((plaquettes 4).filter fun p => markedCount 4 2 p == 1).length = 96 := by decide

/-- first beta-derivative at zero of the connected log: -(11) - (-(6)) - (-(6)) = 1 -/
theorem connected_slope : (-(11 : Int)) - (-(6 : Int)) - (-(6 : Int)) = 1 := by decide

end CoarseLinks

#print axioms CoarseLinks.volume_ratio
#print axioms CoarseLinks.box_condition
#print axioms CoarseLinks.fibre_sixteen_origin
#print axioms CoarseLinks.fibre_sixteen_other
#print axioms CoarseLinks.six_plaquettes
#print axioms CoarseLinks.six_plaquettes'
#print axioms CoarseLinks.one_shared
#print axioms CoarseLinks.eleven_total
#print axioms CoarseLinks.marked_number
#print axioms CoarseLinks.marked_separated
#print axioms CoarseLinks.marked_plaquettes
#print axioms CoarseLinks.connected_slope
