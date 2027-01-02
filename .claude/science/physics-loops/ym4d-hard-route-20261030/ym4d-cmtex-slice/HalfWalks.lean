import Init
/- Row 2446, cross-check by two half walks in the actual period-eight graph.
   A vertex of the spatial cube is x+8y+64z. A spatial link is encoded as
   3*base + axis, with positive orientation. A directed G-edge is
   a D site, an incoming spoke based there and an outgoing spoke, both
   specified pointing away from D. Signs are encoded 0 for + and 1 for -.
   At D=(1,0,0) take the y+ spoke followed by the z+ spoke.
   Only the enumerated finite comparison is checked, not the proof of
   what the enumeration represents. -/
set_option maxRecDepth 100000
set_option maxHeartbeats 10000000
def step (p i s : Nat) :=
  let v := 8^i
  let t := (p/v)%8
  p - t*v + ((t + if s == 0 then 1 else 7)%8)*v
def lnk (p i s : Nat) := 3*(if s == 0 then p else step p i s)+i
def mark (p i a j b : Nat) :=
  (1 <<< lnk (step p i a) j b : Nat) ^^^ (1 <<< lnk (step p j b) i a)
def other (p i : Nat) :=
  let j := (i+1)%3
  if (p / 8^i)%2 == (p / 8^j)%2 then j else (i+2)%3
structure Endpt where
  edge : Nat
  pred : Nat
  mask : Nat

def half : Nat → Nat → Nat → Nat → Nat → Nat → Nat → List Endpt
  | 0, p,i,a,j,b,h => [⟨lnk p j b,lnk p i a,h⟩]
  | n+1,p,i,a,j,b,h =>
    let q := step p j b
    let k := other q j
    half n p j b i (1-a) (h ^^^ mark p j b i (1-a)) ++
    half n q j (1-b) k 0 (h ^^^ mark q j (1-b) k 0) ++
    half n q j (1-b) k 1 (h ^^^ mark q j (1-b) k 1)

def join (check : Bool) (r : List Endpt) (a : Endpt) : Nat :=
  (r.filter (fun b => a.edge == b.edge && a.pred != b.pred &&
     (!check || a.mask == b.mask))).length

def count (m : Nat) (check : Bool) : Nat :=
  let forward := half (m/2-1) 1 1 0 2 0 (mark 1 1 0 2 0)
  let backward := half (m/2) 1 2 0 1 0 0
  (forward.map (join check backward)).sum

theorem four : count 4 false = 1 ∧ count 4 true = 0 := by decide +kernel
#print axioms four
theorem six : count 6 false = 2 ∧ count 6 true = 2 := by decide +kernel
#print axioms six
theorem eight : count 8 true = 1 := by decide +kernel
#print axioms eight
theorem ten : count 10 true ≤ 30 := by decide +kernel
#print axioms ten
theorem valuesEight : count 8 false = 25 := by decide +kernel
#print axioms valuesEight
theorem valuesTen : count 10 false = 130 ∧ count 10 true = 10 := by decide +kernel
#print axioms valuesTen

/- Open paths. The initial link is a spoke with no incoming restriction.
   x,y,z are axes 0,1,2. The three cases are flat, bent and skew. -/
def start (n p i a h : Nat) : List Endpt :=
  let j := other p i
  let q := step p i a
  let k := other q i
  half (n-1) p i a j 0 (h ^^^ mark p i a j 0) ++
  half (n-1) p i a j 1 (h ^^^ mark p i a j 1) ++
  half (n-1) q i (1-a) k 0 (h ^^^ mark q i (1-a) k 0) ++
  half (n-1) q i (1-a) k 1 (h ^^^ mark q i (1-a) k 1)

def path (typ n : Nat) (check : Bool) : Nat :=
  let u := mark 1 1 0 2 0
  let b := mark 65 2 1 0 1
  let f := mark 1 2 0 1 1
  let a := mark 9 0 1 1 1
  let left := if typ == 2 then start (n/2) 9 0 1 (a ^^^ u ^^^ b)
              else start (n/2) 1 1 0 (u ^^^ (if typ == 0 then f else b))
  let right := if typ == 0 then start (n-n/2) 1 1 1 0
               else start (n-n/2) 65 0 1 0
  (left.map (join check right)).sum

theorem flatPath :
    path 0 2 false = 2 ∧ path 0 2 true = 1 ∧
    path 0 4 false = 0 ∧ path 0 4 true = 0 ∧
    path 0 6 false = 22 ∧ path 0 6 true = 5 ∧
    path 0 8 false = 104 ∧ path 0 8 true = 14 := by decide +kernel
#print axioms flatPath

theorem bentPath :
    path 1 2 false = 1 ∧ path 1 2 true = 1 ∧
    path 1 4 false = 3 ∧ path 1 4 true = 1 ∧
    path 1 6 false = 15 ∧ path 1 6 true = 2 ∧
    path 1 8 false = 106 ∧ path 1 8 true = 19 := by decide +kernel
#print axioms bentPath

theorem skewPath :
    path 2 3 false = 2 ∧ path 2 3 true = 2 ∧
    path 2 5 false = 6 ∧ path 2 5 true = 0 ∧
    path 2 7 false = 36 ∧ path 2 7 true = 6 ∧
    path 2 9 false = 272 ∧ path 2 9 true = 38 := by decide +kernel
#print axioms skewPath
