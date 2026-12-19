import Init

set_option autoImplicit false
set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace BridgeCheck

-- Lean 4.36.0, Init only. The replay driver appends closed theorems.
-- Each geometric theorem recomputes one all-bridge count from actual
-- simple half-walks, on opposite sides of a specified time index.
-- The arithmetic theorem in the last shard checks the renewal inversion,
-- the entrywise signs after grouping by axis, and the rational comparisons.
-- Correctness of the midpoint interpretation and symmetry is proved on paper.

def axis (v : Nat) : Nat := v % 4
def group (v : Nat) : Nat :=
  if axis v = 0 then 0 else if axis v = 3 then 2 else 1

def digit (s i : Nat) : Nat := (s >>> (5*i)) % 32
def height (v : Nat) : Nat := 2 * digit (v/4) 0 + (if axis v = 0 then 1 else 0)

def rep (t : Nat) : Nat :=
  4 * ((List.range 4).foldl (fun (s i : Nat) =>
    s + ((14 + (((t / 4) >>> i) % 2)) <<< (5*i))) 0) + t % 4

-- The eight- or nine-step halves stay in the interior of the base-32 box.
def steps (v : Nat) : List Nat :=
  let i := axis v
  let s := v/4
  let e := s + (1 <<< (5*i))
  let u := (digit s 0 + digit s 1 + digit s 2 + digit s 3) % 2
  let j := i ^^^ (if u = 0 then 1 else 2)
  let k := i ^^^ (if u = 0 then 2 else 1)
  let h := 1 <<< (5*(i ^^^ 3))
  [4*s+j, 4*(s-(1 <<< (5*j)))+j, 4*e+k, 4*(e-(1 <<< (5*k)))+k,
   4*(s-h)+i, 4*(s+h)+i]

-- Immutable sparse dictionary of bit masks. Leading binary 1 terminates a key.
inductive Masks where
  | empty
  | node (entry : Nat) (even odd : Masks)

def getter (fuel key : Nat) (m : Masks) : Nat :=
  match fuel, m with
  | 0, _ => 0
  | _, .empty => 0
  | f+1, .node e a b =>
    if key <= 1 then e else getter f (key/2) (if key%2=0 then a else b)

def insert (fuel key bit : Nat) (m : Masks) : Masks :=
  match fuel with
  | 0 => m
  | f+1 =>
    let (e,a,b) := match m with
      | .empty => (0, Masks.empty, Masks.empty)
      | .node v l r => (v,l,r)
    if key <= 1 then .node (e ||| bit) a b
    else if key%2=0 then .node e (insert f (key/2) bit a) b
    else .node e a (insert f (key/2) bit b)

def get (m : Masks) (k : Nat) : Nat := getter 32 (k+1) m
def mark (m : Masks) (k bit : Nat) : Masks := insert 32 (k+1) bit m

structure Packet where
  size : Nat := 0
  sites : Masks := .empty
  ends : Masks := .empty
  lows : Masks := .empty
  highs : Masks := .empty

-- The past contains the midpoint only at its tail. It is omitted from the
-- cross-intersection test, but self-avoidance includes it on each half.
def addRight (v lo hi : Nat) (walk : List Nat) (p : Packet) : Packet :=
  if height v != hi then p else
  let bit := 1 <<< p.size
  { size := p.size+1,
    sites := walk.foldl (fun (m : Masks) (u : Nat) => mark m u bit) p.sites,
    ends := mark p.ends (group v) bit,
    lows := mark p.lows lo bit, highs := mark p.highs hi bit }

def makeRight (mid : Nat) (remaining : Nat) (forced : List Nat)
    (v lo hi : Nat) (walk : List Nat) (p : Packet) : Packet :=
  match remaining with
  | 0 => addRight v lo hi walk p
  | n+1 =>
    let opts := steps v
    let use := match forced with
      | [] => opts
      | i :: _ => (opts.drop i).take 1
    use.foldl (fun (q : Packet) (w : Nat) =>
      if w == mid || walk.contains w then q else
        makeRight mid n forced.tail w (min lo (height w)) (max hi (height w)) (w::walk) q) p
