import Init

set_option autoImplicit false
set_option maxRecDepth 12000
set_option maxHeartbeats 4000000

namespace PlaquetteCycleBounds

-- Finite arithmetic and combinatorial replay for FINISH row 2110 (agy Q14, Carbon).
-- Intended trusted base: Lean 4.36.0 kernel and Init only, using decide +kernel.
-- Uses ordinary kernel decide only. All binder types are explicitly annotated.
--
-- Exact statements checked by the kernel:
--   1. torus4IncidenceAndPrivateLinks: exhaustive check over all 1536 geometric
--      plaquettes of T_4^4 = (Z/4Z)^4 confirming that every exterior plaquette
--      shares 0 or 1 link with the marked plaquette p_0, that each of the 4 edges
--      of p_0 has exactly 5 exterior plaquettes, and that 20 mutually distinct
--      exterior links act as private sign controls for those 20 exterior plaquettes.
--   2. encloseHalf: outward-rounded integer interval arithmetic (scale 10^14,
--      GL4 Bessel continued-fraction depth 11, spin truncation k <= 7 with
--      certified remainder +-10^-13) proving
--        139726 / 10^6 < K_{sq,4}(1/2) < 139727 / 10^6.
--   3. encloseFourFifths: proving
--        779180 / 10^6 < K_{sq,4}(4/5) < 779181 / 10^6.
--   4. encloseOne: proving
--        1621438 / 10^6 < K_{sq,4}(1) < 1621439 / 10^6.
--   5. belowCritical and aboveCritical: proving
--        K_{sq,4}(861043 / 10^6) < 1  and  K_{sq,4}(861044 / 10^6) > 1.
--   6. handMarginsAndControls: cleared-denominator natural-number comparisons
--      for the elementary hand bounds at beta = 1/2, 4/5, 1, the full-group
--      SU(2) Stieltjes bound < 2/5 at beta = 1/2, and the 4D U(1) and 5D SU(2)
--      selectivity controls.
--
-- The continuous SU(2)^4 Peter-Weyl polar convolution derivation, the GL4 Bessel
-- recurrence inequalities, the spin-tail bound |rem| <= 10^-13 for beta <= 1,
-- and the Stieltjes partial-fraction argument are hand proofs in the note.

-- ============================================================================
-- Part 1: Exhaustive T_4^4 plaquette incidence and 20 private exterior links
-- ============================================================================

private def stepSite (x0 : Nat) (x1 : Nat) (x2 : Nat) (x3 : Nat) (d : Nat) :
    Nat × Nat × Nat × Nat :=
  match d with
  | 0 => ((x0 + 1) % 4, x1, x2, x3)
  | 1 => (x0, (x1 + 1) % 4, x2, x3)
  | 2 => (x0, x1, (x2 + 1) % 4, x3)
  | _ => (x0, x1, x2, (x3 + 1) % 4)

-- Encode link ((x0, x1, x2, x3), dir) on T_4^4 as a unique Nat in 0..1023.
private def linkId (x0 : Nat) (x1 : Nat) (x2 : Nat) (x3 : Nat) (d : Nat) : Nat :=
  (((x0 * 4 + x1) * 4 + x2) * 4 + x3) * 4 + d

private def plaqLinks (x0 : Nat) (x1 : Nat) (x2 : Nat) (x3 : Nat) (i : Nat) (j : Nat) :
    List Nat :=
  let (y0, y1, y2, y3) := stepSite x0 x1 x2 x3 i
  let (z0, z1, z2, z3) := stepSite x0 x1 x2 x3 j
  [linkId x0 x1 x2 x3 i,
   linkId y0 y1 y2 y3 j,
   linkId z0 z1 z2 z3 i,
   linkId x0 x1 x2 x3 j]

private def p0Links : List Nat := plaqLinks 0 0 0 0 0 1

private def memNat (x : Nat) (xs : List Nat) : Bool :=
  xs.any (fun (y : Nat) => x == y)

