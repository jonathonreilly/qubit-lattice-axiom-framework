/-
  Row 2432 (cmtew-crux-carbon): Standalone Lean 4.36.0 kernel verification
  of exact finite combinatorial, Lie-algebraic, and rational-arithmetic lemmas
  used in Theorems 1, 2, and 3.
  Rules: core Lean only, no sorry, no native_decide; #print axioms after every theorem.
-/
set_option autoImplicit false
set_option maxRecDepth 30000

namespace R2432

/-! ### 1. Exact 4D Hypercubic Cell Counts for Theorem 1 -/

def rangeList : Nat → List Nat
  | 0 => []
  | n + 1 => rangeList n ++ [n]

structure Point4 where
  x0 : Nat
  x1 : Nat
  x2 : Nat
  x3 : Nat
  deriving DecidableEq

def coordAt (p : Point4) (mu : Nat) : Nat :=
  match mu with
  | 0 => p.x0
  | 1 => p.x1
  | 2 => p.x2
  | _ => p.x3

def stepPoint (p : Point4) (mu : Nat) : Point4 :=
  match mu with
  | 0 => { p with x0 := p.x0 + 1 }
  | 1 => { p with x1 := p.x1 + 1 }
  | 2 => { p with x2 := p.x2 + 1 }
  | _ => { p with x3 := p.x3 + 1 }

def isInteriorVertex (S : Nat) (p : Point4) : Bool :=
  (0 < p.x0 && p.x0 < S) &&
  (0 < p.x1 && p.x1 < S) &&
  (0 < p.x2 && p.x2 < S) &&
  (0 < p.x3 && p.x3 < S)

structure Link4 where
  base : Point4
  mu : Nat
  deriving DecidableEq

def isInteriorLink (S : Nat) (e : Link4) : Bool :=
  isInteriorVertex S e.base || isInteriorVertex S (stepPoint e.base e.mu)

structure Plaq4 where
  base : Point4
  mu : Nat
  nu : Nat
  deriving DecidableEq

def plaqEdges (q : Plaq4) : List Link4 :=
  [ { base := q.base, mu := q.mu },
    { base := stepPoint q.base q.mu, mu := q.nu },
    { base := stepPoint q.base q.nu, mu := q.mu },
    { base := q.base, mu := q.nu } ]

def isInteriorPlaq (S : Nat) (q : Plaq4) : Bool :=
  (plaqEdges q).any (isInteriorLink S)

def foldPoints4 {α : Type} (S : Nat) (init : α) (f : Point4 → α → α) : α :=
  let r := rangeList (S + 1)
  r.foldr (fun a acc0 =>
    r.foldr (fun b acc1 =>
      r.foldr (fun c acc2 =>
        r.foldr (fun d acc3 => f { x0 := a, x1 := b, x2 := c, x3 := d } acc3) acc2) acc1) acc0) init

def countLinks4 (S : Nat) (pred : Link4 → Bool) : Nat :=
  let dirs := [0, 1, 2, 3]
  foldPoints4 S 0 (fun p acc =>
    dirs.foldr (fun mu acc2 =>
      if coordAt p mu < S then
        let e : Link4 := { base := p, mu := mu }
        if pred e then acc2 + 1 else acc2
      else acc2) acc)

