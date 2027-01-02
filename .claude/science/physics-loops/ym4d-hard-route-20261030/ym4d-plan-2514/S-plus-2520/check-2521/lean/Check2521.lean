/-
Check2521.lean
Independent kernel reconstruction for the check of FINISH row 2520 (the S+ return).
Written by the checker, who is not the author of the return. Lean 4.36.0, core library only, no imports.
Tactics used: `omega`, `simp only`, proof terms, and plain `decide` (never the kernel-only or the
native variant). No placeholder proofs. Every theorem is followed by a print of its axioms.

What the kernel checks in this file, and nothing more:
  A. integer bookkeeping identities used in the return's power counting;
  B. finite identities of the integer arrays `chi` (the release's chiral two-forms times sqrt 2);
  C. one polynomial identity over the integers (a 2 x 2 determinant);
  D. for nine named small multigraphs, that the cut-and-graft map of the return's (N), as coded
     here, is a bijection between (sector, antichain of stops) and (disjoint proper connected
     parts, sector of the quotient, one sector per part); one negative control; and general
     lemmas that the sorted test implies a duplicate-free permutation;
  E. a general lemma: reachability is the same before and after a quotient with connected fibres.
No analytic statement, and no statement about the November sources, is checked here.
-/
namespace Check2521

/-! ## A. Integer bookkeeping -/

/-- INPUT (B), line 82. `V` vertices with heights summing to `sumH = 4 (V-1) + H`,
`E` internal lines whose endpoint dimensions sum to `sumLine`, vertex words whose dimensions sum
to `sumWord = dw + sumLine`, `L = E - V + 1` free momenta. The z-free power of a common length
shift is `dw - H`. -/
theorem shift_exponent (V E L dw H sumH sumWord sumLine : Int)
    (hH : sumH = 4*(V-1) + H) (hW : sumWord = dw + sumLine) (hL : L = E - V + 1) :
    (sumWord - sumH) + (4*E - sumLine) - 4*L = dw - H := by omega
#print axioms shift_exponent

/-- INPUT line 247: a bulk tree of order `n` with `V` vertices (ranks order+2) has `n+2` legs. -/
theorem bulk_legs (V n : Int) : (n + 2*V) - 2*(V-1) = n + 2 := by omega
#print axioms bulk_legs

/-- INPUT line 247: a marked tree, mark of grade `k` at order `a`, `VB` bulk vertices, total order `n`. -/
theorem marked_legs (VB n a k : Int) : ((n - a) + 2*VB) + (k + a) - 2*VB = n + k := by omega
#print axioms marked_legs

/-- INPUT line 247 with G/Diagram:42: the ladder padding `2n+2` or `2n+h` is never too short. -/
theorem padding_bulk (n L : Nat) (h : 2*L ≤ n + 2) : L ≤ 2*n + 2 := by omega
#print axioms padding_bulk
theorem padding_marked (n k h L : Nat) (hk : k ≤ h) (hL : 2*L ≤ n + k) : L ≤ 2*n + h := by omega
#print axioms padding_marked

/-- INPUT (Q), line 322: one integration per cycle plus one per mark beyond the first. -/
theorem integrations (E pB S : Int) (_hS : 1 ≤ S) : (E - (pB + S) + 1) + (S - 1) = E - pB := by omega
#print axioms integrations

/-- INPUT lines 390-392: the three rows of the long-end table. -/
theorem long_table (i j d a1 a2 : Int) (h : a1 + a2 = d) :
    -i-j+(d+i+j-1) = d-1 ∧ -i-j+(a1+i-1)+(a2+j-1) = d-2 ∧ 4-i-j+(a1+i-4)+(a2+j-1) = d-1 := by omega
#print axioms long_table

/-- INPUT line 533: the same rows when every marked child saves two. -/
theorem long_table_improved (i j d a1 a2 : Int) (h : a1 + a2 = d) :
    -i-j+(d+i+j-2) = d-2 ∧ -i-j+(a1+i-2)+(a2+j-2) = d-4 ∧ 4-i-j+(a1+i-4)+(a2+j-2) = d-2 := by omega
#print axioms long_table_improved

/-- INPUT lines 674-678: the two force exponents of the residual. -/
theorem residual_table (i j d a1 a2 h : Int) (hd : a1 + a2 = d) :
    -i-j+(d+i+j-h-1) = d-h-1 ∧ 4-i-j+(a1+i-4)+(a2+j-h-1) = d-h-1 := by omega
#print axioms residual_table

/-- INPUT lines 421-424: the z-free part of the simultaneous scaling exponent. -/
theorem scale_check (p e E : Int) : -4*p - e + 4*E - 4*(E-p) = -e := by omega
#print axioms scale_check

/-- INPUT line 811: the strip exponents. -/
theorem strip_table (i j d a1 a2 H : Int) (h : a1 + a2 = d) :
    -i-j+(d+i+j-H) = d-H ∧ 4-i-j+(a1+i-4)+(a2+j-H) = d-H := by omega
#print axioms strip_table

/-- INPUT (AQ), line 770, at z = 0 (D = 4): the exponent is negative for 0 ≤ b ≤ 2. -/
theorem return_path (j j' b : Nat) (hb : b ≤ 2) : (b:Int) - 4 - j - j' < 0 := by omega
#print axioms return_path

/-- INPUT line 483: the valence count of the first-order triangle. -/
theorem valence (f l r a b : Nat) (h1 : f+l+r = 3) (h2 : f+a+b = 3) (h3 : l+a = 2) (h4 : r+b = 2)
    (h5 : l < 2) (h6 : r < 2) : f = 1 ∧ l = 1 ∧ r = 1 ∧ a = 1 ∧ b = 1 := by omega
#print axioms valence

/-- INPUT line 883: two external legs at order three force an odd sum of grades. -/
theorem parity_order_three (K L : Nat) (h : 3 + K = 2 + 2*L) : K % 2 = 1 := by omega
#print axioms parity_order_three

/-! ## B. The chiral two-form arrays of the November source, cleared of 1/√2
(`MSPositionCubic.lean:21-31`, `MSPositionLabels.lean:17-24`). -/

def wedge (i j a b : Fin 4) : Int :=
  (if i = a ∧ j = b then 1 else 0) - (if i = b ∧ j = a then 1 else 0)
def sgn (plus : Bool) : Int := if plus then 1 else -1
/-- `√2 · chiral plus p a b`. -/
def chi (plus : Bool) (p : Fin 3) (a b : Fin 4) : Int :=
  wedge 0 p.succ a b + sgn plus * wedge (p+1).succ (p+2).succ a b
def orient (i j k : Fin 3) : Int :=
  (if j = i+1 ∧ k = j+1 then 1 else 0) - (if i = j+1 ∧ k = i+1 then 1 else 0)
def sum4 (f : Fin 4 → Int) : Int := f 0 + f 1 + f 2 + f 3
def sum3 (f : Fin 3 → Int) : Int := f 0 + f 1 + f 2
def sd (x y : Nat) : Int := if x < y then 1 else if x = y then 0 else -1
/-- Levi-Civita symbols, defined from the order of the indices. -/
def eps4 (a b c d : Fin 4) : Int := sd a b * sd a c * sd a d * sd b c * sd b d * sd c d
def eps3 (i j k : Fin 3) : Int := sd i j * sd i k * sd j k

/-- INPUT line 477, first identity: the symmetric part of Σ_c chi_p(a,c) chi_r(b,c) is 2 δ_pr δ_ab. -/
theorem chiral_contraction : ∀ (s : Bool) (p r : Fin 3) (a b : Fin 4),
    sum4 (fun c => chi s p a c * chi s r b c) + sum4 (fun c => chi s p b c * chi s r a c)
      = if p = r ∧ a = b then 2 else 0 := by decide
#print axioms chiral_contraction

/-- INPUT line 477, second identity: the six arrays are complete. -/
theorem chiral_complete : ∀ (a b c d : Fin 4),
    sum3 (fun p => chi true p a b * chi true p c d) + sum3 (fun p => chi false p a b * chi false p c d)
      = 2 * wedge a b c d := by decide
#print axioms chiral_complete

/-- INPUT line 477: the two completeness sums differ by twice the Levi-Civita symbol. -/
theorem chiral_difference : ∀ (a b c d : Fin 4),
    sum3 (fun p => chi true p a b * chi true p c d) - sum3 (fun p => chi false p a b * chi false p c d)
      = 2 * eps4 a b c d := by decide
#print axioms chiral_difference

/-- The six arrays are orthogonal with common square 4 (orthonormal after 1/√2 and the factor 1/2). -/
theorem chiral_orthogonal : ∀ (s t : Bool) (p r : Fin 3),
    sum4 (fun a => sum4 (fun b => chi s p a b * chi t r a b)) = if s = t ∧ p = r then 4 else 0 := by decide
#print axioms chiral_orthogonal

/-- `Cubic.orientation` is the Levi-Civita symbol on three indices. -/
theorem orient_eps : ∀ (i j k : Fin 3), orient i j k = eps3 i j k := by decide
#print axioms orient_eps

/-! ## C. The corner determinant of INPUT line 23 -/

/-- det (I + vᵀ v) for the row v = (a, b). -/
theorem det_chord (a b : Int) : (1 + a*a)*(1 + b*b) - (a*b)*(a*b) = 1 + a*a + b*b := by
  have e : a*a*(b*b) = a*b*(a*b) := by
    simp only [Int.mul_comm, Int.mul_left_comm]
  have h : (1 + a*a)*(1 + b*b) = 1 + a*a + b*b + a*a*(b*b) := by
    simp only [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
    omega
  omega
#print axioms det_chord

/-! ## D. Cut and graft (INPUT (N), lines 257-279) on small multigraphs.

A graph is a list of edges (pairs of vertices); edge ids are positions. A sector is a recursive
choice of one edge in each remaining connected piece; it is stored as the number
`Σ_e parent(e) · B^e` with `B = E+1`, the root having parent `E`.
Left objects: a sector with an antichain of non-root nodes.
Right objects: a set of pairwise vertex-disjoint proper connected edge subgraphs, a sector of the
quotient, and one sector of each subgraph. Both are coded by a pair of maps on edges
(parent with stopped roots reset to `E`; root of the stopped part or `E`). -/

abbrev Graph := List (Nat × Nat)

def ends (g : Graph) (e : Nat) : Nat × Nat := g.getD e (0, 0)

def vertsOf (g : Graph) (ids : List Nat) : List Nat :=
  ids.foldr (fun e acc => (ends g e).1 :: (ends g e).2 :: acc) []

def touches (g : Graph) (vs : List Nat) (e : Nat) : Bool :=
  vs.contains (ends g e).1 || vs.contains (ends g e).2

def grow (g : Graph) : Nat → List Nat → List Nat → List Nat × List Nat
  | 0, comp, rest => (comp, rest)
  | fuel+1, comp, rest =>
    let vs := vertsOf g comp
    let add := rest.filter (touches g vs)
    match add with
    | [] => (comp, rest)
    | _ :: _ => grow g fuel (comp ++ add) (rest.filter fun e => !touches g vs e)

def components (g : Graph) : Nat → List Nat → List (List Nat)
  | 0, _ => []
  | _+1, [] => []
  | fuel+1, e :: rest =>
    let r := grow g (rest.length + 1) [e] rest
    r.1 :: components g fuel r.2

def sectors (g : Graph) (B : Nat) : Nat → List Nat → Nat → List Nat
  | 0, _, _ => []
  | fuel+1, ids, parent =>
    ids.flatMap fun e =>
      let rest := ids.filter (fun f => f != e)
      (components g ids.length rest).foldl
        (fun acc c => acc.flatMap fun a => (sectors g B fuel c e).map fun s => a + s)
        [parent * B ^ e]

def par (B code e : Nat) : Nat := (code / B ^ e) % B

def isAnc (B E code : Nat) : Nat → Nat → Nat → Bool
  | 0, _, _ => false
  | fuel+1, a, e =>
    let p := par B code e
    if p == E then false else if p == a then true else isAnc B E code fuel a p

def subsets : List Nat → List (List Nat)
  | [] => [[]]
  | x :: xs => let r := subsets xs; r ++ r.map (fun s => x :: s)

def antichain (B E code : Nat) (A : List Nat) : Bool :=
  A.all fun a => A.all fun b => a == b || !(isAnc B E code E a b)

def labelOf (B E code : Nat) (A : List Nat) (e : Nat) : Nat :=
  match A.find? (fun a => a == e || isAnc B E code E a e) with
  | some a => a
  | none => E

def image (B E code : Nat) (A : List Nat) : Nat :=
  (List.range E).foldl
    (fun acc e => acc + (if A.contains e then E else par B code e) * B ^ e
                      + labelOf B E code A e * B ^ (E + e)) 0

def leftCodes (g : Graph) : List Nat :=
  let E := g.length
  let B := E + 1
  let all := List.range E
  (sectors g B E all E).flatMap fun code =>
    let nonroot := all.filter fun e => par B code e != E
    ((subsets nonroot).filter (antichain B E code)).map (image B E code)

def disjointV (g : Graph) (p q : List Nat) : Bool :=
  (vertsOf g p).all fun v => !(vertsOf g q).contains v

def spin (g : Graph) : List (List Nat) → List (List (List Nat))
  | [] => [[]]
  | p :: ps =>
    let r := spin g ps
    r ++ (r.filter fun S => S.all (disjointV g p)).map (fun S => p :: S)

def renameAux (g : Graph) : List (List Nat) → Nat → Nat → Nat
  | [], _, v => v
  | p :: ps, k, v => if (vertsOf g p).contains v then 1000 + k else renameAux g ps (k+1) v

def quotient (g : Graph) (S : List (List Nat)) : Graph :=
  g.map fun uv => (renameAux g S 0 uv.1, renameAux g S 0 uv.2)

def rootOf (B E code : Nat) (c : List Nat) : Nat :=
  (c.find? fun e => par B code e == E).getD E

def labelPart (B E : Nat) (c : List Nat) (r : Nat) : Nat :=
  c.foldl (fun acc e => acc + r * B ^ (E + e)) 0

def rightCodes (g : Graph) : List Nat :=
  let E := g.length
  let B := E + 1
  let all := List.range E
  let parts := (subsets all).filter fun c =>
    !c.isEmpty && c.length < E && (components g E c).length == 1
  (spin g parts).flatMap fun S =>
    let outside := all.filter fun e => S.all fun c => !c.contains e
    let base := (sectors (quotient g S) B E outside E).map fun t => t + labelPart B E outside E
    S.foldl
      (fun acc c => acc.flatMap fun a =>
        (sectors g B E c E).map fun rho => a + rho + labelPart B E c (rootOf B E rho c))
      base

def ins (x : Nat) : List Nat → List Nat
  | [] => [x]
  | y :: ys => if x ≤ y then x :: y :: ys else y :: ins x ys

def isort (l : List Nat) : List Nat := l.foldr ins []

def strictInc : List Nat → Bool
  | [] => true
  | [_] => true
  | x :: y :: r => x < y && strictInc (y :: r)

/-- The image of the left objects is duplicate-free and equals the set of right objects. -/
def cutGraftOK (g : Graph) : Bool :=
  let L := isort (leftCodes g)
  let R := isort (rightCodes g)
  strictInc L && strictInc R && L == R

def nodup : List Nat → Bool
  | [] => true
  | x :: r => !r.contains x && nodup r

/-- The same test without sorting: the images of the left objects are pairwise distinct, the right
codes are pairwise distinct, every image is a right code and every right code is an image. -/
def cutGraftSets (g : Graph) : Bool :=
  let L := leftCodes g
  let R := rightCodes g
  nodup L && nodup R && L.all (fun x => R.contains x) && R.all (fun x => L.contains x)

def countSectors (g : Graph) : Nat := (sectors g (g.length + 1) g.length (List.range g.length) g.length).length

def theta : Graph := [(0,1),(0,1),(0,1)]
def triangleDouble : Graph := [(0,1),(1,2),(0,2),(0,1)]
def doubleLoop : Graph := [(0,1),(0,1),(0,0)]
def dumbbell : Graph := [(0,0),(0,1),(1,1)]
def twoBubbles : Graph := [(0,1),(0,1),(1,2),(1,2)]
def sunsetTadpole : Graph := [(0,1),(0,1),(0,1),(1,1)]
def thetaSubdivided : Graph := [(0,1),(0,1),(0,2),(2,1)]
def bubbleBridge : Graph := [(0,1),(0,1),(1,2),(2,3),(2,3)]
def k4minus : Graph := [(0,1),(1,2),(2,3),(3,0),(0,2)]

/-! General facts about the sorted test: it implies a duplicate-free permutation. -/

theorem ins_perm (x : Nat) : ∀ l : List Nat, List.Perm (ins x l) (x :: l)
  | [] => List.Perm.refl _
  | y :: ys => by
    unfold ins
    split
    · exact List.Perm.refl _
    · exact ((ins_perm x ys).cons y).trans (List.Perm.swap x y ys)
#print axioms ins_perm

theorem isort_perm : ∀ l : List Nat, List.Perm (isort l) l
  | [] => List.Perm.refl _
  | x :: xs => (ins_perm x (isort xs)).trans ((isort_perm xs).cons x)
#print axioms isort_perm

theorem strictInc_pairwise : ∀ l : List Nat, strictInc l = true → List.Pairwise (· < ·) l
  | [], _ => List.Pairwise.nil
  | [_], _ => List.Pairwise.cons (fun _ h => nomatch h) List.Pairwise.nil
  | x :: y :: r, h => by
    have h' : (decide (x < y) && strictInc (y :: r)) = true := h
    have hxy : x < y := of_decide_eq_true (Bool.and_eq_true_iff.mp h').1
    have hr : List.Pairwise (· < ·) (y :: r) := strictInc_pairwise (y :: r) (Bool.and_eq_true_iff.mp h').2
    refine List.Pairwise.cons ?_ hr
    intro z hz
    cases hz with
    | head => exact hxy
    | tail _ hz' => exact Nat.lt_trans hxy ((List.pairwise_cons.mp hr).1 z hz')
#print axioms strictInc_pairwise

theorem strictInc_nodup (l : List Nat) (h : strictInc l = true) : l.Nodup :=
  (strictInc_pairwise l h).imp (fun hab => Nat.ne_of_lt hab)
#print axioms strictInc_nodup

/-- If the sorted test passes, the list of left images is a duplicate-free rearrangement of the
duplicate-free list of right codes. -/
theorem cutGraft_perm (g : Graph) (h : cutGraftOK g = true) :
    List.Perm (leftCodes g) (rightCodes g) ∧ (leftCodes g).Nodup ∧ (rightCodes g).Nodup := by
  have h0 : (strictInc (isort (leftCodes g)) && strictInc (isort (rightCodes g)) &&
      isort (leftCodes g) == isort (rightCodes g)) = true := h
  have h1 := Bool.and_eq_true_iff.mp h0
  have h2 := Bool.and_eq_true_iff.mp h1.1
  have e : isort (leftCodes g) = isort (rightCodes g) := eq_of_beq h1.2
  have pL := isort_perm (leftCodes g)
  have pR := isort_perm (rightCodes g)
  refine ⟨pL.symm.trans (e ▸ pR), ?_, ?_⟩
  · exact (pL.nodup_iff).mp (strictInc_nodup _ h2.1)
  · exact (pR.nodup_iff).mp (strictInc_nodup _ h2.2)
#print axioms cutGraft_perm

set_option maxRecDepth 10000000 in
set_option maxHeartbeats 40000000 in
theorem cg_theta : cutGraftOK theta = true ∧ cutGraftSets theta = true ∧
    (leftCodes theta).length = 18 ∧ (rightCodes theta).length = 18 := by decide
#print axioms cg_theta

set_option maxRecDepth 10000000 in
set_option maxHeartbeats 40000000 in
theorem cg_dumbbell : cutGraftOK dumbbell = true ∧ cutGraftSets dumbbell = true ∧
    (leftCodes dumbbell).length = 16 ∧ (rightCodes dumbbell).length = 16 := by decide
#print axioms cg_dumbbell

set_option maxRecDepth 10000000 in
set_option maxHeartbeats 40000000 in
theorem cg_doubleLoop : cutGraftOK doubleLoop = true ∧ cutGraftSets doubleLoop = true ∧
    (leftCodes doubleLoop).length = 18 ∧ (rightCodes doubleLoop).length = 18 := by decide
#print axioms cg_doubleLoop

set_option maxRecDepth 10000000 in
set_option maxHeartbeats 40000000 in
theorem cg_triangleDouble : cutGraftOK triangleDouble = true ∧ cutGraftSets triangleDouble = true ∧
    (leftCodes triangleDouble).length = 96 ∧ (rightCodes triangleDouble).length = 96 := by decide
#print axioms cg_triangleDouble

set_option maxRecDepth 10000000 in
set_option maxHeartbeats 40000000 in
theorem cg_twoBubbles : cutGraftOK twoBubbles = true ∧ cutGraftSets twoBubbles = true ∧
    (leftCodes twoBubbles).length = 96 ∧ (rightCodes twoBubbles).length = 96 := by decide
#print axioms cg_twoBubbles

set_option maxRecDepth 10000000 in
set_option maxHeartbeats 40000000 in
theorem cg_sunsetTadpole : cutGraftOK sunsetTadpole = true ∧ cutGraftSets sunsetTadpole = true ∧
    (leftCodes sunsetTadpole).length = 96 ∧ (rightCodes sunsetTadpole).length = 96 := by decide
#print axioms cg_sunsetTadpole

set_option maxRecDepth 10000000 in
set_option maxHeartbeats 40000000 in
theorem cg_thetaSubdivided : cutGraftOK thetaSubdivided = true ∧ cutGraftSets thetaSubdivided = true ∧
    (leftCodes thetaSubdivided).length = 96 ∧ (rightCodes thetaSubdivided).length = 96 := by decide
#print axioms cg_thetaSubdivided

theorem count_sectors : countSectors theta = 6 ∧ countSectors dumbbell = 5 ∧ countSectors doubleLoop = 6 ∧
    countSectors triangleDouble = 24 ∧ countSectors twoBubbles = 24 ∧ countSectors sunsetTadpole = 24 ∧
    countSectors thetaSubdivided = 24 ∧ countSectors bubbleBridge = 76 ∧ countSectors k4minus = 108 := by decide
#print axioms count_sectors

set_option maxRecDepth 10000000 in
set_option maxHeartbeats 40000000 in
theorem cg_bubbleBridge : cutGraftOK bubbleBridge = true ∧
    (leftCodes bubbleBridge).length = 420 ∧ (rightCodes bubbleBridge).length = 420 := by decide
#print axioms cg_bubbleBridge

set_option maxRecDepth 10000000 in
set_option maxHeartbeats 40000000 in
theorem cg_k4minus : cutGraftOK k4minus = true ∧
    (leftCodes k4minus).length = 552 ∧ (rightCodes k4minus).length = 552 := by decide
#print axioms cg_k4minus

/-- Control of the test itself: dropping the stops (antichain = ∅ only) does NOT give the right side. -/
def leftNoStops (g : Graph) : List Nat :=
  let E := g.length
  let B := E + 1
  (sectors g B E (List.range E) E).map fun code => image B E code []
theorem control_theta : (isort (leftNoStops theta) == isort (rightCodes theta)) = false ∧
    (rightCodes theta).all (fun x => (leftNoStops theta).contains x) = false := by decide
#print axioms control_theta

/-- The kernel statement in its final form, for the two largest graphs. -/
theorem cg_bubbleBridge_perm : List.Perm (leftCodes bubbleBridge) (rightCodes bubbleBridge) ∧
    (leftCodes bubbleBridge).Nodup ∧ (rightCodes bubbleBridge).Nodup := cutGraft_perm _ cg_bubbleBridge.1
#print axioms cg_bubbleBridge_perm
theorem cg_k4minus_perm : List.Perm (leftCodes k4minus) (rightCodes k4minus) ∧
    (leftCodes k4minus).Nodup ∧ (rightCodes k4minus).Nodup := cutGraft_perm _ cg_k4minus.1
#print axioms cg_k4minus_perm

/-! ## E. Connectivity under a quotient with connected fibres (INPUT line 269) -/

inductive Reach {α : Type} (R : α → α → Prop) : α → α → Prop
  | refl (a : α) : Reach R a a
  | step {a b c : α} : R a b → Reach R b c → Reach R a c

theorem Reach.trans {α : Type} {R : α → α → Prop} {a b c : α}
    (h₁ : Reach R a b) (h₂ : Reach R b c) : Reach R a c := by
  induction h₁ with
  | refl _ => exact h₂
  | step hab _ ih => exact Reach.step hab (ih h₂)
#print axioms Reach.trans

/-- A connection upstairs projects to a connection in the quotient. -/
theorem project {α β : Type} (π : α → β) (R : α → α → Prop) (S : β → β → Prop)
    (h : ∀ a b, R a b → S (π a) (π b) ∨ π a = π b) {a b : α} (hab : Reach R a b) :
    Reach S (π a) (π b) := by
  induction hab with
  | refl _ => exact Reach.refl _
  | step hxy _ ih =>
    cases h _ _ hxy with
    | inl hs => exact Reach.step hs ih
    | inr he => rw [he]; exact ih
#print axioms project

/-- A connection in the quotient lifts, when each fibre is connected upstairs and each quotient
edge is the image of an upstairs edge. -/
theorem lift {α β : Type} (π : α → β) (R : α → α → Prop) (S : β → β → Prop)
    (fibre : ∀ a b, π a = π b → Reach R a b)
    (edge : ∀ x y, S x y → ∃ a b, π a = x ∧ π b = y ∧ R a b)
    {x y : β} (hxy : Reach S x y) : ∀ a b, π a = x → π b = y → Reach R a b := by
  induction hxy with
  | refl _ => intro a b ha hb; exact fibre a b (ha.trans hb.symm)
  | step hs _ ih =>
    intro a b ha hb
    match edge _ _ hs with
    | ⟨a', b', ha', hb', hr⟩ =>
      exact (fibre a a' (ha.trans ha'.symm)).trans (Reach.step hr (ih b' b hb' hb))
#print axioms lift

/-- The connectivity decision after deleting an outside edge is the same upstairs and downstairs. -/
theorem same_components {α β : Type} (π : α → β) (R : α → α → Prop) (S : β → β → Prop)
    (h : ∀ a b, R a b → S (π a) (π b) ∨ π a = π b)
    (fibre : ∀ a b, π a = π b → Reach R a b)
    (edge : ∀ x y, S x y → ∃ a b, π a = x ∧ π b = y ∧ R a b) (a b : α) :
    Reach R a b ↔ Reach S (π a) (π b) :=
  ⟨fun hab => project π R S h hab, fun hxy => lift π R S fibre edge hxy a b rfl rfl⟩
#print axioms same_components

end Check2521