termination_by structural remaining

structure Ready where
  sites : Masks
  lows : Masks
  highs : Masks
  ends : List Nat
  swar : List (Nat × Nat)
  modulus : Nat

-- After the SWAR additions each lane is one count in base 2^32.
-- Its digit sum is below 2^32-1, so one remainder is the popcount.
def prepare (p : Packet) : Ready :=
  let heights := List.range 64
  let below := heights.foldl (fun (acc : Masks × Nat) (h : Nat) =>
    let k := 63-h
    (mark acc.1 k acc.2, acc.2 ||| get p.lows k)) (Masks.empty, 0)
  let above := heights.foldl (fun (acc : Masks × Nat) (h : Nat) =>
    let k := 63-h
    let a := acc.2 ||| get p.highs k
    (mark acc.1 k a, a)) (Masks.empty, 0)
  let ones := (1 <<< (32*((p.size+31)/32))) - 1
  let masks := [1,2,4,8,16].map (fun (s : Nat) =>
    (s,(ones/((1 <<< (2*s))-1))*((1 <<< s)-1)))
  ⟨p.sites,below.1,above.1,([0,1,2] : List Nat).map (get p.ends),masks,(1 <<< 32)-1⟩

def onesCount (p : Ready) (x : Nat) : Nat :=
  if x=0 then 0 else
  let t := p.swar.foldl (fun (a : Nat) (sm : Nat × Nat) =>
    (a &&& sm.2) + ((a >>> sm.1) &&& sm.2)) x
  t % p.modulus

def join (p : Ready) (v hi blocked : Nat) : Nat :=
  let allowed := get p.lows (height v) &&& get p.highs hi
  let keep := allowed ^^^ (allowed &&& blocked)
  if keep=0 then 0 else
  let entries := p.ends.foldr (fun (m acc : Nat) =>
    onesCount p (keep &&& m) + (acc <<< 56)) 0
  entries <<< (168*group v)

-- 'lo' is the lowest height before the next left step. Its endpoint must
-- be strictly lower than every earlier left vertex, including the midpoint.
def makeLeft (p : Ready) (mid remaining v lo hi blocked : Nat) (walk : List Nat) : Nat :=
  match remaining with
  | 0 => 0
  | n+1 =>
    (steps v).foldl (fun (a w : Nat) =>
      if w == mid || walk.contains w then a else
      let h := height w
      let b := blocked ||| get p.sites w
      if n=0 then
        if h<lo then a+join p w hi b else a
      else a+makeLeft p mid n w (min h lo) (max h hi) b (w::walk)) 0
termination_by structural remaining

-- One right-prefix packet. The output packs the nine start/end class
-- counts in base 2^56, with the end class changing fastest.
def part (n t : Nat) (moves : List Nat) : Nat :=
  let mid := rep t
  let h := height mid
  if n=1 then
    (steps mid).foldl (fun (a w : Nat) =>
      if height w > h then a+(1 <<< (56*(3*group mid+group w))) else a) 0
  else
    let p := makeRight mid ((n+1)/2) moves mid h h [] {}
    if p.size=0 then 0 else makeLeft (prepare p) mid (n/2) mid h h 0 []


def prefixes (n : Nat) : List (List Nat) :=
  let k := (n+1)/2
  let digits := List.range 6
  if k<=4 then [[]] else if k<=6 then digits.map (fun (f : Nat) => [f])
  else digits.flatMap (fun (f : Nat) => digits.map (fun (g : Nat) => [f,g]))

def subtotal (n t : Nat) : Nat :=
  (prefixes n).foldl (fun (a : Nat) (s : List Nat) => a+part n t s) 0

def reps : List Nat := [0,1,4,6,9,11,14,15]
def packed (n : Nat) : Nat := reps.foldl (fun (a t : Nat) => a + subtotal n t) 0