private def sharedCount (ls : List Nat) : Nat :=
  ls.foldl (fun (acc : Nat) (e : Nat) => if memNat e p0Links then acc + 1 else acc) (0 : Nat)

private def allExteriorPlaqs : List (List Nat) :=
  let coords : List Nat := [0, 1, 2, 3]
  let planes : List (Nat × Nat) := [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
  let emptyPlaqs : List (List Nat) := []
  coords.foldl (fun (a0 : List (List Nat)) (x0 : Nat) =>
    coords.foldl (fun (a1 : List (List Nat)) (x1 : Nat) =>
      coords.foldl (fun (a2 : List (List Nat)) (x2 : Nat) =>
        coords.foldl (fun (a3 : List (List Nat)) (x3 : Nat) =>
          planes.foldl (fun (a4 : List (List Nat)) (ij : Nat × Nat) =>
            if x0 == 0 && x1 == 0 && x2 == 0 && x3 == 0 && ij.1 == 0 && ij.2 == 1 then
              a4
            else
              plaqLinks x0 x1 x2 x3 ij.1 ij.2 :: a4
          ) a3
        ) a2
      ) a1
    ) a0
  ) emptyPlaqs

private def checkTorus4Plaquette : Bool :=
  let ext : List (List Nat) := allExteriorPlaqs
  let countOk : Bool := ext.length == 1535
  let incidenceOk : Bool := ext.all (fun (ls : List Nat) =>
    let c : Nat := sharedCount ls
    c == 0 || c == 1)
  let adj : List (List Nat) := ext.filter (fun (ls : List Nat) => sharedCount ls == 1)
  let twentyAdjOk : Bool := adj.length == 20
  let perEdgeOk : Bool := p0Links.all (fun (e : Nat) =>
    (adj.filter (fun (ls : List Nat) => memNat e ls)).length == 5)
  -- Each adjacent exterior plaquette has a unique link appearing in no other adjacent plaquette.
  let privateLinksOk : Bool := adj.all (fun (ls : List Nat) =>
    ls.any (fun (b : Nat) =>
      (memNat b p0Links == false) &&
      (adj.filter (fun (other : List Nat) => memNat b other)).length == 1))
  countOk && incidenceOk && twentyAdjOk && perEdgeOk && privateLinksOk

theorem torus4IncidenceAndPrivateLinks : checkTorus4Plaquette = true := by
  decide +kernel

-- ============================================================================
-- Part 2: Outward-rounded fixed-denominator (M = 10^14) interval arithmetic
-- ============================================================================

private def scaleNat : Nat := 100000000000000
private def scaleInt : Int := Int.ofNat 100000000000000

private structure Fraction where
  num : Nat
  den : Nat

private structure FracInterval where
  lo : Fraction
  hi : Fraction

private structure Iv where
  lo : Int
  hi : Int

private def zeroIv : Iv := ⟨(0 : Int), (0 : Int)⟩

private def floorDivPos (x : Int) (d : Nat) : Int :=
  if (0 : Int) <= x then
    Int.ofNat (x.toNat / d)
  else
    let a : Nat := (-x).toNat
    Int.neg (Int.ofNat ((a + d - 1) / d))

private def ceilDivPos (x : Int) (d : Nat) : Int :=
  - (floorDivPos (-x) d)

private def minInt (a : Int) (b : Int) : Int := if a <= b then a else b
private def maxInt (a : Int) (b : Int) : Int := if a <= b then b else a

private def ivConst (c : Int) : Iv := ⟨c * scaleInt, c * scaleInt⟩

private def addIv (a : Iv) (b : Iv) : Iv := ⟨a.lo + b.lo, a.hi + b.hi⟩

private def subIv (a : Iv) (b : Iv) : Iv := ⟨a.lo - b.hi, a.hi - b.lo⟩

private def scaleIntIv (c : Int) (a : Iv) : Iv :=
  if (0 : Int) <= c then ⟨c * a.lo, c * a.hi⟩ else ⟨c * a.hi, c * a.lo⟩

private def mulIv (a : Iv) (b : Iv) : Iv :=
  let p1 : Int := a.lo * b.lo
  let p2 : Int := a.lo * b.hi
  let p3 : Int := a.hi * b.lo
  let p4 : Int := a.hi * b.hi
  let loProd : Int := minInt (minInt p1 p2) (minInt p3 p4)
  let hiProd : Int := maxInt (maxInt p1 p2) (maxInt p3 p4)
  ⟨floorDivPos loProd scaleNat, ceilDivPos hiProd scaleNat⟩

private def divPosIv (a : Iv) (b : Iv) : Iv :=
  let bLo : Nat := b.lo.toNat
  let bHi : Nat := b.hi.toNat
  let loDen : Nat := if (0 : Int) <= a.lo then bHi else bLo
  let hiDen : Nat := if (0 : Int) <= a.hi then bLo else bHi
  ⟨floorDivPos (scaleInt * a.lo) loDen, ceilDivPos (scaleInt * a.hi) hiDen⟩

private def absIv (a : Iv) : Iv :=
  if (0 : Int) <= a.lo then a
  else if a.hi <= (0 : Int) then ⟨-a.hi, -a.lo⟩
  else ⟨(0 : Int), maxInt (-a.lo) a.hi⟩

-- GL4 continued fraction for q_j(p/d) = I_{j+1}(p/d) / I_j(p/d)
private def nextRatio (p : Nat) (d : Nat) (j : Nat) (r : Fraction) : Fraction :=
  ⟨p * r.den, 2 * (j + 1) * d * r.den + p * r.num⟩

private def ratioBoundsFrac (p : Nat) (d : Nat) (depth : Nat) (j : Nat) : FracInterval :=
  match depth with
  | 0 => ⟨⟨0, 1⟩, ⟨p, 2 * (j + 1) * d⟩⟩
  | k + 1 =>
    let inner : FracInterval := ratioBoundsFrac p d k (j + 1)
    ⟨nextRatio p d j inner.hi, nextRatio p d j inner.lo⟩

private def stepRatioIv (p : Nat) (d : Nat) (j : Nat) (depth : Nat) : Iv :=
  if p == 0 then zeroIv
  else
    let fi : FracInterval := ratioBoundsFrac p d depth j
    let loNat : Nat := (fi.lo.num * scaleNat) / fi.lo.den
    let hiNat : Nat := (fi.hi.num * scaleNat + fi.hi.den - 1) / fi.hi.den
    ⟨Int.ofNat loNat, Int.ofNat hiNat⟩

private def rTableLoop (p : Nat) (d : Nat) (j : Nat) (rem : Nat) (depth : Nat) (cur : Iv) :
    List Iv :=
  match rem with
  | 0 => []
  | k + 1 =>
    let nxt : Iv := mulIv cur (stepRatioIv p d j depth)
    nxt :: rTableLoop p d (j + 1) k depth nxt

private def rTableIv (p : Nat) (d : Nat) (kMax : Nat) (depth : Nat) : List Iv :=
  let oneIv : Iv := ivConst (1 : Int)
  oneIv :: rTableLoop p d 1 kMax depth oneIv

private def getIv (xs : List Iv) (idx : Nat) : Iv :=
  match xs, idx with
  | [], _ => zeroIv
  | x :: _, 0 => x
  | _ :: rest, n + 1 => getIv rest n

private def getInt (xs : List Int) (idx : Nat) : Int :=
  match xs, idx with
  | [], _ => (0 : Int)
  | x :: _, 0 => x
  | _ :: rest, n + 1 => getInt rest n

private def getRow (rows : List (List Int)) (idx : Nat) : List Int :=
  match rows, idx with
  | [], _ => []
  | r :: _, 0 => r
  | _ :: rest, n + 1 => getRow rest n

-- All 15 sorted quadruples (q1 <= q2 <= q3 <= q4) in {0, 1, 2} with permutation counts (sum = 81).
private def sortedQuads : List (Nat × Nat × Nat × Nat × Nat) :=
  [(0, 0, 0, 0, 1), (0, 0, 0, 1, 4), (0, 0, 0, 2, 4),
   (0, 0, 1, 1, 6), (0, 0, 1, 2, 12), (0, 0, 2, 2, 6),
   (0, 1, 1, 1, 4), (0, 1, 1, 2, 12), (0, 1, 2, 2, 12),
   (0, 2, 2, 2, 4), (1, 1, 1, 1, 1), (1, 1, 1, 2, 4),
   (1, 1, 2, 2, 6), (1, 2, 2, 2, 4), (2, 2, 2, 2, 1)]

private def sort2 (a : Nat) (b : Nat) : Nat × Nat :=
  if a <= b then (a, b) else (b, a)

private def sort4 (a : Nat) (b : Nat) (c : Nat) (d : Nat) : Nat × Nat × Nat × Nat :=
  let (a1, b1) := sort2 a b
  let (c1, d1) := sort2 c d
  let (a2, c2) := sort2 a1 c1
  let (b2, d2) := sort2 b1 d1
  let (b3, c3) := sort2 b2 c2
  (a2, b3, c3, d2)

private def quadIndex (m1 : Nat) (m2 : Nat) (m3 : Nat) (m4 : Nat) : Nat :=
  let (a, b, c, d) := sort4 m1 m2 m3 m4
  match a, b, c, d with
  | 0, 0, 0, 0 => 0
  | 0, 0, 0, 1 => 1
  | 0, 0, 0, 2 => 2
  | 0, 0, 1, 1 => 3
  | 0, 0, 1, 2 => 4
  | 0, 0, 2, 2 => 5
  | 0, 1, 1, 1 => 6
  | 0, 1, 1, 2 => 7
  | 0, 1, 2, 2 => 8
  | 0, 2, 2, 2 => 9
  | 1, 1, 1, 1 => 10
  | 1, 1, 1, 2 => 11
  | 1, 1, 2, 2 => 12
  | 1, 2, 2, 2 => 13
  | _, _, _, _ => 14

private def getListIv (xss : List (List Iv)) (idx : Nat) : List Iv :=
  match xss, idx with
  | [], _ => []
  | x :: _, 0 => x
  | _ :: rest, n + 1 => getListIv rest n

private def evalQuadSign (rB : List Iv) (mags : List (List Iv))
    (m1 : Nat) (m2 : Nat) (m3 : Nat) (m4 : Nat) (eps : Int) : Iv :=
  let t1 : List Iv := getListIv mags m1
  let t2 : List Iv := getListIv mags m2
  let t3 : List Iv := getListIv mags m3
  let t4 : List Iv := getListIv mags m4
  let ks : List Nat := [1, 2, 3, 4, 5, 6, 7]
  let initPair : Iv × Iv := (getIv rB 1, ivConst (1 : Int))
  let (num, den) := ks.foldl (fun (nd : Iv × Iv) (k : Nat) =>
    let signK : Int := if k % 2 == 1 then eps else (1 : Int)
    let pr : Iv := mulIv (mulIv (getIv t1 k) (getIv t2 k)) (mulIv (getIv t3 k) (getIv t4 k))
    let inner : Iv := addIv (scaleIntIv (Int.ofNat k) (getIv rB (k - 1)))
                            (scaleIntIv (Int.ofNat (k + 2)) (getIv rB (k + 1)))
    let scaled : Iv := scaleIntIv (Int.ofNat (k + 1) * signK) inner
    let cNum : Iv := ⟨floorDivPos scaled.lo 2, ceilDivPos scaled.hi 2⟩
    let cDen : Iv := scaleIntIv (Int.ofNat ((k + 1) * (k + 1)) * signK) (getIv rB k)
    (addIv nd.1 (mulIv cNum pr), addIv nd.2 (mulIv cDen pr))
  ) initPair
  let tailIv : Iv := ⟨-(Int.ofNat 10), Int.ofNat 10⟩
  divPosIv (addIv num tailIv) (addIv den tailIv)

private def wEven : List (List Int) := [[20, 10, 2], [-4, 2, 2], [4, -6, 2]]
private def wOdd  : List (List Int) := [[4, 6, 2], [-4, -2, 2], [20, -10, 2]]
private def cEven : List Int := [1, 10, 5]
private def cOdd  : List Int := [5, 10, 1]

private def norm3d4 (vals : List Iv) (wMat : List (List Int)) (cVec : List Int)
    (skipZero : Bool) : Iv :=
  let idx3 : List Nat := [0, 1, 2]
  sortedQuads.foldl (fun (tot : Iv) (quad : Nat × Nat × Nat × Nat × Nat) =>
    let q1 : Nat := quad.1
    let q2 : Nat := quad.2.1
    let q3 : Nat := quad.2.2.1
    let q4 : Nat := quad.2.2.2.1
    let perms : Int := Int.ofNat quad.2.2.2.2
    if skipZero && q1 == 0 && q2 == 0 && q3 == 0 && q4 == 0 then
      tot
    else
      let r1 : List Int := getRow wMat q1
      let r2 : List Int := getRow wMat q2
      let r3 : List Int := getRow wMat q3
      let r4 : List Int := getRow wMat q4
      let acc : Iv := idx3.foldl (fun (a1 : Iv) (m1 : Nat) =>
        let w1 : Int := getInt r1 m1
        idx3.foldl (fun (a2 : Iv) (m2 : Nat) =>
          let w12 : Int := w1 * getInt r2 m2
          idx3.foldl (fun (a3 : Iv) (m3 : Nat) =>
            let w123 : Int := w12 * getInt r3 m3
            idx3.foldl (fun (a4 : Iv) (m4 : Nat) =>
              let w1234 : Int := w123 * getInt r4 m4
              let v : Iv := getIv vals (quadIndex m1 m2 m3 m4)
              addIv a4 (scaleIntIv w1234 v)
            ) a3
          ) a2
        ) a1
      ) zeroIv
      let coeff : Iv := ⟨floorDivPos acc.lo 1048576, ceilDivPos acc.hi 1048576⟩
      let mult : Int := perms * getInt cVec q1 * getInt cVec q2 * getInt cVec q3 * getInt cVec q4
      addIv tot (scaleIntIv mult (absIv coeff))
  ) zeroIv

private def encloseK (p : Nat) (d : Nat) : Iv :=
  let rB  : List Iv := rTableIv p d 8 11
  let r1B : List Iv := rTableIv p d 7 11
  let r3B : List Iv := rTableIv (3 * p) d 7 11
  let r5B : List Iv := rTableIv (5 * p) d 7 11
  let mags : List (List Iv) := [r1B, r3B, r5B]
  let fEvenVals : List Iv := sortedQuads.map (fun (quad : Nat × Nat × Nat × Nat × Nat) =>
    let m1 : Nat := quad.1
    let m2 : Nat := quad.2.1
    let m3 : Nat := quad.2.2.1
    let m4 : Nat := quad.2.2.2.1
    let vp : Iv := evalQuadSign rB mags m1 m2 m3 m4 (1 : Int)
    let vn : Iv := evalQuadSign rB mags m1 m2 m3 m4 (-(1 : Int))
    let s : Iv := addIv vp vn
    ⟨floorDivPos s.lo 2, ceilDivPos s.hi 2⟩)
  let fOddVals : List Iv := sortedQuads.map (fun (quad : Nat × Nat × Nat × Nat × Nat) =>
    let m1 : Nat := quad.1
    let m2 : Nat := quad.2.1
    let m3 : Nat := quad.2.2.1
    let m4 : Nat := quad.2.2.2.1
    let vp : Iv := evalQuadSign rB mags m1 m2 m3 m4 (1 : Int)
    let vn : Iv := evalQuadSign rB mags m1 m2 m3 m4 (-(1 : Int))
    let s : Iv := subIv vp vn
    ⟨floorDivPos s.lo 2, ceilDivPos s.hi 2⟩)
  addIv (norm3d4 fEvenVals wEven cEven true) (norm3d4 fOddVals wOdd cOdd false)

private def enclosed (p : Nat) (d : Nat) (lowMicro : Int) (highMicro : Int) : Bool :=
  let iv : Iv := encloseK p d
  let unitMicro : Int := Int.ofNat 100000000
  decide (lowMicro * unitMicro < iv.lo) && decide (iv.hi < highMicro * unitMicro)

private def compareOne (p : Nat) (d : Nat) (wantGreater : Bool) : Bool :=
  let iv : Iv := encloseK p d
  if wantGreater then decide (scaleInt < iv.lo) else decide (iv.hi < scaleInt)

theorem encloseHalf : enclosed 1 2 (Int.ofNat 139726) (Int.ofNat 139727) = true := by
  decide +kernel

theorem encloseFourFifths : enclosed 4 5 (Int.ofNat 779180) (Int.ofNat 779181) = true := by
  decide +kernel

theorem encloseOne : enclosed 1 1 (Int.ofNat 1621438) (Int.ofNat 1621439) = true := by
  decide +kernel

theorem belowCritical : compareOne 861043 1000000 false = true := by
  decide +kernel

theorem aboveCritical : compareOne 861044 1000000 true = true := by
  decide +kernel

-- ============================================================================
-- Part 3: Elementary hand-bound margins and group/dimension controls
-- ============================================================================

-- Checks the integer inequalities used in the written hand proofs:
--   (a) Permutation table sum: sum of sortedQuads multiplicities equals 81 = 3^4.
--   (b) Full-group SU(2) at beta = 1/2: F_1(-15/4) <= 16/53, (40/53)^4 < 33/100,
--       and (33/100) / (83/100) < 2/5.
--   (c) 4D U(1) at beta = 1/2: I_1(1/2)/I_0(1/2) >= 8/33, I_1(3/2)/I_0(3/2) >= 24/41,
--       I_1(5/2)/I_0(5/2) < 1 gives L_5^{U(1)}(1/2) > 43/40 > 1.
--   (d) 5D SU(2) at beta = 4/5: 7-staple Walsh norm L_7(4/5) > 7/5 > 1.
private def checkHandAndControls : Bool :=
  let permSumOk : Bool :=
    (sortedQuads.foldl (fun (s : Nat) (q : Nat × Nat × Nat × Nat × Nat) =>
      s + q.2.2.2.2) (0 : Nat)) == 81
  let fullGroupHalfOk : Bool :=
    decide ((177 : Nat) * 53 < 16 * 588) &&
    decide ((40 : Nat) ^ 4 * 100 < 33 * 53 ^ 4) &&
    decide (33 * (5 : Nat) < 2 * 83)
  let u1ControlOk : Bool :=
    decide ((4 * 43 + 40) * 33 * 41 < 40 * (10 * 8 * 41 + 5 * 24 * 33 : Nat))
  let su2FiveDOk : Bool :=
    decide ((5 : Nat) ^ 4 < 7 ^ 4)
  permSumOk && fullGroupHalfOk && u1ControlOk && su2FiveDOk

theorem handMarginsAndControls : checkHandAndControls = true := by
  decide +kernel

#print axioms torus4IncidenceAndPrivateLinks
#print axioms encloseHalf
#print axioms encloseFourFifths
#print axioms encloseOne
#print axioms belowCritical
#print axioms aboveCritical
#print axioms handMarginsAndControls

end PlaquetteCycleBounds