def countPlaqs4 (S : Nat) (pred : Plaq4 → Bool) : Nat :=
  let pairs := [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
  foldPoints4 S 0 (fun p acc =>
    pairs.foldr (fun mn acc2 =>
      if coordAt p mn.1 < S && coordAt p mn.2 < S then
        let q : Plaq4 := { base := p, mu := mn.1, nu := mn.2 }
        if pred q then acc2 + 1 else acc2
      else acc2) acc)

theorem cell4d_S2_counts :
    countLinks4 2 (fun _ => true) = 216 ∧
    countLinks4 2 (isInteriorLink 2) = 8 ∧
    countLinks4 2 (fun e => !(isInteriorLink 2 e)) = 208 ∧
    countPlaqs4 2 (fun _ => true) = 216 ∧
    countPlaqs4 2 (isInteriorPlaq 2) = 24 ∧
    countPlaqs4 2 (fun q => isInteriorPlaq 2 q && q.mu == 0 && q.nu == 1) = 4 := by
  decide

#print axioms cell4d_S2_counts

theorem cell4d_S3_int12_count :
    countPlaqs4 3 (fun q => isInteriorPlaq 3 q && q.mu == 0 && q.nu == 1) = 36 := by
  decide

#print axioms cell4d_S3_int12_count

/-! ### 1b. Exact Interior Plaquette Incidence for Small-b Expansion on {0,1,2}^4 -/

def interiorLinksS2 : List Link4 :=
  let dirs := [0, 1, 2, 3]
  foldPoints4 2 [] (fun p acc =>
    dirs.foldr (fun mu acc2 =>
      if coordAt p mu < 2 then
        let e : Link4 := { base := p, mu := mu }
        if isInteriorLink 2 e then e :: acc2 else acc2
      else acc2) acc)

def interiorPlaqsS2 : List Plaq4 :=
  let pairs := [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
  foldPoints4 2 [] (fun p acc =>
    pairs.foldr (fun mn acc2 =>
      if coordAt p mn.1 < 2 && coordAt p mn.2 < 2 then
        let q : Plaq4 := { base := p, mu := mn.1, nu := mn.2 }
        if isInteriorPlaq 2 q then q :: acc2 else acc2
      else acc2) acc)

/-- 8-bit mask of which of the 8 interior links of {0,1,2}^4 belong to plaquette q. -/
def intLinkMask (ls : List Link4) (q : Plaq4) : Nat :=
  let es := plaqEdges q
  (rangeList ls.length).foldr (fun idx acc =>
    match ls.drop idx with
    | e :: _ => if es.any (fun x => x == e) then acc + (2 ^ idx) else acc
    | [] => acc) 0

def allDistinctNat : List Nat → Bool
  | [] => true
  | x :: xs => !(xs.any (fun y => x == y)) && allDistinctNat xs

def countZeroXorTriples : List (Nat × Plaq4) → Nat
  | [] => 0
  | (m1, _) :: rest =>
    let here :=
      let rec go2 : List (Nat × Plaq4) → Nat
        | [] => 0
        | (m2, _) :: rest2 =>
          let c3 := rest2.foldr (fun (m3, _) acc =>
            if Nat.xor m1 (Nat.xor m2 m3) == 0 then acc + 1 else acc) 0
          c3 + go2 rest2
      go2 rest
    here + countZeroXorTriples rest

def countActiveZeroXorTriples : List (Nat × Plaq4) → Nat
  | [] => 0
  | (m1, q1) :: rest =>
    let here :=
      let rec go2 : List (Nat × Plaq4) → Nat
        | [] => 0
        | (m2, q2) :: rest2 =>
          let c3 := rest2.foldr (fun (m3, q3) acc =>
            if Nat.xor m1 (Nat.xor m2 m3) == 0 then
              let has01 := (q1.mu == 0 && q1.nu == 1) ||
                           (q2.mu == 0 && q2.nu == 1) ||
                           (q3.mu == 0 && q3.nu == 1)
              if has01 then acc + 1 else acc
            else acc) 0
          c3 + go2 rest2
      go2 rest
    here + countActiveZeroXorTriples rest

/-- On {0,1,2}^4:
    (1) all 24 interior plaquettes have pairwise distinct interior-link masks (so O(b^2) has no cross terms);
    (2) out of C(24, 3) = 2024 triples of interior plaquettes, exactly 32 have XOR = 0 (closed corners),
        and exactly 16 of those 32 contain an active (0,1)-plaquette! -/
theorem small_b_4d_incidence :
    let ls := interiorLinksS2
    let qs := interiorPlaqsS2
    let masked := qs.map (fun q => (intLinkMask ls q, q))
    allDistinctNat (masked.map Prod.fst) = true ∧
    countZeroXorTriples masked = 32 ∧
    countActiveZeroXorTriples masked = 16 := by
  decide

#print axioms small_b_4d_incidence

/-! ### 2. Exact Integer SO(3, Z) Savvidy-Zeeman Zero-Covariant-Curl Check at phi = pi/2 on {0,1,2}^4 -/

structure Vec3Z where
  x : Int
  y : Int
  z : Int
  deriving DecidableEq

def add3 (a b : Vec3Z) : Vec3Z :=
  { x := a.x + b.x, y := a.y + b.y, z := a.z + b.z }

def neg3 (a : Vec3Z) : Vec3Z :=
  { x := -a.x, y := -a.y, z := -a.z }

def rotZQuarter (k : Int) (v : Vec3Z) : Vec3Z :=
  let r := k.emod 4
  if r == 0 then v
  else if r == 1 then { x := -v.y, y := v.x, z := v.z }
  else if r == 2 then { x := -v.x, y := -v.y, z := v.z }
  else { x := v.y, y := -v.x, z := v.z }

def uStarQuarter (e : Link4) : Int :=
  if e.mu == 1 then Int.ofNat e.base.x0 else 0

def bTildeQuarter (e : Link4) : Vec3Z :=
  if e.mu == 0 then
    let k : Int := - (Int.ofNat (e.base.x0 + 1)) * (Int.ofNat e.base.x1)
    rotZQuarter k { x := 1, y := 0, z := 0 }
  else if e.mu == 1 then
    let k : Int := Int.ofNat e.base.x0
    rotZQuarter k { x := 0, y := -1, z := 0 }
  else
    { x := 0, y := 0, z := 0 }

def covCurlQuarter (q : Plaq4) : Vec3Z :=
  let e1 : Link4 := { base := q.base, mu := q.mu }
  let e2 : Link4 := { base := stepPoint q.base q.mu, mu := q.nu }
  let e3 : Link4 := { base := stepPoint q.base q.nu, mu := q.mu }
  let e4 : Link4 := { base := q.base, mu := q.nu }
  let k1 := uStarQuarter e1
  let k2 := uStarQuarter e2
  let k3 := uStarQuarter e3
  let k4 := uStarQuarter e4
  let a1 := bTildeQuarter e1
  let a2 := rotZQuarter k1 (bTildeQuarter e2)
  let a3 := neg3 (rotZQuarter (k1 + k2 - k3) (bTildeQuarter e3))
  let a4 := neg3 (rotZQuarter (k1 + k2 - k3 - k4) (bTildeQuarter e4))
  add3 (add3 a1 a2) (add3 a3 a4)

theorem savvidy_zeeman_zero_cov_curl_all_216 :
    countPlaqs4 2 (fun q => !(covCurlQuarter q == { x := 0, y := 0, z := 0 })) = 0 := by
  decide

#print axioms savvidy_zeeman_zero_cov_curl_all_216

/-! ### 3. Exact Rational Arithmetic for Theorem 2 Constant ((21 + 5*sqrt(3)) / 4 < 9) -/

theorem theorem2_constant_bound :
    25 * 3 < (9 * 9 : Nat) ∧ 21 + 9 < 4 * (9 : Nat) := by
  decide

#print axioms theorem2_constant_bound

/-! ### 4. Exact 64-Twist Pfaffian Diagonal Selection Across All 4 Time Frames (Theorem 3) -/

def bitAt (x b : Nat) : Nat := (x / (2 ^ b)) % 2

def pfSignBits (h : List Nat) : Int :=
  match h with
  | [h0, h1, h2, h3, h4, h5] =>
    let p := ((h0 * h5) + (h1 * h4) + (h2 * h3)) % 2
    if p == 1 then -1 else 1
  | _ => 1

def planeIndex (a b : Nat) : Nat :=
  let lo := if a < b then a else b
  let hi := if a < b then b else a
  if lo == 0 && hi == 1 then 0
  else if lo == 0 && hi == 2 then 1
  else if lo == 0 && hi == 3 then 2
  else if lo == 1 && hi == 2 then 3
  else if lo == 1 && hi == 3 then 4
  else 5

def spatialAxes (muT : Nat) : List Nat :=
  ([0, 1, 2, 3]).filter (fun a => !(a == muT))

def nthNat (xs : List Nat) (i : Nat) : Nat :=
  match xs, i with
  | x :: _, 0 => x
  | _ :: rest, n + 1 => nthNat rest n
  | [], _ => 0

def buildTwist6 (muT eMask mMask : Nat) : List Nat :=
  let sp := spatialAxes muT
  let s0 := nthNat sp 0
  let s1 := nthNat sp 1
  let s2 := nthNat sp 2
  let e0p := planeIndex muT s0
  let e1p := planeIndex muT s1
  let e2p := planeIndex muT s2
  let m0p := planeIndex s1 s2
  let m1p := planeIndex s0 s2
  let m2p := planeIndex s0 s1
  ([0, 1, 2, 3, 4, 5]).map (fun idx =>
    if idx == e0p then bitAt eMask 0
    else if idx == e1p then bitAt eMask 1
    else if idx == e2p then bitAt eMask 2
    else if idx == m0p then bitAt mMask 0
    else if idx == m1p then bitAt mMask 1
    else if idx == m2p then bitAt mMask 2
    else 0)

def charDotSign (qMask eMask : Nat) : Int :=
  let d := ((bitAt qMask 0 * bitAt eMask 0) +
            (bitAt qMask 1 * bitAt eMask 1) +
            (bitAt qMask 2 * bitAt eMask 2)) % 2
  if d == 1 then -1 else 1

def pfProjectorWeight (muT mMask qMask : Nat) : Int :=
  (rangeList 8).foldr (fun eMask acc =>
    let h := buildTwist6 muT eMask mMask
    pfSignBits h * charDotSign qMask eMask + acc) 0

def checkAllFramesPfaffian : Bool :=
  ([0, 1, 2, 3]).all (fun muT =>
    (rangeList 8).all (fun mMask =>
      (rangeList 8).all (fun qMask =>
        pfProjectorWeight muT mMask qMask == (if qMask == mMask then (8 : Int) else 0))))

theorem pfaffian_64_all_frames : checkAllFramesPfaffian = true := by
  decide

#print axioms pfaffian_64_all_frames

/-! ### 5. Exact Rational Propagation & Purity Threshold Inequalities for Theorem 3 -/

theorem theorem3_threshold_arith :
    70 * 1 < (100 : Nat) ∧
    511 * 343 < 3 * (1000000 : Nat) ∧
    1481 * 625 > 457 * (2000 : Nat) := by
  decide

#print axioms theorem3_threshold_arith

end R2432