def code (v : Nat) : Nat :=
  4*((List.range 4).foldl (fun (a i : Nat) => a+((digit (v/4) i % 2) <<< i)) 0) + axis v

def selected (t : Nat) : Bool :=
  let i := axis t
  let j : List Nat := [0,2,3,1]
  let c := (List.range 4).foldl (fun (a k : Nat) =>
    if (((t/4) >>> k) % 2)=0 then a else a ^^^ j[i ^^^ k]!) i
  decide (c<2)

-- Length one is a strict ascent. A length-two irreducible is a strict
-- ascent followed by a level step. Closure on these edges already suffices.
def shortTargets (t : Nat) : List Nat :=
  let v := rep t
  ((steps v).filter (fun (w : Nat) => decide (height w > height v))).flatMap
    (fun (w : Nat) => code w :: (((steps w).filter
      (fun (u : Nat) => decide (height u = height w))).map code))

def expand (arcs : List (Nat × Nat)) (s : Nat) : Nat :=
  arcs.foldl (fun (a : Nat) (e : Nat × Nat) =>
    if (s >>> e.1) % 2 = 1 then a ||| e.2 else a) s

def connected : Bool :=
  let types := (List.range 64).filter selected
  let mask := types.foldl (fun (s t : Nat) => s ||| (1 <<< t)) 0
  let arcs := types.map (fun (t : Nat) =>
    (t,(shortTargets t).foldl (fun (s u : Nat) => s ||| (1 <<< u)) 0))
  types.length == 32 && types.all (fun (t : Nat) =>
    ((List.range 4).foldl (fun (s _i : Nat) => expand arcs s) (1 <<< t)) == mask)

-- B_n starts per fixed vertex of the given class. There are four midpoint
-- types per representative. The start classes have 8, 16 and 8 members.
abbrev Mat := List Nat
def matrix (p : Nat) : Mat :=
  (List.range 9).map (fun (i : Nat) =>
    (((p >>> (56*i)) % (1 <<< 56)) / (if i/3=1 then 4 else 2)))
def zero : Mat := List.replicate 9 0
def entry (m : Mat) (i j : Nat) : Nat := m[3*i+j]!
def mulEntry (a b : Mat) (i j : Nat) : Nat :=
  (List.range 3).foldl (fun (s k : Nat) => s + entry a i k * entry b k j) 0

-- Index zero in each list is the unused zero matrix. At stage n append
-- B_n minus the sum of first-piece products L_j B_(n-j).
def renewal (bs : List Mat) : List Mat :=
  (List.range (bs.length-1)).foldl (fun (ls : List Mat) (k : Nat) =>
    let n := k+1
    let next := (List.range 9).map (fun (p : Nat) =>
      let sub := (List.range k).foldl (fun (s j : Nat) =>
        s + mulEntry ls[j+1]! bs[n-(j+1)]! (p/3) (p%3)) 0
      (bs[n]!)[p]! - sub)
    ls ++ [next]) [zero]

def strictTest (ps : List Nat) (top num den : Nat) (v : List Nat) (greater : Bool) : Bool :=
  let ls := renewal (zero :: ps.map matrix)
  (List.range 3).all (fun (i : Nat) =>
    let lhs := (List.range top).foldl (fun (s k : Nat) =>
      let n := k+1
      let row := (List.range 3).foldl (fun (r j : Nat) =>
        r + entry ls[n]! i j * v[j]!) 0
      s + row * num^n * den^(top-n)) 0
    let rhs := v[i]! * den^top
    if greater then decide (lhs>rhs) else decide (lhs<rhs))

theorem shortConnectivity : connected = true := by decide
theorem positiveCouplingMargins :
    (5586000 : Nat)*100000 > 24866761*22461 ∧
    (100000 : Nat)*100000 > 445216*22461 ∧
    (100000 : Nat)*10000 < 44522*22461 ∧
    (496 : Nat)*100000*10000 > 10693*22461*2065 := by decide

end BridgeCheck
