/-
  Wick2541.lean  --  check 2541 (checker's own kernel encoding), part A.

  What is certified here (Lean 4.36.0 kernel, `decide +kernel`, prelude only):
  the Wick contraction of the bare correlator  256 * < T_mn(P) T_mn(-P) >  of Euclidean Yang-Mills theory
  in Feynman gauge, through order g^2, into a Laurent polynomial in the five invariants
     A = K^2, B = (P-K)^2, C = L^2, H = (P-L)^2, E = (K-L)^2   (P^2 = 1)
  and the dimension D, equals the literal tables at the end of this file.

  How the contraction is set up (nothing is symmetrised by hand):
   * vertices are the raw monomials of  S = F.F/4 + ghost term,  F = dA + g [A,A]:
       V3  = g f^{abc} (d_m A^a_n) A^b_m A^c_n,
       V4  = (g^2/4) f^{abe} f^{cde} A^a_m A^b_n A^c_m A^d_n,
       VGH = g f^{abc} (d_m cbar^a) A^b_m c^c,
     and the operator  T_mn = F_ma F_na - delta_mn F_ab F_ab / 4  expanded into its order-0 and order-1 parts;
   * every perfect matching of field slots between different vertices is enumerated; the weight of a class is
     the coefficient of the exponential series only (1/2 for two cubic vertices, -1 for one vertex of -S);
   * the ghost sign is the parity of the permutation that brings the ghost slots into (c, cbar) pairs;
   * the colour factor is evaluated by identifying labels along lines; two structure constants on the same
     three lines give +-(D_g C_A), a repeated label gives 0;
   * line momenta are found by search among +-K, +-(P-K), +-L, +-(P-L), +-(K-L), +-P subject to conservation
     at every vertex and full rank of the loop space (any such routing gives the same integral);
   * Lorentz indices are contracted by gluing; a closed index loop gives one power of D, a pair of momenta
     gives a doubled scalar product, written in the invariants (2 P.K = 1 + A - B, 2 K.L = A + C - E, ...).

  Encoding of polynomials: Kronecker substitution with base b = 2^40, weights 1, 6, 36, 216, 1296 for
  A, B, C, H, E, exponents shifted by 2.  The engine checks, for every term, that no denominator occurs more
  than twice and that there are at most three scalar products, so every shifted exponent lies in 0..5.
  Powers of D are kept in separate slots (0..7).  Scale factors: T is entered as 4 T, V4 as 4 V4, and every
  scalar product doubled; the integer `mult` of a class restores the common factor 256.

  Coefficient bound for the Kronecker argument (written mathematics): a doubled scalar product of two
  candidate momenta has l1-norm at most 12 in the invariants, a term has at most three of them, its
  coefficient has absolute value at most 4*4*8 = 128, and there are fewer than 2^15 terms in all, so every
  coefficient of either side is below 12^3 * 128 * 2^15 < 2^33 in absolute value, far below b/2.

  NOT certified here: that these are the Feynman rules of the theory and that the listed classes exhaust the
  order (written mathematics), and anything about integrals (part B, Pole2541.lean).
-/
namespace Wick2541

-- elaborator resource limit only (the count includes kernel allocations made inside one command); no effect on what the kernel accepts
set_option maxHeartbeats 0

def ieq : Int → Int → Bool
  | .ofNat m, .ofNat n => Nat.beq m n
  | .negSucc m, .negSucc n => Nat.beq m n
  | _, _ => false

def forceNat {α : Type} (n : Nat) (k : Nat → α) : α :=
  match n with
  | 0 => k 0
  | m+1 => k (m+1)

def forceInt {α : Type} (z : Int) (k : Int → α) : α :=
  match z with
  | .ofNat a => forceNat a fun a => k (.ofNat a)
  | .negSucc a => forceNat a fun a => k (.negSucc a)

def forceInts {α : Type} : List Int → (List Int → α) → α
  | [], k => k []
  | x :: xs, k => forceInt x fun x => forceInts xs fun xs => k (x :: xs)

def forceRes {α : Type} (r : Option (List Int)) (k : Option (List Int) → α) : α :=
  match r with
  | none => k none
  | some l => forceInts l fun l => k (some l)

/-! ### momenta: integer combinations of P, K, L -/

structure Vec where
  p : Int
  k : Int
  l : Int

def Vec.add (a b : Vec) : Vec := ⟨a.p + b.p, a.k + b.k, a.l + b.l⟩
def Vec.neg (a : Vec) : Vec := ⟨-a.p, -a.k, -a.l⟩
def Vec.eq (a b : Vec) : Bool := ieq a.p b.p && ieq a.k b.k && ieq a.l b.l

/-- candidate line momenta: K, P-K, L, P-L, K-L, their negatives, P, -P -/
def cands : List Vec :=
  [⟨0,1,0⟩, ⟨1,-1,0⟩, ⟨0,0,1⟩, ⟨1,0,-1⟩, ⟨0,1,-1⟩,
   ⟨0,-1,0⟩, ⟨-1,1,0⟩, ⟨0,0,-1⟩, ⟨-1,0,1⟩, ⟨0,-1,1⟩,
   ⟨1,0,0⟩, ⟨-1,0,0⟩]

/-- 0..4: the denominator A, B, C, H, E of a line; 5: momentum +-P (P^2 = 1, no denominator); 6: none -/
def denIdx (t : Vec) : Nat :=
  if t.eq ⟨0,1,0⟩ || t.eq ⟨0,-1,0⟩ then 0
  else if t.eq ⟨1,-1,0⟩ || t.eq ⟨-1,1,0⟩ then 1
  else if t.eq ⟨0,0,1⟩ || t.eq ⟨0,0,-1⟩ then 2
  else if t.eq ⟨1,0,-1⟩ || t.eq ⟨-1,0,1⟩ then 3
  else if t.eq ⟨0,1,-1⟩ || t.eq ⟨0,-1,1⟩ then 4
  else if t.eq ⟨1,0,0⟩ || t.eq ⟨-1,0,0⟩ then 5
  else 6

/-! ### Kronecker values -/

def bN : Nat := 1099511627776
def eA : Int := Int.ofNat (bN ^ 1)
def eB : Int := Int.ofNat (bN ^ 6)
def eC : Int := Int.ofNat (bN ^ 36)
def eH : Int := Int.ofNat (bN ^ 216)
def eE : Int := Int.ofNat (bN ^ 1296)

/-- 2 u.v in the invariants: 2P.P = 2, 2P.K = 1+A-B, 2P.L = 1+C-H, 2K.K = 2A, 2K.L = A+C-E, 2L.L = 2C -/
def dot2 (u v : Vec) : Int :=
  u.p * v.p * 2 + (u.p * v.k + u.k * v.p) * (1 + eA - eB) + (u.p * v.l + u.l * v.p) * (1 + eC - eH)
    + u.k * v.k * (2 * eA) + (u.k * v.l + u.l * v.k) * (eA + eC - eE) + u.l * v.l * (2 * eC)

/-! ### vertices as raw monomials -/

/-- an end of a Lorentz edge inside a vertex term: the index of leg k, the momentum of leg k,
    an open operator index, or a dummy index of the term -/
inductive Pin where
  | leg : Nat → Pin
  | mom : Nat → Pin
  | ext : Nat → Pin
  | dum : Nat → Pin

/-- colour tensors of a term; labels below 10 are the legs, labels from 10 on are internal -/
inductive ColT where
  | f : Nat → Nat → Nat → ColT
  | d : Nat → Nat → ColT

structure Term where
  c : Int
  ip : Nat
  edges : List (Pin × Pin)
  col : List ColT

inductive LegT where
  | A : LegT
  | gc : LegT
  | gb : LegT

structure Vertex where
  legs : List LegT
  terms : List Term

/-- g f^{abc} (d_m A^a_n) A^b_m A^c_n ; legs 0: A^a_n, 1: A^b_m, 2: A^c_n ; one factor i -/
def V3 : Vertex := ⟨[.A, .A, .A], [⟨1, 1, [(.mom 0, .leg 1), (.leg 0, .leg 2)], [.f 0 1 2]⟩]⟩

/-- 4 * (g^2/4) f^{abe} f^{cde} A^a_m A^b_n A^c_m A^d_n -/
def V4 : Vertex := ⟨[.A, .A, .A, .A], [⟨1, 0, [(.leg 0, .leg 2), (.leg 1, .leg 3)], [.f 0 1 10, .f 2 3 10]⟩]⟩

/-- g f^{abc} (d_m cbar^a) A^b_m c^c ; legs 0: cbar, 1: A, 2: c -/
def VGH : Vertex := ⟨[.gb, .A, .gc], [⟨1, 1, [(.mom 0, .leg 1)], [.f 0 1 2]⟩]⟩

/-- c * F0_{mu al}(leg 0) . F0_{nu be}(leg 1),  F0_{mu al} = i (p_mu A_al - p_al A_mu) -/
def FF0 (c : Int) (mu al nu be : Pin) : List Term :=
  [⟨c, 2, [(.mom 0, mu), (.leg 0, al), (.mom 1, nu), (.leg 1, be)], [.d 0 1]⟩,
   ⟨-c, 2, [(.mom 0, mu), (.leg 0, al), (.mom 1, be), (.leg 1, nu)], [.d 0 1]⟩,
   ⟨-c, 2, [(.mom 0, al), (.leg 0, mu), (.mom 1, nu), (.leg 1, be)], [.d 0 1]⟩,
   ⟨c, 2, [(.mom 0, al), (.leg 0, mu), (.mom 1, be), (.leg 1, nu)], [.d 0 1]⟩]

/-- order-g part of c * F_{mu al} . F_{nu be}:
    F0_{mu al}(leg 0) f A_nu(leg 1) A_be(leg 2)  +  f A_mu(leg 1) A_al(leg 2) F0_{nu be}(leg 0) -/
def FF1 (c : Int) (mu al nu be : Pin) : List Term :=
  [⟨c, 1, [(.mom 0, mu), (.leg 0, al), (.leg 1, nu), (.leg 2, be)], [.f 0 1 2]⟩,
   ⟨-c, 1, [(.mom 0, al), (.leg 0, mu), (.leg 1, nu), (.leg 2, be)], [.f 0 1 2]⟩,
   ⟨c, 1, [(.mom 0, nu), (.leg 0, be), (.leg 1, mu), (.leg 2, al)], [.f 0 1 2]⟩,
   ⟨-c, 1, [(.mom 0, be), (.leg 0, nu), (.leg 1, mu), (.leg 2, al)], [.f 0 1 2]⟩]

def addEdge (e : Pin × Pin) (t : Term) : Term := ⟨t.c, t.ip, e :: t.edges, t.col⟩

/-- 4 T_mn at order 0 = 4 F0_ma F0_na - delta_mn F0_ab F0_ab ; open indices ext 0, ext 1.
    Both operators use the same two open names, which contracts them fully (T_mn T_mn). -/
def T0 : Vertex :=
  ⟨[.A, .A], FF0 4 (.ext 0) (.dum 0) (.ext 1) (.dum 0)
      ++ (FF0 (-1) (.dum 1) (.dum 2) (.dum 1) (.dum 2)).map (addEdge (.ext 0, .ext 1))⟩

/-- 4 T_mn at order g -/
def T1 : Vertex :=
  ⟨[.A, .A, .A], FF1 4 (.ext 0) (.dum 0) (.ext 1) (.dum 0)
      ++ (FF1 (-1) (.dum 1) (.dum 2) (.dum 1) (.dum 2)).map (addEdge (.ext 0, .ext 1))⟩

/-! ### matchings -/

abbrev Leg := Nat × Nat
abbrev Line := Leg × Leg

def kLegs (sel : LegT → Bool) (v : Nat) : Nat → List LegT → List Leg
  | _, [] => []
  | k, t :: ts => if sel t then (v, k) :: kLegs sel v (k+1) ts else kLegs sel v (k+1) ts

def legsOf (sel : LegT → Bool) : Nat → List Vertex → List Leg
  | _, [] => []
  | v, x :: xs => kLegs sel v 0 x.legs ++ legsOf sel (v+1) xs

def isA : LegT → Bool
  | .A => true
  | _ => false
def isC : LegT → Bool
  | .gc => true
  | _ => false
def isB : LegT → Bool
  | .gb => true
  | _ => false
def isGh : LegT → Bool
  | .A => false
  | _ => true

def splits : List Leg → List (Leg × List Leg)
  | [] => []
  | x :: xs => (x, xs) :: (splits xs).map (fun yr => (yr.1, x :: yr.2))

/-- all perfect matchings without a pair inside one vertex -/
def matchings : Nat → List Leg → List (List Line)
  | _, [] => [[]]
  | 0, _ :: _ => []
  | f+1, a :: rest =>
      (splits rest).flatMap (fun br =>
        if Nat.beq a.1 br.1.1 then [] else (matchings f br.2).map (fun m => (a, br.1) :: m))

/-- all pairings (c, cbar) without a pair inside one vertex -/
def gmatch : List Leg → List Leg → List (List Line)
  | [], [] => [[]]
  | [], _ :: _ => []
  | c :: cs, bs =>
      (splits bs).flatMap (fun br =>
        if Nat.beq c.1 br.1.1 then [] else (gmatch cs br.2).map (fun m => (c, br.1) :: m))

def memN (x : Nat) : List Nat → Bool
  | [] => false
  | y :: ys => Nat.beq x y || memN x ys

def reachStep (lines : List Line) (s : List Nat) : List Nat :=
  lines.foldl (fun s ln =>
    if memN ln.1.1 s && !memN ln.2.1 s then ln.2.1 :: s
    else if memN ln.2.1 s && !memN ln.1.1 s then ln.1.1 :: s else s) s

def reach (lines : List Line) : Nat → List Nat → List Nat
  | 0, s => s
  | f+1, s => reach lines f (reachStep lines s)

def connected (nv : Nat) (lines : List Line) : Bool := Nat.beq (reach lines nv [0]).length nv

/-! ### routing -/

/-- sum of the leg momenta at vertex v over the assigned lines; the first leg of a line carries +t -/
def vsum (lines : List Line) (asg : List Vec) (v : Nat) : Vec :=
  (lines.zip asg).foldl (fun s lt =>
     let s1 := if Nat.beq lt.1.1.1 v then s.add lt.2 else s
     if Nat.beq lt.1.2.1 v then s1.add lt.2.neg else s1) ⟨0,0,0⟩

def lastAux (v : Nat) : Nat → List Line → Nat → Nat
  | _, [], best => best
  | i, ln :: ls, best => lastAux v (i+1) ls (if Nat.beq ln.1.1 v || Nat.beq ln.2.1 v then i else best)

def okAt (lines : List Line) (inj : List Vec) (lasts : List Nat) (i : Nat) (asg : List Vec) : Bool :=
  (List.range inj.length).all (fun v =>
    if Nat.beq (lasts.getD v 1000) i then (vsum lines asg v).eq (inj.getD v ⟨0,0,0⟩) else true)

def nonzeroKL (t : Vec) : Bool := !(ieq t.k 0 && ieq t.l 0)

/-- rank of the (K, L) coefficient vectors of the line momenta -/
def rankKL (asg : List Vec) : Nat :=
  match asg.filter nonzeroKL with
  | [] => 0
  | t0 :: rest => if rest.any (fun t => !(ieq (t0.k * t.l - t0.l * t.k) 0)) then 2 else 1

def search (lines : List Line) (inj : List Vec) (lasts : List Nat) (nloops : Nat) :
    Nat → Nat → List Vec → Option (List Vec)
  | 0, _, asg => if Nat.beq (rankKL asg) nloops then some asg else none
  | rem+1, i, asg =>
      cands.findSome? (fun c =>
        if okAt lines inj lasts i (asg ++ [c]) then search lines inj lasts nloops rem (i+1) (asg ++ [c])
        else none)

def route (nv : Nat) (lines : List Line) (inj : List Vec) : Option (List Vec) :=
  search lines inj ((List.range nv).map (fun v => lastAux v 0 lines 1000)) (lines.length + 1 - nv)
    lines.length 0 []

/-! ### instantiation of the vertex terms on a routed matching -/

inductive End where
  | idx : Nat → End
  | vec : Vec → End

abbrev Tbl := List (Leg × Nat × Vec)

def mkTbl : Nat → List Line → List Vec → Tbl
  | _, [], _ => []
  | _, _ :: _, [] => []
  | i, ln :: ls, t :: ts => (ln.1, i, t) :: (ln.2, i, t.neg) :: mkTbl (i+1) ls ts

def look (v k : Nat) : Tbl → Option (Nat × Vec)
  | [] => none
  | e :: es => if Nat.beq e.1.1 v && Nat.beq e.1.2 k then some e.2 else look v k es

/-- Feynman gauge: both ends of a gluon line get the same index name (the line number), and the same colour -/
def instPin (v : Nat) (tbl : Tbl) : Pin → Option End
  | .leg k => match look v k tbl with
      | some it => some (.idx it.1)
      | none => none
  | .mom k => match look v k tbl with
      | some it => some (.vec it.2)
      | none => none
  | .ext n => some (.idx (100 + n))
  | .dum n => some (.idx (200 + 10 * v + n))

def instEdges (v : Nat) (tbl : Tbl) : List (Pin × Pin) → Option (List (End × End))
  | [] => some []
  | e :: es =>
      match instPin v tbl e.1, instPin v tbl e.2, instEdges v tbl es with
      | some a, some b, some r => some ((a, b) :: r)
      | _, _, _ => none

def instLab (v : Nat) (tbl : Tbl) (x : Nat) : Option Nat :=
  if x < 10 then
    match look v x tbl with
    | some it => some it.1
    | none => none
  else some (100 + 10 * v + x)

def instCol (v : Nat) (tbl : Tbl) : List ColT → Option (List ColT)
  | [] => some []
  | .f a b c :: r =>
      match instLab v tbl a, instLab v tbl b, instLab v tbl c, instCol v tbl r with
      | some a, some b, some c, some r => some (.f a b c :: r)
      | _, _, _, _ => none
  | .d a b :: r =>
      match instLab v tbl a, instLab v tbl b, instCol v tbl r with
      | some a, some b, some r => some (.d a b :: r)
      | _, _, _ => none

structure ITerm where
  c : Int
  ip : Nat
  edges : List (End × End)
  col : List ColT

def instTerms (v : Nat) (tbl : Tbl) : List Term → Option (List ITerm)
  | [] => some []
  | t :: ts =>
      match instEdges v tbl t.edges, instCol v tbl t.col, instTerms v tbl ts with
      | some e, some c, some r => some (⟨t.c, t.ip, e, c⟩ :: r)
      | _, _, _ => none

def instAll (tbl : Tbl) : Nat → List Vertex → Option (List (List ITerm))
  | _, [] => some []
  | v, x :: xs =>
      match instTerms v tbl x.terms, instAll tbl (v+1) xs with
      | some a, some r => some (a :: r)
      | _, _ => none

/-! ### colour -/

def renF (x y l : Nat) : Nat := if Nat.beq l y then x else l

def colRename (x y : Nat) : List ColT → List ColT
  | [] => []
  | .f a b c :: r => .f (renF x y a) (renF x y b) (renF x y c) :: colRename x y r
  | .d a b :: r => .d (renF x y a) (renF x y b) :: colRename x y r

def popD : List ColT → Option (Nat × Nat × List ColT)
  | [] => none
  | .d a b :: r => some (a, b, r)
  | .f a b c :: r =>
      match popD r with
      | some x => some (x.1, x.2.1, .f a b c :: x.2.2)
      | none => none

/-- use up the Kronecker deltas -/
def colF : Nat → List ColT → Option (List ColT)
  | 0, _ => none
  | f+1, cs =>
      match popD cs with
      | none => some cs
      | some x => colF f (colRename x.1 x.2.1 x.2.2)

def pos3 (a0 a1 a2 x : Nat) : Option Nat :=
  if Nat.beq x a0 then some 0 else if Nat.beq x a1 then some 1 else if Nat.beq x a2 then some 2 else none

def permSign3 (i j k : Nat) : Int :=
  if (Nat.beq i 0 && Nat.beq j 1 && Nat.beq k 2) || (Nat.beq i 1 && Nat.beq j 2 && Nat.beq k 0)
      || (Nat.beq i 2 && Nat.beq j 0 && Nat.beq k 1) then 1 else -1

/-- nf = 0: no structure constant, value D_g, sign +1.  nf = 2: two structure constants; a repeated label
    gives 0, the same three labels give +-(D_g C_A) with the sign of the permutation; anything else: none. -/
def colSign (nf : Nat) (cs : List ColT) : Option Int :=
  match colF 20 cs with
  | none => none
  | some [] => if Nat.beq nf 0 then some 1 else none
  | some [.f a0 a1 a2, .f b0 b1 b2] =>
      if !Nat.beq nf 2 then none
      else if Nat.beq a0 a1 || Nat.beq a0 a2 || Nat.beq a1 a2 || Nat.beq b0 b1 || Nat.beq b0 b2 || Nat.beq b1 b2
        then some 0
      else
        match pos3 a0 a1 a2 b0, pos3 a0 a1 a2 b1, pos3 a0 a1 a2 b2 with
        | some i, some j, some k => some (permSign3 i j k)
        | _, _, _ => none
  | some _ => none

/-! ### Lorentz contraction by gluing -/

def isIdx (e : End) (a : Nat) : Bool :=
  match e with
  | .idx b => Nat.beq a b
  | .vec _ => false

def findGlue (a : Nat) : List (End × End) → Option (End × List (End × End))
  | [] => none
  | e :: rest =>
      if isIdx e.1 a then some (e.2, rest)
      else if isIdx e.2 a then some (e.1, rest)
      else
        match findGlue a rest with
        | some cr => some (cr.1, e :: cr.2)
        | none => none

/-- returns (number of closed index loops, number of scalar products, product of the doubled scalar products) -/
def contract : Nat → List (End × End) → Nat → Nat → Int → Option (Nat × Nat × Int)
  | _, [], loops, nd, val => some (loops, nd, val)
  | 0, _ :: _, _, _, _ => none
  | f+1, e :: rest, loops, nd, val =>
      match e.1, e.2 with
      | .vec u, .vec v => forceInt (val * dot2 u v) fun val' => contract f rest loops (nd+1) val'
      | .idx i, b =>
          if isIdx b i then contract f rest (loops+1) nd val
          else
            match findGlue i rest with
            | some cr => contract f ((cr.1, b) :: cr.2) loops nd val
            | none => none
      | .vec u, .idx j => contract f ((.idx j, .vec u) :: rest) loops nd val

/-! ### values -/

def addAt : List Int → Nat → Int → List Int
  | [], _, _ => []
  | y :: ys, 0, x => forceInt (y + x) fun z => z :: ys
  | y :: ys, i+1, x => y :: addAt ys i x

def zeros : List Int := [0, 0, 0, 0, 0, 0, 0, 0]

def mergeT (a t : ITerm) : ITerm := ⟨a.c * t.c, a.ip + t.ip, a.edges ++ t.edges, a.col ++ t.col⟩

/-- sum over one term from every vertex -/
def comboFold (nf : Nat) : List (List ITerm) → ITerm → Option (List Int) → Option (List Int)
  | [], acc, slots =>
      match slots with
      | none => none
      | some sl =>
        match colSign nf acc.col with
        | none => none
        | some cs =>
          if ieq cs 0 then some sl
          else if !Nat.beq (acc.ip % 2) 0 then none
          else
            match contract 64 acc.edges 0 0 1 with
            | none => none
            | some r =>
              if !(Nat.ble r.2.1 3 && Nat.ble r.1 7) then none
              else
                forceInt (acc.c * cs * (if Nat.beq ((acc.ip / 2) % 2) 0 then 1 else -1) * r.2.2) fun x =>
                some (addAt sl r.1 x)
  | ts :: rest, acc, slots => ts.foldl (fun sl t => comboFold nf rest (mergeT acc t) sl) slots

def posOf (x : Leg) : List Leg → Nat
  | [] => 0
  | y :: ys => if Nat.beq x.1 y.1 && Nat.beq x.2 y.2 then 0 else posOf x ys + 1

def inversions : List Nat → Nat
  | [] => 0
  | x :: xs => (xs.filter (fun y => Nat.blt y x)).length + inversions xs

/-- parity of the permutation taking the ghost slots, in vertex order, to the (c, cbar) pairs -/
def fsign (ferm : List Leg) (gm : List Line) : Int :=
  if Nat.beq ((inversions (gm.flatMap (fun p => [posOf p.1 ferm, posOf p.2 ferm]))) % 2) 0 then 1 else -1

def denCount (r : List Vec) (i : Nat) : Nat := (r.filter (fun t => Nat.beq (denIdx t) i)).length

/-- value of one matching: none on any failure of the checks -/
def matchVal (vs : List Vertex) (inj : List Vec) (nf : Nat) (ferm : List Leg) (am gm : List Line) :
    Option (List Int) :=
  if !connected vs.length (am ++ gm) then some zeros
  else
    match route vs.length (am ++ gm) inj with
    | none => none
    | some r =>
      if r.any (fun t => Nat.beq (denIdx t) 6) then none
      else if !(Nat.ble (denCount r 0) 2 && Nat.ble (denCount r 1) 2 && Nat.ble (denCount r 2) 2
                && Nat.ble (denCount r 3) 2 && Nat.ble (denCount r 4) 2) then none
      else
        match instAll (mkTbl 0 (am ++ gm) r) 0 vs with
        | none => none
        | some its =>
          forceRes (comboFold nf its ⟨1, 0, [], []⟩ (some zeros)) fun res =>
          match res with
          | none => none
          | some sl =>
            forceInt (fsign ferm gm * Int.ofNat (bN ^ ((2 - denCount r 0) * 1 + (2 - denCount r 1) * 6
                + (2 - denCount r 2) * 36 + (2 - denCount r 3) * 216 + (2 - denCount r 4) * 1296))) fun w =>
            some (sl.map (fun x => x * w))

def addRes (a b : Option (List Int)) : Option (List Int) :=
  match a, b with
  | some x, some y => some (List.zipWith (fun p q => p + q) x y)
  | _, _ => none

def classFold (f : List Line × List Line → Option (List Int)) :
    List (List Line × List Line) → Option (List Int) → Option (List Int)
  | [], acc => acc
  | m :: ms, acc => forceRes (addRes acc (f m)) fun acc' => classFold f ms acc'

def pairsOf (vs : List Vertex) : List (List Line × List Line) :=
  (matchings 8 (legsOf isA 0 vs)).flatMap (fun am =>
    (gmatch (legsOf isC 0 vs) (legsOf isB 0 vs)).map (fun gm => (am, gm)))

/-- sum over the matchings number lo, ..., hi-1 of the class, times `mult` -/
def classVal (vs : List Vertex) (inj : List Vec) (nf : Nat) (mult : Int) (lo hi : Nat) : Option (List Int) :=
  forceRes (classFold (fun m => matchVal vs inj nf (legsOf isGh 0 vs) m.1 m.2)
      (((pairsOf vs).drop lo).take (hi - lo)) (some zeros)) fun res =>
  match res with
  | none => none
  | some sl => some (sl.map (fun x => x * mult))

/-! ### literal polynomials -/

abbrev LEntry := Int × Int × Int × Int × Int × Nat × Int

def inRange (a : Int) : Bool := decide (-3 ≤ a) && decide (a ≤ 2)

/-- entry (a1,a2,a3,a4,a5,n,c): c * D^n * A^-a1 B^-a2 C^-a3 H^-a4 E^-a5 -/
def litFold : List LEntry → Option (List Int) → Option (List Int)
  | [], acc => acc
  | e :: es, acc =>
      match acc with
      | none => none
      | some sl =>
        match e with
        | (a1, a2, a3, a4, a5, n, c) =>
          if !(inRange a1 && inRange a2 && inRange a3 && inRange a4 && inRange a5 && Nat.ble n 7) then none
          else
            forceInt (c * Int.ofNat (bN ^ ((2 - a1).toNat * 1 + (2 - a2).toNat * 6 + (2 - a3).toNat * 36
                + (2 - a4).toNat * 216 + (2 - a5).toNat * 1296))) fun x =>
            forceRes (some (addAt sl n x)) fun acc' => litFold es acc'

def litEval (l : List LEntry) : Option (List Int) := litFold l (some zeros)

def sameInts : List Int → List Int → Bool
  | [], [] => true
  | x :: xs, y :: ys => ieq x y && sameInts xs ys
  | _, _ => false

/-- both sides are defined and equal -/
def same (a b : Option (List Int)) : Bool :=
  match a, b with
  | some x, some y => sameInts x y
  | _, _ => false

def inj2 : List Vec := [⟨1,0,0⟩, ⟨-1,0,0⟩]
def inj3 : List Vec := [⟨1,0,0⟩, ⟨-1,0,0⟩, ⟨0,0,0⟩]
def inj4 : List Vec := [⟨1,0,0⟩, ⟨-1,0,0⟩, ⟨0,0,0⟩, ⟨0,0,0⟩]

/-- the classes: vertices, momentum injected at each vertex, number of structure constants, multiplier -/
def clsFree : List Vertex := [T0, T0]
def clsV3V3 : List Vertex := [T0, T0, V3, V3]
def clsV4 : List Vertex := [T0, T0, V4]
def clsGH : List Vertex := [T0, T0, VGH, VGH]
def clsT1a : List Vertex := [T1, T0, V3]
def clsT1b : List Vertex := [T0, T1, V3]
def clsT1T1 : List Vertex := [T1, T1]

/-! ### assembly: the grouped tables used by part B (Pole2541.lean) -/

/-- (a1,a2,a3,a4,a5,c0,c1,c2,c3): (c0 + c1 D + c2 D^2 + c3 D^3) A^-a1 B^-a2 C^-a3 H^-a4 E^-a5 -/
abbrev Entry := Int × Int × Int × Int × Int × Int × Int × Int × Int

def ungroup : List Entry → List LEntry
  | [] => []
  | (a1, a2, a3, a4, a5, c0, c1, c2, c3) :: r =>
      (a1, a2, a3, a4, a5, 0, c0) :: (a1, a2, a3, a4, a5, 1, c1) :: (a1, a2, a3, a4, a5, 2, c2)
        :: (a1, a2, a3, a4, a5, 3, c3) :: ungroup r

def sumRes : List (Option (List Int)) → Option (List Int)
  | [] => some zeros
  | x :: xs => forceRes (sumRes xs) fun r => forceRes (addRes x r) fun s => s

/-! ### class free : 2 matchings (2 connected) -/

theorem count_free : (pairsOf clsFree).length = 2 := by decide +kernel
#print axioms count_free

def lit_free_0_2 : List LEntry := [
  (-1,1,0,0,0,0,512), (-1,1,0,0,0,1,-448), (-1,1,0,0,0,2,96), (0,0,0,0,0,0,-512), (0,0,0,0,0,2,192),
  (0,1,0,0,0,0,-1024), (0,1,0,0,0,1,896), (0,1,0,0,0,2,-192), (1,-1,0,0,0,0,512), (1,-1,0,0,0,1,-448),
  (1,-1,0,0,0,2,96), (1,0,0,0,0,0,-1024), (1,0,0,0,0,1,896), (1,0,0,0,0,2,-192), (1,1,0,0,0,0,512),
  (1,1,0,0,0,1,-448), (1,1,0,0,0,2,96)]

theorem free_0_2 : same (classVal clsFree inj2 0 (4) 0 2) (litEval lit_free_0_2) = true := by decide +kernel
#print axioms free_0_2

/-! ### class v3v3 : 372 matchings (360 connected) -/

theorem count_v3v3 : (pairsOf clsV3V3).length = 372 := by decide +kernel
#print axioms count_v3v3

def lit_v3v3_0_8 : List LEntry := [
  (-1,1,0,1,1,0,256), (-1,1,0,1,1,1,-208), (-1,1,0,1,1,2,40), (0,0,0,1,1,0,-256), (0,0,0,1,1,2,80),
  (0,1,0,1,1,0,-512), (0,1,0,1,1,1,416), (0,1,0,1,1,2,-80), (1,-1,0,1,1,0,256), (1,-1,0,1,1,1,-208),
  (1,-1,0,1,1,2,40), (1,0,0,1,1,0,-512), (1,0,0,1,1,1,416), (1,0,0,1,1,2,-80), (1,1,0,1,1,0,256),
  (1,1,0,1,1,1,-208), (1,1,0,1,1,2,40)]

theorem v3v3_0_8 : same (classVal clsV3V3 inj4 2 (1) 0 8) (litEval lit_v3v3_0_8) = true := by decide +kernel
#print axioms v3v3_0_8

def lit_v3v3_8_16 : List LEntry := [
  (-1,1,0,1,1,0,128), (-1,1,0,1,1,1,-104), (-1,1,0,1,1,2,20), (-1,2,0,0,1,0,-128), (-1,2,0,0,1,1,-152),
  (-1,2,0,0,1,2,60), (-1,2,0,1,0,0,128), (-1,2,0,1,0,1,-104), (-1,2,0,1,0,2,20), (0,0,0,1,1,0,-128),
  (0,0,0,1,1,1,128), (0,0,0,1,1,2,-40), (0,1,-1,1,1,1,256), (0,1,-1,1,1,2,-80), (0,1,0,0,1,0,128),
  (0,1,0,0,1,2,40), (0,1,0,1,0,0,-128), (0,1,0,1,0,1,-256), (0,1,0,1,0,2,200), (0,1,0,1,1,0,-256),
  (0,1,0,1,1,1,-48), (0,1,0,1,1,2,40), (0,2,-1,0,1,1,256), (0,2,-1,0,1,2,-80), (0,2,-1,1,0,1,-256),
  (0,2,-1,1,0,2,80), (0,2,0,-1,1,1,-128), (0,2,0,0,0,2,80), (0,2,0,0,1,0,256), (0,2,0,0,1,1,48),
  (0,2,0,0,1,2,-40), (0,2,0,1,-1,1,128), (0,2,0,1,-1,2,-80), (0,2,0,1,0,0,-256), (0,2,0,1,0,1,464),
  (0,2,0,1,0,2,-120), (1,-1,0,1,1,0,128), (1,-1,0,1,1,1,-104), (1,-1,0,1,1,2,20), (1,0,-1,1,1,1,-256),
  (1,0,-1,1,1,2,80), (1,0,0,0,1,0,-128), (1,0,0,0,1,1,104), (1,0,0,0,1,2,-20), (1,0,0,1,0,0,128),
  (1,0,0,1,0,1,-104), (1,0,0,1,0,2,20), (1,0,0,1,1,0,-256), (1,0,0,1,1,1,208), (1,0,0,1,1,2,-40),
  (1,1,-2,1,1,1,-256), (1,1,-2,1,1,2,80), (1,1,-1,0,1,1,256), (1,1,-1,0,1,2,-80), (1,1,-1,1,0,1,256),
  (1,1,-1,1,0,2,-80), (1,1,-1,1,1,1,256), (1,1,-1,1,1,2,-80), (1,1,0,0,0,1,-256), (1,1,0,0,0,2,80),
  (1,1,0,0,1,0,256), (1,1,0,0,1,1,-208), (1,1,0,0,1,2,40), (1,1,0,1,0,0,-256), (1,1,0,1,0,1,464),
  (1,1,0,1,0,2,-120), (1,1,0,1,1,0,128), (1,1,0,1,1,1,-104), (1,1,0,1,1,2,20), (1,2,-1,0,1,1,-256),
  (1,2,-1,0,1,2,80), (1,2,-1,1,0,1,256), (1,2,-1,1,0,2,-80), (1,2,0,0,0,1,256), (1,2,0,0,0,2,-80),
  (1,2,0,0,1,0,-128), (1,2,0,0,1,1,104), (1,2,0,0,1,2,-20), (1,2,0,1,-1,1,-256), (1,2,0,1,-1,2,80),
  (1,2,0,1,0,0,128), (1,2,0,1,0,1,-360), (1,2,0,1,0,2,100)]

theorem v3v3_8_16 : same (classVal clsV3V3 inj4 2 (1) 8 16) (litEval lit_v3v3_8_16) = true := by decide +kernel
#print axioms v3v3_8_16

def lit_v3v3_16_24 : List LEntry := [
  (-1,1,0,1,1,0,128), (-1,1,0,1,1,1,-104), (-1,1,0,1,1,2,20), (-1,2,0,0,1,0,768), (-1,2,0,0,1,1,-432),
  (-1,2,0,0,1,2,60), (-1,2,0,1,0,0,-128), (-1,2,0,1,0,1,104), (-1,2,0,1,0,2,-20), (0,0,0,1,1,0,-320),
  (0,0,0,1,1,1,120), (0,0,0,1,1,2,40), (0,1,-1,1,1,0,-384), (0,1,-1,1,1,1,120), (0,1,0,0,1,0,-384),
  (0,1,0,0,1,1,-120), (0,1,0,0,1,2,120), (0,1,0,1,0,0,512), (0,1,0,1,0,1,-240), (0,1,0,1,0,2,-40),
  (0,1,0,1,1,0,128), (0,1,0,1,1,1,88), (0,1,0,1,1,2,-40), (0,2,-1,0,1,0,-384), (0,2,-1,0,1,1,120),
  (0,2,-1,1,0,0,384), (0,2,-1,1,0,1,-120), (0,2,0,-1,1,0,192), (0,2,0,0,0,1,-120), (0,2,0,0,1,0,-1152),
  (0,2,0,0,1,1,744), (0,2,0,0,1,2,-120), (0,2,0,1,-1,0,-192), (0,2,0,1,-1,1,120), (0,2,0,1,0,0,-128),
  (0,2,0,1,0,1,-88), (0,2,0,1,0,2,40), (1,-1,0,1,1,0,128), (1,-1,0,1,1,1,-104), (1,-1,0,1,1,2,20),
  (1,0,-1,1,1,0,384), (1,0,-1,1,1,1,-120), (1,0,0,0,1,0,384), (1,0,0,0,1,1,-312), (1,0,0,0,1,2,60),
  (1,0,0,1,0,0,-128), (1,0,0,1,0,1,104), (1,0,0,1,0,2,-20), (1,0,0,1,1,0,-256), (1,0,0,1,1,1,208),
  (1,0,0,1,1,2,-40), (1,1,-2,1,1,0,384), (1,1,-2,1,1,1,-120), (1,1,-1,0,1,0,-384), (1,1,-1,0,1,1,120),
  (1,1,-1,1,0,0,-384), (1,1,-1,1,0,1,120), (1,1,-1,1,1,0,-384), (1,1,-1,1,1,1,120), (1,1,0,0,0,0,384),
  (1,1,0,0,0,1,-120), (1,1,0,0,1,0,-768), (1,1,0,0,1,1,624), (1,1,0,0,1,2,-120), (1,1,0,1,0,0,-128),
  (1,1,0,1,0,1,-88), (1,1,0,1,0,2,40), (1,1,0,1,1,0,128), (1,1,0,1,1,1,-104), (1,1,0,1,1,2,20),
  (1,2,-1,0,1,0,384), (1,2,-1,0,1,1,-120), (1,2,-1,1,0,0,-384), (1,2,-1,1,0,1,120), (1,2,0,0,0,0,-384),
  (1,2,0,0,0,1,120), (1,2,0,0,1,0,384), (1,2,0,0,1,1,-312), (1,2,0,0,1,2,60), (1,2,0,1,-1,0,384),
  (1,2,0,1,-1,1,-120), (1,2,0,1,0,0,256), (1,2,0,1,0,1,-16), (1,2,0,1,0,2,-20)]

theorem v3v3_16_24 : same (classVal clsV3V3 inj4 2 (1) 16 24) (litEval lit_v3v3_16_24) = true := by decide +kernel
#print axioms v3v3_16_24

def lit_v3v3_24_32 : List LEntry := [
  (-1,1,0,1,1,0,384), (-1,1,0,1,1,1,-312), (-1,1,0,1,1,2,60), (-1,2,0,0,1,0,-128), (-1,2,0,0,1,1,104),
  (-1,2,0,0,1,2,-20), (-1,2,0,1,0,0,128), (-1,2,0,1,0,1,-104), (-1,2,0,1,0,2,20), (0,0,0,1,1,0,-384),
  (0,0,0,1,1,2,120), (0,1,0,0,1,0,128), (0,1,0,0,1,2,-40), (0,1,0,1,0,0,-128), (0,1,0,1,0,2,40),
  (0,1,0,1,1,0,-768), (0,1,0,1,1,1,624), (0,1,0,1,1,2,-120), (0,2,0,0,1,0,256), (0,2,0,0,1,1,-208),
  (0,2,0,0,1,2,40), (0,2,0,1,0,0,-256), (0,2,0,1,0,1,208), (0,2,0,1,0,2,-40), (1,-1,0,1,1,0,384),
  (1,-1,0,1,1,1,-312), (1,-1,0,1,1,2,60), (1,0,0,0,1,0,-128), (1,0,0,0,1,1,104), (1,0,0,0,1,2,-20),
  (1,0,0,1,0,0,128), (1,0,0,1,0,1,-104), (1,0,0,1,0,2,20), (1,0,0,1,1,0,-768), (1,0,0,1,1,1,624),
  (1,0,0,1,1,2,-120), (1,1,0,0,1,0,256), (1,1,0,0,1,1,-208), (1,1,0,0,1,2,40), (1,1,0,1,0,0,-256),
  (1,1,0,1,0,1,208), (1,1,0,1,0,2,-40), (1,1,0,1,1,0,384), (1,1,0,1,1,1,-312), (1,1,0,1,1,2,60),
  (1,2,0,0,1,0,-128), (1,2,0,0,1,1,104), (1,2,0,0,1,2,-20), (1,2,0,1,0,0,128), (1,2,0,1,0,1,-104),
  (1,2,0,1,0,2,20)]

theorem v3v3_24_32 : same (classVal clsV3V3 inj4 2 (1) 24 32) (litEval lit_v3v3_24_32) = true := by decide +kernel
#print axioms v3v3_24_32

def lit_v3v3_32_40 : List LEntry := [
  (-1,1,0,1,1,0,128), (-1,1,0,1,1,1,-104), (-1,1,0,1,1,2,20), (-1,2,0,0,1,0,640), (-1,2,0,0,1,1,-520),
  (-1,2,0,0,1,2,100), (-1,2,0,1,0,0,-128), (-1,2,0,1,0,1,104), (-1,2,0,1,0,2,-20), (0,0,0,1,1,0,-384),
  (0,0,0,1,1,1,288), (0,0,0,1,1,2,-40), (0,1,-1,1,1,0,-512), (0,1,-1,1,1,1,416), (0,1,-1,1,1,2,-80),
  (0,1,0,0,1,0,-128), (0,1,0,0,1,1,-160), (0,1,0,0,1,2,120), (0,1,0,1,0,0,640), (0,1,0,1,0,1,-576),
  (0,1,0,1,0,2,120), (0,1,0,1,1,0,256), (0,1,0,1,1,1,-208), (0,1,0,1,1,2,40), (0,2,-1,0,1,0,-512),
  (0,2,-1,0,1,1,416), (0,2,-1,0,1,2,-80), (0,2,-1,1,0,0,512), (0,2,-1,1,0,1,-416), (0,2,-1,1,0,2,80),
  (0,2,0,-1,1,0,256), (0,2,0,-1,1,1,-128), (0,2,0,0,0,1,-160), (0,2,0,0,0,2,80), (0,2,0,0,1,0,-768),
  (0,2,0,0,1,1,624), (0,2,0,0,1,2,-120), (0,2,0,1,-1,0,-256), (0,2,0,1,-1,1,288), (0,2,0,1,-1,2,-80),
  (0,2,0,1,0,0,-256), (0,2,0,1,0,1,208), (0,2,0,1,0,2,-40), (1,-1,0,1,1,0,128), (1,-1,0,1,1,1,-104),
  (1,-1,0,1,1,2,20), (1,0,-1,1,1,0,512), (1,0,-1,1,1,1,-416), (1,0,-1,1,1,2,80), (1,0,0,0,1,0,128),
  (1,0,0,0,1,1,-104), (1,0,0,0,1,2,20), (1,0,0,1,0,0,-128), (1,0,0,1,0,1,104), (1,0,0,1,0,2,-20),
  (1,0,0,1,1,0,-256), (1,0,0,1,1,1,208), (1,0,0,1,1,2,-40), (1,1,-2,1,1,0,512), (1,1,-2,1,1,1,-416),
  (1,1,-2,1,1,2,80), (1,1,-1,0,1,0,-512), (1,1,-1,0,1,1,416), (1,1,-1,0,1,2,-80), (1,1,-1,1,0,0,-512),
  (1,1,-1,1,0,1,416), (1,1,-1,1,0,2,-80), (1,1,-1,1,1,0,-512), (1,1,-1,1,1,1,416), (1,1,-1,1,1,2,-80),
  (1,1,0,0,0,0,512), (1,1,0,0,0,1,-416), (1,1,0,0,0,2,80), (1,1,0,0,1,0,-256), (1,1,0,0,1,1,208),
  (1,1,0,0,1,2,-40), (1,1,0,1,0,0,-256), (1,1,0,1,0,1,208), (1,1,0,1,0,2,-40), (1,1,0,1,1,0,128),
  (1,1,0,1,1,1,-104), (1,1,0,1,1,2,20), (1,2,-1,0,1,0,512), (1,2,-1,0,1,1,-416), (1,2,-1,0,1,2,80),
  (1,2,-1,1,0,0,-512), (1,2,-1,1,0,1,416), (1,2,-1,1,0,2,-80), (1,2,0,0,0,0,-512), (1,2,0,0,0,1,416),
  (1,2,0,0,0,2,-80), (1,2,0,0,1,0,128), (1,2,0,0,1,1,-104), (1,2,0,0,1,2,20), (1,2,0,1,-1,0,512),
  (1,2,0,1,-1,1,-416), (1,2,0,1,-1,2,80), (1,2,0,1,0,0,384), (1,2,0,1,0,1,-312), (1,2,0,1,0,2,60)]

theorem v3v3_32_40 : same (classVal clsV3V3 inj4 2 (1) 32 40) (litEval lit_v3v3_32_40) = true := by decide +kernel
#print axioms v3v3_32_40

def lit_v3v3_40_48 : List LEntry := [
  (-1,2,0,0,1,0,-128), (-1,2,0,0,1,1,40), (-1,2,0,1,0,0,256), (-1,2,0,1,0,1,-208), (-1,2,0,1,0,2,40),
  (0,0,0,1,1,0,64), (0,0,0,1,1,1,-40), (0,1,-1,1,1,0,128), (0,1,-1,1,1,1,-40), (0,1,0,0,1,1,40),
  (0,1,0,1,0,0,-384), (0,1,0,1,0,1,80), (0,1,0,1,0,2,80), (0,1,0,1,1,0,-128), (0,1,0,1,1,1,40),
  (0,2,-1,0,1,0,128), (0,2,-1,0,1,1,-40), (0,2,-1,1,0,0,-128), (0,2,-1,1,0,1,40), (0,2,0,-1,1,0,-64),
  (0,2,0,0,0,1,40), (0,2,0,0,1,0,128), (0,2,0,0,1,1,-40), (0,2,0,1,-1,0,64), (0,2,0,1,-1,1,-40),
  (0,2,0,1,0,0,-384), (0,2,0,1,0,1,376), (0,2,0,1,0,2,-80), (1,0,-1,1,1,0,-128), (1,0,-1,1,1,1,40),
  (1,0,0,1,0,0,256), (1,0,0,1,0,1,-208), (1,0,0,1,0,2,40), (1,1,-2,1,1,0,-128), (1,1,-2,1,1,1,40),
  (1,1,-1,0,1,0,128), (1,1,-1,0,1,1,-40), (1,1,-1,1,0,0,128), (1,1,-1,1,0,1,-40), (1,1,-1,1,1,0,128),
  (1,1,-1,1,1,1,-40), (1,1,0,0,0,0,-128), (1,1,0,0,0,1,40), (1,1,0,1,0,0,-384), (1,1,0,1,0,1,376),
  (1,1,0,1,0,2,-80), (1,2,-1,0,1,0,-128), (1,2,-1,0,1,1,40), (1,2,-1,1,0,0,128), (1,2,-1,1,0,1,-40),
  (1,2,0,0,0,0,128), (1,2,0,0,0,1,-40), (1,2,0,1,-1,0,-128), (1,2,0,1,-1,1,40), (1,2,0,1,0,0,128),
  (1,2,0,1,0,1,-168), (1,2,0,1,0,2,40)]

theorem v3v3_40_48 : same (classVal clsV3V3 inj4 2 (1) 40 48) (litEval lit_v3v3_40_48) = true := by decide +kernel
#print axioms v3v3_40_48

def lit_v3v3_48_56 : List LEntry := [
  (-1,1,0,1,1,1,-24), (-1,1,0,1,1,2,12), (-1,2,0,0,1,1,8), (-1,2,0,0,1,2,-4), (-1,2,0,1,0,1,-8),
  (-1,2,0,1,0,2,4), (0,0,0,1,1,2,24), (0,1,0,0,1,2,-8), (0,1,0,1,0,2,8), (0,1,0,1,1,1,48),
  (0,1,0,1,1,2,-24), (0,2,0,0,1,1,-16), (0,2,0,0,1,2,8), (0,2,0,1,0,1,16), (0,2,0,1,0,2,-8),
  (1,-1,0,1,1,1,-24), (1,-1,0,1,1,2,12), (1,0,0,0,1,1,8), (1,0,0,0,1,2,-4), (1,0,0,1,0,1,-8),
  (1,0,0,1,0,2,4), (1,0,0,1,1,1,48), (1,0,0,1,1,2,-24), (1,1,0,0,1,1,-16), (1,1,0,0,1,2,8),
  (1,1,0,1,0,1,16), (1,1,0,1,0,2,-8), (1,1,0,1,1,1,-24), (1,1,0,1,1,2,12), (1,2,0,0,1,1,8),
  (1,2,0,0,1,2,-4), (1,2,0,1,0,1,-8), (1,2,0,1,0,2,4)]

theorem v3v3_48_56 : same (classVal clsV3V3 inj4 2 (1) 48 56) (litEval lit_v3v3_48_56) = true := by decide +kernel
#print axioms v3v3_48_56

def lit_v3v3_56_64 : List LEntry := [
  (-1,1,0,1,1,1,-8), (-1,1,0,1,1,2,4), (-1,2,0,0,1,1,-40), (-1,2,0,0,1,2,20), (-1,2,0,1,0,1,8),
  (-1,2,0,1,0,2,-4), (0,0,0,1,1,1,32), (0,0,0,1,1,2,-8), (0,1,-1,1,1,1,32), (0,1,-1,1,1,2,-16),
  (0,1,0,0,1,1,-32), (0,1,0,0,1,2,24), (0,1,0,1,0,1,-64), (0,1,0,1,0,2,24), (0,1,0,1,1,1,-16),
  (0,1,0,1,1,2,8), (0,2,-1,0,1,1,32), (0,2,-1,0,1,2,-16), (0,2,-1,1,0,1,-32), (0,2,-1,1,0,2,16),
  (0,2,0,0,0,1,-32), (0,2,0,0,0,2,16), (0,2,0,0,1,1,48), (0,2,0,0,1,2,-24), (0,2,0,1,-1,1,32),
  (0,2,0,1,-1,2,-16), (0,2,0,1,0,1,16), (0,2,0,1,0,2,-8), (1,-1,0,1,1,1,-8), (1,-1,0,1,1,2,4),
  (1,0,-1,1,1,1,-32), (1,0,-1,1,1,2,16), (1,0,0,0,1,1,-8), (1,0,0,0,1,2,4), (1,0,0,1,0,1,8),
  (1,0,0,1,0,2,-4), (1,0,0,1,1,1,16), (1,0,0,1,1,2,-8), (1,1,-2,1,1,1,-32), (1,1,-2,1,1,2,16),
  (1,1,-1,0,1,1,32), (1,1,-1,0,1,2,-16), (1,1,-1,1,0,1,32), (1,1,-1,1,0,2,-16), (1,1,-1,1,1,1,32),
  (1,1,-1,1,1,2,-16), (1,1,0,0,0,1,-32), (1,1,0,0,0,2,16), (1,1,0,0,1,1,16), (1,1,0,0,1,2,-8),
  (1,1,0,1,0,1,16), (1,1,0,1,0,2,-8), (1,1,0,1,1,1,-8), (1,1,0,1,1,2,4), (1,2,-1,0,1,1,-32),
  (1,2,-1,0,1,2,16), (1,2,-1,1,0,1,32), (1,2,-1,1,0,2,-16), (1,2,0,0,0,1,32), (1,2,0,0,0,2,-16),
  (1,2,0,0,1,1,-8), (1,2,0,0,1,2,4), (1,2,0,1,-1,1,-32), (1,2,0,1,-1,2,16), (1,2,0,1,0,1,-24),
  (1,2,0,1,0,2,12)]

theorem v3v3_56_64 : same (classVal clsV3V3 inj4 2 (1) 56 64) (litEval lit_v3v3_56_64) = true := by decide +kernel
#print axioms v3v3_56_64

def lit_v3v3_64_72 : List LEntry := [
  (-1,1,0,1,1,1,-24), (-1,1,0,1,1,2,12), (-1,2,0,0,1,2,4), (-1,2,0,1,0,1,-8), (-1,2,0,1,0,2,4),
  (0,0,0,1,1,1,-8), (0,0,0,1,1,2,24), (0,1,-1,1,1,1,-8), (0,1,0,0,1,1,8), (0,1,0,0,1,2,8),
  (0,1,0,1,0,1,16), (0,1,0,1,0,2,8), (0,1,0,1,1,1,56), (0,1,0,1,1,2,-24), (0,2,-1,0,1,1,-8),
  (0,2,-1,1,0,1,8), (0,2,0,0,0,1,8), (0,2,0,0,1,1,8), (0,2,0,0,1,2,-8), (0,2,0,1,-1,1,-8),
  (0,2,0,1,0,1,8), (0,2,0,1,0,2,-8), (1,-1,0,1,1,1,-24), (1,-1,0,1,1,2,12), (1,0,-1,1,1,1,8),
  (1,0,0,0,1,1,-8), (1,0,0,0,1,2,4), (1,0,0,1,0,1,-8), (1,0,0,1,0,2,4), (1,0,0,1,1,1,48),
  (1,0,0,1,1,2,-24), (1,1,-2,1,1,1,8), (1,1,-1,0,1,1,-8), (1,1,-1,1,0,1,-8), (1,1,-1,1,1,1,-8),
  (1,1,0,0,0,1,8), (1,1,0,0,1,1,16), (1,1,0,0,1,2,-8), (1,1,0,1,0,1,8), (1,1,0,1,0,2,-8),
  (1,1,0,1,1,1,-24), (1,1,0,1,1,2,12), (1,2,-1,0,1,1,8), (1,2,-1,1,0,1,-8), (1,2,0,0,0,1,-8),
  (1,2,0,0,1,1,-8), (1,2,0,0,1,2,4), (1,2,0,1,-1,1,8), (1,2,0,1,0,2,4)]

theorem v3v3_64_72 : same (classVal clsV3V3 inj4 2 (1) 64 72) (litEval lit_v3v3_64_72) = true := by decide +kernel
#print axioms v3v3_64_72

def lit_v3v3_72_80 : List LEntry := [
  (-1,1,0,1,1,1,-8), (-1,1,0,1,1,2,4), (-1,2,0,0,1,1,-24), (-1,2,0,0,1,2,20), (-1,2,0,1,0,1,8),
  (-1,2,0,1,0,2,-4), (0,0,0,1,1,1,16), (0,0,0,1,1,2,-8), (0,1,-1,1,1,1,16), (0,1,-1,1,1,2,-16),
  (0,1,0,0,1,1,-16), (0,1,0,0,1,2,24), (0,1,0,1,0,1,-32), (0,1,0,1,0,2,24), (0,1,0,1,1,2,8),
  (0,2,-1,0,1,1,16), (0,2,-1,0,1,2,-16), (0,2,-1,1,0,1,-16), (0,2,-1,1,0,2,16), (0,2,0,0,0,1,-16),
  (0,2,0,0,0,2,16), (0,2,0,0,1,1,32), (0,2,0,0,1,2,-24), (0,2,0,1,-1,1,16), (0,2,0,1,-1,2,-16),
  (0,2,0,1,0,2,-8), (1,-1,0,1,1,1,-8), (1,-1,0,1,1,2,4), (1,0,-1,1,1,1,-16), (1,0,-1,1,1,2,16),
  (1,0,0,0,1,1,-8), (1,0,0,0,1,2,4), (1,0,0,1,0,1,8), (1,0,0,1,0,2,-4), (1,0,0,1,1,1,16),
  (1,0,0,1,1,2,-8), (1,1,-2,1,1,1,-16), (1,1,-2,1,1,2,16), (1,1,-1,0,1,1,16), (1,1,-1,0,1,2,-16),
  (1,1,-1,1,0,1,16), (1,1,-1,1,0,2,-16), (1,1,-1,1,1,1,16), (1,1,-1,1,1,2,-16), (1,1,0,0,0,1,-16),
  (1,1,0,0,0,2,16), (1,1,0,0,1,1,16), (1,1,0,0,1,2,-8), (1,1,0,1,0,2,-8), (1,1,0,1,1,1,-8),
  (1,1,0,1,1,2,4), (1,2,-1,0,1,1,-16), (1,2,-1,0,1,2,16), (1,2,-1,1,0,1,16), (1,2,-1,1,0,2,-16),
  (1,2,0,0,0,1,16), (1,2,0,0,0,2,-16), (1,2,0,0,1,1,-8), (1,2,0,0,1,2,4), (1,2,0,1,-1,1,-16),
  (1,2,0,1,-1,2,16), (1,2,0,1,0,1,-8), (1,2,0,1,0,2,12)]

theorem v3v3_72_80 : same (classVal clsV3V3 inj4 2 (1) 72 80) (litEval lit_v3v3_72_80) = true := by decide +kernel
#print axioms v3v3_72_80

def lit_v3v3_80_88 : List LEntry := [
  (-1,1,1,0,1,1,-16), (-1,1,1,0,1,2,8), (-1,2,0,0,1,1,-8), (-1,2,0,1,0,1,-16), (-1,2,0,1,0,2,8),
  (0,0,0,1,1,1,8), (0,0,1,0,1,2,16), (0,1,-1,1,1,1,8), (0,1,0,0,1,1,-8), (0,1,0,1,0,1,-16),
  (0,1,0,1,0,2,16), (0,1,0,1,1,1,-8), (0,1,1,0,1,1,32), (0,1,1,0,1,2,-16), (0,2,-1,0,1,1,8),
  (0,2,-1,1,0,1,-8), (0,2,0,0,0,1,-8), (0,2,0,0,1,1,8), (0,2,0,1,-1,1,8), (0,2,0,1,0,1,40),
  (0,2,0,1,0,2,-16), (1,-1,1,0,1,1,-16), (1,-1,1,0,1,2,8), (1,0,-1,1,1,1,-8), (1,0,0,1,0,1,-16),
  (1,0,0,1,0,2,8), (1,0,1,0,1,1,32), (1,0,1,0,1,2,-16), (1,1,-2,1,1,1,-8), (1,1,-1,0,1,1,8),
  (1,1,-1,1,0,1,8), (1,1,-1,1,1,1,8), (1,1,0,0,0,1,-8), (1,1,0,1,0,1,40), (1,1,0,1,0,2,-16),
  (1,1,1,0,1,1,-16), (1,1,1,0,1,2,8), (1,2,-1,0,1,1,-8), (1,2,-1,1,0,1,8), (1,2,0,0,0,1,8),
  (1,2,0,1,-1,1,-8), (1,2,0,1,0,1,-24), (1,2,0,1,0,2,8)]

theorem v3v3_80_88 : same (classVal clsV3V3 inj4 2 (1) 80 88) (litEval lit_v3v3_80_88) = true := by decide +kernel
#print axioms v3v3_80_88

def lit_v3v3_88_96 : List LEntry := [
  (-1,1,1,0,1,0,384), (-1,1,1,0,1,1,-320), (-1,1,1,0,1,2,64), (0,0,1,0,1,0,-384), (0,0,1,0,1,2,128),
  (0,1,0,0,1,0,-128), (0,1,0,0,1,1,112), (0,1,0,0,1,2,-24), (0,1,1,0,0,0,128), (0,1,1,0,0,1,-112),
  (0,1,1,0,0,2,24), (0,1,1,0,1,0,-768), (0,1,1,0,1,1,640), (0,1,1,0,1,2,-128), (1,-1,1,0,1,0,384),
  (1,-1,1,0,1,1,-320), (1,-1,1,0,1,2,64), (1,0,0,0,1,0,128), (1,0,0,0,1,2,-48), (1,0,1,0,0,0,-128),
  (1,0,1,0,0,2,48), (1,0,1,0,1,0,-768), (1,0,1,0,1,1,640), (1,0,1,0,1,2,-128), (1,1,0,0,1,0,256),
  (1,1,0,0,1,1,-224), (1,1,0,0,1,2,48), (1,1,1,0,0,0,-256), (1,1,1,0,0,1,224), (1,1,1,0,0,2,-48),
  (1,1,1,0,1,0,384), (1,1,1,0,1,1,-320), (1,1,1,0,1,2,64), (2,-1,0,0,1,0,-128), (2,-1,0,0,1,1,112),
  (2,-1,0,0,1,2,-24), (2,-1,1,0,0,0,128), (2,-1,1,0,0,1,-112), (2,-1,1,0,0,2,24), (2,0,0,0,1,0,256),
  (2,0,0,0,1,1,-224), (2,0,0,0,1,2,48), (2,0,1,0,0,0,-256), (2,0,1,0,0,1,224), (2,0,1,0,0,2,-48),
  (2,1,0,0,1,0,-128), (2,1,0,0,1,1,112), (2,1,0,0,1,2,-24), (2,1,1,0,0,0,128), (2,1,1,0,0,1,-112),
  (2,1,1,0,0,2,24)]

theorem v3v3_88_96 : same (classVal clsV3V3 inj4 2 (1) 88 96) (litEval lit_v3v3_88_96) = true := by decide +kernel
#print axioms v3v3_88_96

def lit_v3v3_96_104 : List LEntry := []

theorem v3v3_96_104 : same (classVal clsV3V3 inj4 2 (1) 96 104) (litEval lit_v3v3_96_104) = true := by decide +kernel
#print axioms v3v3_96_104

def lit_v3v3_104_112 : List LEntry := [
  (-1,0,1,1,1,0,-128), (-1,0,1,1,1,1,72), (-1,0,1,1,1,2,-4), (-1,1,0,1,1,0,128), (-1,1,0,1,1,1,-104),
  (-1,1,0,1,1,2,20), (-1,1,1,0,1,0,384), (-1,1,1,0,1,1,-184), (-1,1,1,0,1,2,24), (-1,1,1,1,0,0,128),
  (-1,1,1,1,0,1,-72), (-1,1,1,1,0,2,4), (-1,1,1,1,1,0,-128), (-1,1,1,1,1,1,104), (-1,1,1,1,1,2,-20),
  (0,-1,1,1,1,0,-128), (0,-1,1,1,1,1,72), (0,-1,1,1,1,2,-4), (0,0,0,1,1,0,-128), (0,0,0,1,1,1,-64),
  (0,0,0,1,1,2,44), (0,0,1,0,1,0,-128), (0,0,1,0,1,1,-64), (0,0,1,0,1,2,44), (0,0,1,1,0,0,256),
  (0,0,1,1,0,1,-144), (0,0,1,1,0,2,8), (0,0,1,1,1,0,256), (0,0,1,1,1,1,-16), (0,0,1,1,1,2,-36),
  (0,1,0,0,1,0,-384), (0,1,0,0,1,1,144), (0,1,0,0,1,2,-4), (0,1,0,1,0,0,384), (0,1,0,1,0,1,-144),
  (0,1,0,1,0,2,4), (0,1,0,1,1,0,-256), (0,1,0,1,1,1,208), (0,1,0,1,1,2,-40), (0,1,1,-1,1,0,256),
  (0,1,1,-1,1,1,-72), (0,1,1,0,0,0,-128), (0,1,1,0,0,2,4), (0,1,1,0,1,0,-512), (0,1,1,0,1,1,288),
  (0,1,1,0,1,2,-44), (0,1,1,1,-1,0,-128), (0,1,1,1,-1,1,72), (0,1,1,1,-1,2,-4), (0,1,1,1,0,0,-512),
  (0,1,1,1,0,1,224), (0,1,1,1,0,2,-12), (0,1,1,1,1,0,256), (0,1,1,1,1,1,-208), (0,1,1,1,1,2,40),
  (1,-1,0,1,1,0,384), (1,-1,0,1,1,1,-184), (1,-1,0,1,1,2,24), (1,-1,1,0,1,0,128), (1,-1,1,0,1,1,-104),
  (1,-1,1,0,1,2,20), (1,-1,1,1,0,0,128), (1,-1,1,1,0,1,-72), (1,-1,1,1,0,2,4), (1,-1,1,1,1,0,-128),
  (1,-1,1,1,1,1,104), (1,-1,1,1,1,2,-20), (1,0,-1,1,1,0,256), (1,0,-1,1,1,1,-72), (1,0,0,0,1,0,-384),
  (1,0,0,0,1,1,144), (1,0,0,0,1,2,-4), (1,0,0,1,0,0,-128), (1,0,0,1,0,2,4), (1,0,0,1,1,0,-512),
  (1,0,0,1,1,1,288), (1,0,0,1,1,2,-44), (1,0,1,0,0,0,384), (1,0,1,0,0,1,-144), (1,0,1,0,0,2,4),
  (1,0,1,0,1,0,-256), (1,0,1,0,1,1,208), (1,0,1,0,1,2,-40), (1,0,1,1,-1,0,-128), (1,0,1,1,-1,1,72),
  (1,0,1,1,-1,2,-4), (1,0,1,1,0,0,-512), (1,0,1,1,0,1,224), (1,0,1,1,0,2,-12), (1,0,1,1,1,0,256),
  (1,0,1,1,1,1,-208), (1,0,1,1,1,2,40), (1,1,0,0,1,0,384), (1,1,0,0,1,1,-144), (1,1,0,0,1,2,4),
  (1,1,0,1,0,0,-384), (1,1,0,1,0,1,144), (1,1,0,1,0,2,-4), (1,1,0,1,1,0,128), (1,1,0,1,1,1,-104),
  (1,1,0,1,1,2,20), (1,1,1,0,0,0,-384), (1,1,1,0,0,1,144), (1,1,1,0,0,2,-4), (1,1,1,0,1,0,128),
  (1,1,1,0,1,1,-104), (1,1,1,0,1,2,20), (1,1,1,1,-1,0,384), (1,1,1,1,-1,1,-144), (1,1,1,1,-1,2,4),
  (1,1,1,1,0,0,384), (1,1,1,1,0,1,-152), (1,1,1,1,0,2,8), (1,1,1,1,1,0,-128), (1,1,1,1,1,1,104),
  (1,1,1,1,1,2,-20)]

theorem v3v3_104_112 : same (classVal clsV3V3 inj4 2 (1) 104 112) (litEval lit_v3v3_104_112) = true := by decide +kernel
#print axioms v3v3_104_112

def lit_v3v3_112_120 : List LEntry := [
  (-1,0,1,1,1,0,-64), (-1,0,1,1,1,1,40), (-1,0,1,1,1,2,-4), (-1,1,0,1,1,1,-8), (-1,1,0,1,1,2,4),
  (-1,1,1,0,1,0,64), (-1,1,1,0,1,1,24), (-1,1,1,0,1,2,8), (-1,1,1,1,0,0,64), (-1,1,1,1,0,1,-40),
  (-1,1,1,1,0,2,4), (-1,1,1,1,1,1,8), (-1,1,1,1,1,2,-4), (0,-1,1,1,1,1,8), (0,-1,1,1,1,2,-4),
  (0,0,0,1,1,1,-64), (0,0,0,1,1,2,12), (0,0,1,0,1,0,-128), (0,0,1,0,1,2,12), (0,0,1,1,0,1,-16),
  (0,0,1,1,0,2,8), (0,0,1,1,1,0,128), (0,0,1,1,1,1,-16), (0,0,1,1,1,2,-4), (0,1,0,0,1,0,-256),
  (0,1,0,0,1,1,80), (0,1,0,0,1,2,-4), (0,1,0,1,0,0,128), (0,1,0,1,0,1,-16), (0,1,0,1,0,2,4),
  (0,1,0,1,1,1,16), (0,1,0,1,1,2,-8), (0,1,1,-1,1,0,128), (0,1,1,-1,1,1,-8), (0,1,1,0,0,1,-64),
  (0,1,1,0,0,2,4), (0,1,1,0,1,0,-128), (0,1,1,0,1,1,32), (0,1,1,0,1,2,-12), (0,1,1,1,-1,1,8),
  (0,1,1,1,-1,2,-4), (0,1,1,1,0,0,-256), (0,1,1,1,0,1,96), (0,1,1,1,0,2,-12), (0,1,1,1,1,1,-16),
  (0,1,1,1,1,2,8), (1,-1,0,1,1,0,256), (1,-1,0,1,1,1,-104), (1,-1,0,1,1,2,8), (1,-1,1,0,1,1,-8),
  (1,-1,1,0,1,2,4), (1,-1,1,1,0,1,-8), (1,-1,1,1,0,2,4), (1,-1,1,1,1,1,8), (1,-1,1,1,1,2,-4),
  (1,0,-1,1,1,0,192), (1,0,-1,1,1,1,-56), (1,0,0,0,1,0,-256), (1,0,0,0,1,1,96), (1,0,0,0,1,2,-4),
  (1,0,0,1,0,0,-256), (1,0,0,1,0,1,80), (1,0,0,1,0,2,4), (1,0,0,1,1,0,-256), (1,0,0,1,1,1,112),
  (1,0,0,1,1,2,-12), (1,0,1,0,0,0,256), (1,0,1,0,0,1,-96), (1,0,1,0,0,2,4), (1,0,1,0,1,1,16),
  (1,0,1,0,1,2,-8), (1,0,1,1,-1,0,64), (1,0,1,1,-1,1,-24), (1,0,1,1,-1,2,-4), (1,0,1,1,0,0,-256),
  (1,0,1,1,0,1,112), (1,0,1,1,0,2,-12), (1,0,1,1,1,1,-16), (1,0,1,1,1,2,8), (1,1,-1,0,1,0,64),
  (1,1,-1,0,1,1,-32), (1,1,-1,1,0,0,-64), (1,1,-1,1,0,1,32), (1,1,0,0,0,0,-128), (1,1,0,0,0,1,64),
  (1,1,0,0,1,0,256), (1,1,0,0,1,1,-96), (1,1,0,0,1,2,4), (1,1,0,1,-1,0,128), (1,1,0,1,-1,1,-64),
  (1,1,0,1,0,0,-128), (1,1,0,1,0,1,32), (1,1,0,1,0,2,-4), (1,1,0,1,1,1,-8), (1,1,0,1,1,2,4),
  (1,1,1,0,-1,0,64), (1,1,1,0,-1,1,-32), (1,1,1,0,0,0,-256), (1,1,1,0,0,1,96), (1,1,1,0,0,2,-4),
  (1,1,1,0,1,1,-8), (1,1,1,0,1,2,4), (1,1,1,1,-2,0,-64), (1,1,1,1,-2,1,32), (1,1,1,1,-1,0,128),
  (1,1,1,1,-1,1,-32), (1,1,1,1,-1,2,4), (1,1,1,1,0,0,256), (1,1,1,1,0,1,-104), (1,1,1,1,0,2,8),
  (1,1,1,1,1,1,8), (1,1,1,1,1,2,-4)]

theorem v3v3_112_120 : same (classVal clsV3V3 inj4 2 (1) 112 120) (litEval lit_v3v3_112_120) = true := by decide +kernel
#print axioms v3v3_112_120

def lit_v3v3_120_128 : List LEntry := [
  (-1,0,1,1,1,2,-4), (-1,1,1,0,1,0,320), (-1,1,1,0,1,1,-96), (-1,1,1,0,1,2,4), (-1,1,1,1,0,2,4),
  (0,-1,1,1,1,0,-192), (0,-1,1,1,1,1,104), (0,-1,1,1,1,2,-4), (0,0,0,1,1,0,-320), (0,0,0,1,1,1,72),
  (0,0,0,1,1,2,24), (0,0,1,0,1,0,-128), (0,0,1,0,1,1,-32), (0,0,1,0,1,2,24), (0,0,1,1,0,0,320),
  (0,0,1,1,0,1,-168), (0,0,1,1,0,2,8), (0,0,1,1,1,0,384), (0,0,1,1,1,1,-112), (0,0,1,1,1,2,-16),
  (0,1,-1,1,1,0,128), (0,1,-1,1,1,1,-104), (0,1,-1,1,1,2,20), (0,1,0,0,1,0,-192), (0,1,0,0,1,1,8),
  (0,1,0,0,1,2,16), (0,1,0,1,0,0,320), (0,1,0,1,0,1,-72), (0,1,0,1,0,2,-16), (0,1,0,1,1,0,-256),
  (0,1,0,1,1,1,208), (0,1,0,1,1,2,-40), (0,1,1,-1,1,0,192), (0,1,1,-1,1,1,-32), (0,1,1,0,0,0,-320),
  (0,1,1,0,0,1,136), (0,1,1,0,0,2,-16), (0,1,1,0,1,0,-384), (0,1,1,0,1,1,176), (0,1,1,0,1,2,-24),
  (0,1,1,1,-1,0,-128), (0,1,1,1,-1,1,64), (0,1,1,1,-1,2,-4), (0,1,1,1,0,0,-384), (0,1,1,1,0,1,112),
  (0,1,1,1,0,2,8), (0,1,1,1,1,0,128), (0,1,1,1,1,1,-104), (0,1,1,1,1,2,20), (1,-1,0,1,1,0,384),
  (1,-1,0,1,1,1,-192), (1,-1,0,1,1,2,24), (1,-1,1,0,1,0,128), (1,-1,1,0,1,1,-104), (1,-1,1,0,1,2,20),
  (1,-1,1,1,0,0,192), (1,-1,1,1,0,1,-104), (1,-1,1,1,0,2,4), (1,-1,1,1,1,0,-128), (1,-1,1,1,1,1,104),
  (1,-1,1,1,1,2,-20), (1,0,-1,1,1,0,320), (1,0,-1,1,1,1,-152), (1,0,-1,1,1,2,20), (1,0,0,0,1,0,-256),
  (1,0,0,0,1,1,48), (1,0,0,0,1,2,16), (1,0,0,1,0,1,-16), (1,0,0,1,0,2,-16), (1,0,0,1,1,0,-640),
  (1,0,0,1,1,1,400), (1,0,0,1,1,2,-64), (1,0,1,0,0,0,256), (1,0,1,0,0,1,-48), (1,0,1,0,0,2,-16),
  (1,0,1,0,1,0,-256), (1,0,1,0,1,1,208), (1,0,1,0,1,2,-40), (1,0,1,1,-1,0,-320), (1,0,1,1,-1,1,168),
  (1,0,1,1,-1,2,-4), (1,0,1,1,0,0,-512), (1,0,1,1,0,1,192), (1,0,1,1,0,2,8), (1,0,1,1,1,0,256),
  (1,0,1,1,1,1,-208), (1,0,1,1,1,2,40), (1,1,-1,0,1,0,-128), (1,1,-1,0,1,1,64), (1,1,-1,1,0,0,128),
  (1,1,-1,1,0,1,-64), (1,1,-1,1,1,0,-128), (1,1,-1,1,1,1,104), (1,1,-1,1,1,2,-20), (1,1,0,0,0,0,256),
  (1,1,0,0,0,1,-128), (1,1,0,0,1,0,256), (1,1,0,0,1,1,-48), (1,1,0,0,1,2,-16), (1,1,0,1,-1,0,-256),
  (1,1,0,1,-1,1,128), (1,1,0,1,0,0,-384), (1,1,0,1,0,1,112), (1,1,0,1,0,2,16), (1,1,0,1,1,0,256),
  (1,1,0,1,1,1,-208), (1,1,0,1,1,2,40), (1,1,1,0,-1,0,-128), (1,1,1,0,-1,1,64), (1,1,1,0,0,0,-256),
  (1,1,1,0,0,1,48), (1,1,1,0,0,2,16), (1,1,1,0,1,0,128), (1,1,1,0,1,1,-104), (1,1,1,0,1,2,20),
  (1,1,1,1,-2,0,128), (1,1,1,1,-2,1,-64), (1,1,1,1,-1,0,512), (1,1,1,1,-1,1,-216), (1,1,1,1,-1,2,4),
  (1,1,1,1,0,0,320), (1,1,1,1,0,1,-88), (1,1,1,1,0,2,-12), (1,1,1,1,1,0,-128), (1,1,1,1,1,1,104),
  (1,1,1,1,1,2,-20)]

theorem v3v3_120_128 : same (classVal clsV3V3 inj4 2 (1) 120 128) (litEval lit_v3v3_120_128) = true := by decide +kernel
#print axioms v3v3_120_128

def lit_v3v3_128_136 : List LEntry := [
  (-1,0,1,1,1,0,-32), (-1,0,1,1,1,1,16), (-1,0,1,1,1,2,-4), (-1,1,1,0,1,0,96), (-1,1,1,0,1,1,-32),
  (-1,1,1,0,1,2,4), (-1,1,1,1,0,0,32), (-1,1,1,1,0,1,-16), (-1,1,1,1,0,2,4), (0,-1,1,1,1,0,-64),
  (0,-1,1,1,1,1,40), (0,-1,1,1,1,2,-4), (0,0,0,1,1,0,-64), (0,0,0,1,1,1,8), (0,0,0,1,1,2,8),
  (0,0,1,0,1,1,-32), (0,0,1,0,1,2,-8), (0,0,1,1,0,0,128), (0,0,1,1,0,1,-72), (0,0,1,1,0,2,8),
  (0,0,1,1,1,0,128), (0,0,1,1,1,1,-48), (0,1,-1,1,1,1,-8), (0,1,-1,1,1,2,4), (0,1,0,0,1,0,-64),
  (0,1,0,0,1,1,8), (0,1,0,1,0,0,128), (0,1,0,1,0,1,-40), (0,1,0,1,1,1,16), (0,1,0,1,1,2,-8),
  (0,1,1,-1,1,0,64), (0,1,1,-1,1,2,16), (0,1,1,0,0,0,-64), (0,1,1,0,0,1,8), (0,1,1,0,1,0,-128),
  (0,1,1,0,1,1,48), (0,1,1,0,1,2,-8), (0,1,1,1,-1,0,-64), (0,1,1,1,-1,1,32), (0,1,1,1,-1,2,-4),
  (0,1,1,1,0,0,-192), (0,1,1,1,0,1,80), (0,1,1,1,0,2,-8), (0,1,1,1,1,1,-8), (0,1,1,1,1,2,4),
  (1,-1,0,1,1,0,128), (1,-1,0,1,1,1,-48), (1,-1,0,1,1,2,8), (1,-1,1,0,1,1,-8), (1,-1,1,0,1,2,4),
  (1,-1,1,1,0,0,64), (1,-1,1,1,0,1,-40), (1,-1,1,1,0,2,4), (1,-1,1,1,1,1,8), (1,-1,1,1,1,2,-4),
  (1,0,-1,1,1,0,96), (1,0,-1,1,1,1,-24), (1,0,-1,1,1,2,4), (1,0,0,0,1,0,-128), (1,0,0,0,1,1,32),
  (1,0,0,0,1,2,16), (1,0,0,1,0,1,-32), (1,0,0,1,1,0,-128), (1,0,0,1,1,1,64), (1,0,0,1,1,2,-16),
  (1,0,1,-1,1,2,-16), (1,0,1,0,0,0,128), (1,0,1,0,0,1,-32), (1,0,1,0,0,2,32), (1,0,1,0,1,1,16),
  (1,0,1,0,1,2,8), (1,0,1,1,-1,0,-96), (1,0,1,1,-1,1,56), (1,0,1,1,-1,2,-4), (1,0,1,1,0,0,-256),
  (1,0,1,1,0,1,112), (1,0,1,1,0,2,-8), (1,0,1,1,1,1,-16), (1,0,1,1,1,2,8), (1,1,-1,0,1,0,-32),
  (1,1,-1,0,1,1,16), (1,1,-1,1,0,0,32), (1,1,-1,1,0,1,-16), (1,1,-1,1,1,1,8), (1,1,-1,1,1,2,-4),
  (1,1,0,-1,1,2,-16), (1,1,0,0,0,0,64), (1,1,0,0,0,1,-32), (1,1,0,0,0,2,16), (1,1,0,0,1,0,128),
  (1,1,0,0,1,1,-32), (1,1,0,1,-1,0,-64), (1,1,0,1,-1,1,32), (1,1,0,1,0,0,-192), (1,1,0,1,0,1,64),
  (1,1,0,1,1,1,-16), (1,1,0,1,1,2,8), (1,1,1,-2,1,2,16), (1,1,1,-1,0,2,-16), (1,1,1,-1,1,2,-16),
  (1,1,1,0,-1,0,-32), (1,1,1,0,-1,1,16), (1,1,1,0,0,0,-128), (1,1,1,0,0,1,32), (1,1,1,0,0,2,-16),
  (1,1,1,0,1,1,-8), (1,1,1,0,1,2,4), (1,1,1,1,-2,0,32), (1,1,1,1,-2,1,-16), (1,1,1,1,-1,0,192),
  (1,1,1,1,-1,1,-72), (1,1,1,1,-1,2,4), (1,1,1,1,0,0,192), (1,1,1,1,0,1,-72), (1,1,1,1,0,2,4),
  (1,1,1,1,1,1,8), (1,1,1,1,1,2,-4), (2,-1,0,0,1,2,16), (2,0,0,-1,1,2,-16), (2,0,0,0,0,2,16),
  (2,0,0,0,1,2,-16), (2,0,1,-1,0,2,16), (2,0,1,0,-1,2,-16), (2,0,1,0,0,2,-16), (2,1,0,-1,1,2,16),
  (2,1,0,0,0,2,-16), (2,1,1,-1,0,2,-16), (2,1,1,0,-1,2,16), (2,1,1,0,0,2,16)]

theorem v3v3_128_136 : same (classVal clsV3V3 inj4 2 (1) 128 136) (litEval lit_v3v3_128_136) = true := by decide +kernel
#print axioms v3v3_128_136

def lit_v3v3_136_144 : List LEntry := [
  (0,0,1,0,1,0,-128), (0,0,1,0,1,1,224), (0,0,1,0,1,2,-80), (0,1,1,-1,1,0,256), (0,1,1,-1,1,1,-352),
  (0,1,1,-1,1,2,80), (1,0,0,0,1,1,-96), (1,0,0,0,1,2,80), (1,0,1,-1,1,0,-256), (1,0,1,-1,1,1,352),
  (1,0,1,-1,1,2,-80), (1,0,1,0,0,0,256), (1,0,1,0,0,1,-448), (1,0,1,0,0,2,160), (1,0,1,0,1,0,256),
  (1,0,1,0,1,1,-352), (1,0,1,0,1,2,80), (1,1,0,-1,1,0,-256), (1,1,0,-1,1,1,352), (1,1,0,-1,1,2,-80),
  (1,1,0,0,0,0,256), (1,1,0,0,0,1,-352), (1,1,0,0,0,2,80), (1,1,1,-2,1,0,256), (1,1,1,-2,1,1,-352),
  (1,1,1,-2,1,2,80), (1,1,1,-1,0,0,-256), (1,1,1,-1,0,1,352), (1,1,1,-1,0,2,-80), (1,1,1,-1,1,0,-256),
  (1,1,1,-1,1,1,352), (1,1,1,-1,1,2,-80), (1,1,1,0,0,0,-256), (1,1,1,0,0,1,352), (1,1,1,0,0,2,-80),
  (2,-1,0,0,1,0,256), (2,-1,0,0,1,1,-352), (2,-1,0,0,1,2,80), (2,0,-1,0,1,0,128), (2,0,-1,0,1,1,-128),
  (2,0,0,-1,1,0,-256), (2,0,0,-1,1,1,352), (2,0,0,-1,1,2,-80), (2,0,0,0,0,1,-96), (2,0,0,0,0,2,80),
  (2,0,0,0,1,0,-256), (2,0,0,0,1,1,352), (2,0,0,0,1,2,-80), (2,0,1,-1,0,0,256), (2,0,1,-1,0,1,-352),
  (2,0,1,-1,0,2,80), (2,0,1,0,-1,0,-128), (2,0,1,0,-1,1,224), (2,0,1,0,-1,2,-80), (2,0,1,0,0,0,-256),
  (2,0,1,0,0,1,352), (2,0,1,0,0,2,-80), (2,1,0,-1,1,0,256), (2,1,0,-1,1,1,-352), (2,1,0,-1,1,2,80),
  (2,1,0,0,0,0,-256), (2,1,0,0,0,1,352), (2,1,0,0,0,2,-80), (2,1,1,-1,0,0,-256), (2,1,1,-1,0,1,352),
  (2,1,1,-1,0,2,-80), (2,1,1,0,-1,0,256), (2,1,1,0,-1,1,-352), (2,1,1,0,-1,2,80), (2,1,1,0,0,0,256),
  (2,1,1,0,0,1,-352), (2,1,1,0,0,2,80)]

theorem v3v3_136_144 : same (classVal clsV3V3 inj4 2 (1) 136 144) (litEval lit_v3v3_136_144) = true := by decide +kernel
#print axioms v3v3_136_144

def lit_v3v3_144_152 : List LEntry := []

theorem v3v3_144_152 : same (classVal clsV3V3 inj4 2 (1) 144 152) (litEval lit_v3v3_144_152) = true := by decide +kernel
#print axioms v3v3_144_152

def lit_v3v3_152_160 : List LEntry := [
  (-1,0,1,1,1,0,64), (-1,0,1,1,1,1,-32), (-1,1,1,0,1,0,128), (-1,1,1,0,1,1,-48), (-1,1,1,1,0,0,-64),
  (-1,1,1,1,0,1,32), (0,0,0,1,1,0,-128), (0,0,0,1,1,1,32), (0,0,1,0,1,1,-32), (0,0,1,1,0,0,-128),
  (0,0,1,1,0,1,64), (0,0,1,1,1,1,32), (0,1,0,0,1,0,-128), (0,1,0,0,1,1,48), (0,1,0,1,0,0,128),
  (0,1,0,1,0,1,-48), (0,1,1,-1,1,0,128), (0,1,1,-1,1,1,-48), (0,1,1,0,0,0,-256), (0,1,1,0,0,1,112),
  (0,1,1,0,1,0,-128), (0,1,1,0,1,1,48), (0,1,1,1,-1,0,128), (0,1,1,1,-1,1,-64), (0,1,1,1,0,1,-16),
  (1,-1,0,1,1,0,-64), (1,-1,0,1,1,1,80), (1,0,-1,1,1,0,64), (1,0,0,0,1,0,-128), (1,0,0,0,1,1,32),
  (1,0,0,1,0,1,-32), (1,0,0,1,1,1,-32), (1,0,1,0,0,1,32), (1,0,1,1,-1,0,64), (1,0,1,1,-1,1,-32),
  (1,0,1,1,0,1,-32), (1,1,0,-1,1,0,64), (1,1,0,-1,1,1,-32), (1,1,0,0,0,0,-128), (1,1,0,0,0,1,64),
  (1,1,0,0,1,0,128), (1,1,0,0,1,1,-48), (1,1,0,1,-1,0,64), (1,1,0,1,-1,1,-32), (1,1,0,1,0,0,-128),
  (1,1,0,1,0,1,48), (1,1,1,-1,0,0,-64), (1,1,1,-1,0,1,32), (1,1,1,0,-1,0,128), (1,1,1,0,-1,1,-64),
  (1,1,1,0,0,1,-16), (1,1,1,1,-2,0,-64), (1,1,1,1,-2,1,32), (1,1,1,1,-1,1,16), (1,1,1,1,0,0,64),
  (1,1,1,1,0,1,-16)]

theorem v3v3_152_160 : same (classVal clsV3V3 inj4 2 (1) 152 160) (litEval lit_v3v3_152_160) = true := by decide +kernel
#print axioms v3v3_152_160

def lit_v3v3_160_168 : List LEntry := [
  (-1,0,1,1,1,0,-64), (-1,0,1,1,1,1,32), (-1,1,1,0,1,0,384), (-1,1,1,0,1,1,-176), (-1,1,1,1,0,0,64),
  (-1,1,1,1,0,1,-32), (0,0,0,1,1,0,-384), (0,0,0,1,1,1,176), (0,0,0,1,1,2,-16), (0,0,1,0,1,0,-512),
  (0,0,1,0,1,1,240), (0,0,1,0,1,2,-16), (0,0,1,1,0,0,128), (0,0,1,1,0,1,-64), (0,0,1,1,1,0,512),
  (0,0,1,1,1,1,-240), (0,0,1,1,1,2,16), (0,1,0,0,1,0,-256), (0,1,0,0,1,1,96), (0,1,0,0,1,2,16),
  (0,1,0,1,0,0,512), (0,1,0,1,0,1,-256), (0,1,0,1,0,2,16), (0,1,1,-1,1,0,512), (0,1,1,-1,1,1,-256),
  (0,1,1,-1,1,2,16), (0,1,1,0,0,0,-128), (0,1,1,0,0,1,32), (0,1,1,0,0,2,16), (0,1,1,0,1,0,-512),
  (0,1,1,0,1,1,256), (0,1,1,0,1,2,-16), (0,1,1,1,-1,0,-128), (0,1,1,1,-1,1,64), (0,1,1,1,0,0,-640),
  (0,1,1,1,0,1,320), (0,1,1,1,0,2,-16), (1,-1,0,1,1,0,320), (1,-1,0,1,1,1,-112), (1,0,-1,1,1,0,448),
  (1,0,-1,1,1,1,-208), (1,0,-1,1,1,2,16), (1,0,0,0,1,0,-128), (1,0,0,0,1,1,16), (1,0,0,0,1,2,16),
  (1,0,0,1,0,0,-256), (1,0,0,1,0,1,80), (1,0,0,1,0,2,16), (1,0,0,1,1,0,-512), (1,0,0,1,1,1,240),
  (1,0,0,1,1,2,-16), (1,0,1,0,0,0,512), (1,0,1,0,0,1,-240), (1,0,1,0,0,2,16), (1,0,1,1,-1,0,-64),
  (1,0,1,1,-1,1,32), (1,0,1,1,0,0,-512), (1,0,1,1,0,1,240), (1,0,1,1,0,2,-16), (1,1,-1,0,1,0,-128),
  (1,1,-1,0,1,1,80), (1,1,-1,0,1,2,-16), (1,1,-1,1,0,0,128), (1,1,-1,1,0,1,-80), (1,1,-1,1,0,2,16),
  (1,1,0,-1,1,0,-192), (1,1,0,-1,1,1,112), (1,1,0,-1,1,2,-16), (1,1,0,0,0,0,384), (1,1,0,0,0,1,-224),
  (1,1,0,0,0,2,32), (1,1,0,0,1,0,512), (1,1,0,0,1,1,-256), (1,1,0,0,1,2,16), (1,1,0,1,-1,0,-192),
  (1,1,0,1,-1,1,112), (1,1,0,1,-1,2,-16), (1,1,0,1,0,0,-768), (1,1,0,1,0,1,416), (1,1,0,1,0,2,-48),
  (1,1,1,-1,0,0,192), (1,1,1,-1,0,1,-112), (1,1,1,-1,0,2,16), (1,1,1,0,-1,0,-256), (1,1,1,0,-1,1,144),
  (1,1,1,0,-1,2,-16), (1,1,1,0,0,0,-896), (1,1,1,0,0,1,480), (1,1,1,0,0,2,-48), (1,1,1,1,-2,0,64),
  (1,1,1,1,-2,1,-32), (1,1,1,1,-1,0,640), (1,1,1,1,-1,1,-320), (1,1,1,1,-1,2,16), (1,1,1,1,0,0,704),
  (1,1,1,1,0,1,-368), (1,1,1,1,0,2,32)]

theorem v3v3_160_168 : same (classVal clsV3V3 inj4 2 (1) 160 168) (litEval lit_v3v3_160_168) = true := by decide +kernel
#print axioms v3v3_160_168

def lit_v3v3_168_176 : List LEntry := [
  (-1,0,1,1,1,1,8), (-1,1,1,0,1,0,320), (-1,1,1,0,1,1,-88), (-1,1,1,1,0,1,-8), (0,0,0,1,1,0,-384),
  (0,0,0,1,1,1,112), (0,0,0,1,1,2,-16), (0,0,1,0,1,0,-384), (0,0,1,0,1,1,128), (0,0,1,0,1,2,-16),
  (0,0,1,1,0,1,-16), (0,0,1,1,1,0,384), (0,0,1,1,1,1,-128), (0,0,1,1,1,2,16), (0,1,0,0,1,0,-128),
  (0,1,0,0,1,1,-32), (0,1,0,0,1,2,16), (0,1,0,1,0,0,384), (0,1,0,1,0,1,-128), (0,1,0,1,0,2,16),
  (0,1,1,-1,1,0,512), (0,1,1,-1,1,1,-208), (0,1,1,-1,1,2,16), (0,1,1,0,0,0,-256), (0,1,1,0,0,1,32),
  (0,1,1,0,0,2,16), (0,1,1,0,1,0,-512), (0,1,1,0,1,1,208), (0,1,1,0,1,2,-16), (0,1,1,1,-1,1,16),
  (0,1,1,1,0,0,-384), (0,1,1,1,0,1,144), (0,1,1,1,0,2,-16), (1,-1,0,1,1,0,192), (1,0,-1,1,1,0,384),
  (1,0,-1,1,1,1,-120), (1,0,-1,1,1,2,16), (1,0,0,0,1,0,-256), (1,0,0,0,1,1,32), (1,0,0,0,1,2,16),
  (1,0,0,1,0,1,-112), (1,0,0,1,0,2,16), (1,0,0,1,1,0,-384), (1,0,0,1,1,1,128), (1,0,0,1,1,2,-16),
  (1,0,1,0,0,0,384), (1,0,1,0,0,1,-128), (1,0,1,0,0,2,16), (1,0,1,1,-1,1,8), (1,0,1,1,0,0,-384),
  (1,0,1,1,0,1,128), (1,0,1,1,0,2,-16), (1,1,-1,0,1,0,-192), (1,1,-1,0,1,1,120), (1,1,-1,0,1,2,-16),
  (1,1,-1,1,0,0,192), (1,1,-1,1,0,1,-120), (1,1,-1,1,0,2,16), (1,1,0,-1,1,0,-64), (1,1,0,-1,1,1,48),
  (1,1,0,-1,1,2,-16), (1,1,0,0,0,0,256), (1,1,0,0,0,1,-176), (1,1,0,0,0,2,32), (1,1,0,0,1,0,512),
  (1,1,0,0,1,1,-208), (1,1,0,0,1,2,16), (1,1,0,1,-1,0,-192), (1,1,0,1,-1,1,128), (1,1,0,1,-1,2,-16),
  (1,1,0,1,0,0,-768), (1,1,0,1,0,1,368), (1,1,0,1,0,2,-48), (1,1,1,-1,0,0,64), (1,1,1,-1,0,1,-48),
  (1,1,1,-1,0,2,16), (1,1,1,0,-1,0,-64), (1,1,1,0,-1,1,56), (1,1,1,0,-1,2,-16), (1,1,1,0,0,0,-640),
  (1,1,1,0,0,1,304), (1,1,1,0,0,2,-48), (1,1,1,1,-2,1,-8), (1,1,1,1,-1,0,384), (1,1,1,1,-1,1,-144),
  (1,1,1,1,-1,2,16), (1,1,1,1,0,0,576), (1,1,1,1,0,1,-256), (1,1,1,1,0,2,32)]

theorem v3v3_168_176 : same (classVal clsV3V3 inj4 2 (1) 168 176) (litEval lit_v3v3_168_176) = true := by decide +kernel
#print axioms v3v3_168_176

def lit_v3v3_176_184 : List LEntry := [
  (-1,0,1,1,1,0,-64), (-1,0,1,1,1,1,40), (-1,1,1,0,1,0,128), (-1,1,1,0,1,1,-64), (-1,1,1,0,1,2,4),
  (-1,1,1,1,0,0,64), (-1,1,1,1,0,1,-40), (0,0,0,1,1,1,-32), (0,0,1,0,1,0,-128), (0,0,1,0,1,1,64),
  (0,0,1,0,1,2,8), (0,0,1,1,0,0,128), (0,0,1,1,0,1,-80), (0,0,1,1,1,0,128), (0,0,1,1,1,1,-48),
  (0,1,0,0,1,0,-128), (0,1,0,0,1,1,40), (0,1,0,0,1,2,4), (0,1,0,1,0,0,128), (0,1,0,1,0,1,-48),
  (0,1,1,-1,1,0,128), (0,1,1,-1,1,1,-80), (0,1,1,0,0,1,-8), (0,1,1,0,0,2,-4), (0,1,1,0,1,0,-128),
  (0,1,1,0,1,1,80), (0,1,1,0,1,2,-8), (0,1,1,1,-1,0,-128), (0,1,1,1,-1,1,80), (0,1,1,1,0,0,-256),
  (0,1,1,1,0,1,128), (1,-1,0,1,1,0,64), (1,-1,1,0,1,1,-8), (1,-1,1,0,1,2,4), (1,0,-1,1,1,0,64),
  (1,0,-1,1,1,1,-8), (1,0,0,0,1,1,-32), (1,0,0,0,1,2,8), (1,0,0,1,0,0,-128), (1,0,0,1,0,1,32),
  (1,0,0,1,1,0,-128), (1,0,0,1,1,1,48), (1,0,1,-1,1,1,16), (1,0,1,0,0,0,128), (1,0,1,0,0,1,-80),
  (1,0,1,0,0,2,-8), (1,0,1,0,1,2,-8), (1,0,1,1,-1,0,-64), (1,0,1,1,-1,1,40), (1,0,1,1,0,0,-128),
  (1,0,1,1,0,1,48), (1,1,-1,0,1,1,8), (1,1,-1,1,0,1,-8), (1,1,0,-1,1,0,-64), (1,1,0,-1,1,1,48),
  (1,1,0,0,0,0,128), (1,1,0,0,0,1,-96), (1,1,0,0,1,0,128), (1,1,0,0,1,1,-48), (1,1,0,0,1,2,-8),
  (1,1,0,1,-1,0,-64), (1,1,0,1,-1,1,48), (1,1,0,1,0,0,-128), (1,1,0,1,0,1,64), (1,1,1,-2,1,1,-16),
  (1,1,1,-1,0,0,64), (1,1,1,-1,0,1,-16), (1,1,1,-1,1,1,16), (1,1,1,0,-1,0,-128), (1,1,1,0,-1,1,72),
  (1,1,1,0,0,0,-256), (1,1,1,0,0,1,128), (1,1,1,0,0,2,8), (1,1,1,0,1,1,-8), (1,1,1,0,1,2,4),
  (1,1,1,1,-2,0,64), (1,1,1,1,-2,1,-40), (1,1,1,1,-1,0,256), (1,1,1,1,-1,1,-128), (1,1,1,1,0,0,192),
  (1,1,1,1,0,1,-96), (2,-1,0,0,1,1,-24), (2,-1,0,0,1,2,4), (2,-1,1,0,0,1,8), (2,-1,1,0,0,2,-4),
  (2,0,0,-1,1,1,16), (2,0,0,0,0,1,-16), (2,0,0,0,1,1,32), (2,0,0,0,1,2,-8), (2,0,1,-1,0,1,-16),
  (2,0,1,0,-1,1,16), (2,0,1,0,0,2,8), (2,1,0,-1,1,1,-16), (2,1,0,0,0,1,16), (2,1,0,0,1,1,-8),
  (2,1,0,0,1,2,4), (2,1,1,-1,0,1,16), (2,1,1,0,-1,1,-16), (2,1,1,0,0,1,-8), (2,1,1,0,0,2,-4)]

theorem v3v3_176_184 : same (classVal clsV3V3 inj4 2 (1) 176 184) (litEval lit_v3v3_176_184) = true := by decide +kernel
#print axioms v3v3_176_184

def lit_v3v3_184_192 : List LEntry := [
  (-1,1,1,0,1,0,128), (-1,1,1,0,1,1,-104), (-1,1,1,0,1,2,20), (0,0,1,0,1,0,-192), (0,0,1,0,1,1,32),
  (0,0,1,0,1,2,40), (0,1,0,0,1,0,384), (0,1,0,0,1,1,-328), (0,1,0,0,1,2,68), (0,1,1,-1,1,0,128),
  (0,1,1,-1,1,1,-32), (0,1,1,0,0,0,-128), (0,1,1,0,0,1,104), (0,1,1,0,0,2,-20), (0,1,1,0,1,0,-256),
  (0,1,1,0,1,1,208), (0,1,1,0,1,2,-40), (1,-1,1,0,1,0,128), (1,-1,1,0,1,1,-104), (1,-1,1,0,1,2,20),
  (1,0,0,0,1,0,-384), (1,0,0,0,1,1,-32), (1,0,0,0,1,2,136), (1,0,1,-1,1,0,-128), (1,0,1,-1,1,1,32),
  (1,0,1,0,0,0,256), (1,0,1,0,0,1,-64), (1,0,1,0,0,2,-40), (1,0,1,0,1,0,-128), (1,0,1,0,1,1,176),
  (1,0,1,0,1,2,-40), (1,1,0,-1,1,0,-128), (1,1,0,-1,1,1,32), (1,1,0,0,0,0,128), (1,1,0,0,0,1,-32),
  (1,1,0,0,1,0,-768), (1,1,0,0,1,1,656), (1,1,0,0,1,2,-136), (1,1,1,-2,1,0,128), (1,1,1,-2,1,1,-32),
  (1,1,1,-1,0,0,-128), (1,1,1,-1,0,1,32), (1,1,1,-1,1,0,-128), (1,1,1,-1,1,1,32), (1,1,1,0,0,0,128),
  (1,1,1,0,0,1,-176), (1,1,1,0,0,2,40), (1,1,1,0,1,0,128), (1,1,1,0,1,1,-104), (1,1,1,0,1,2,20),
  (2,-1,0,0,1,0,512), (2,-1,0,0,1,1,-360), (2,-1,0,0,1,2,68), (2,-1,1,0,0,0,-128), (2,-1,1,0,0,1,104),
  (2,-1,1,0,0,2,-20), (2,0,-1,0,1,0,64), (2,0,0,-1,1,0,-128), (2,0,0,-1,1,1,32), (2,0,0,0,0,1,-32),
  (2,0,0,0,1,0,-896), (2,0,0,0,1,1,688), (2,0,0,0,1,2,-136), (2,0,1,-1,0,0,128), (2,0,1,-1,0,1,-32),
  (2,0,1,0,-1,0,-64), (2,0,1,0,-1,1,32), (2,0,1,0,0,0,128), (2,0,1,0,0,1,-176), (2,0,1,0,0,2,40),
  (2,1,0,-1,1,0,128), (2,1,0,-1,1,1,-32), (2,1,0,0,0,0,-128), (2,1,0,0,0,1,32), (2,1,0,0,1,0,384),
  (2,1,0,0,1,1,-328), (2,1,0,0,1,2,68), (2,1,1,-1,0,0,-128), (2,1,1,-1,0,1,32), (2,1,1,0,-1,0,128),
  (2,1,1,0,-1,1,-32), (2,1,1,0,0,1,72), (2,1,1,0,0,2,-20)]

theorem v3v3_184_192 : same (classVal clsV3V3 inj4 2 (1) 184 192) (litEval lit_v3v3_184_192) = true := by decide +kernel
#print axioms v3v3_184_192

def lit_v3v3_192_200 : List LEntry := []

theorem v3v3_192_200 : same (classVal clsV3V3 inj4 2 (1) 192 200) (litEval lit_v3v3_192_200) = true := by decide +kernel
#print axioms v3v3_192_200

def lit_v3v3_200_208 : List LEntry := [
  (-1,0,1,1,1,0,-128), (-1,0,1,1,1,1,72), (-1,0,1,1,1,2,-4), (-1,1,0,1,1,0,128), (-1,1,0,1,1,1,-104),
  (-1,1,0,1,1,2,20), (-1,1,1,0,1,0,256), (-1,1,1,0,1,1,-144), (-1,1,1,0,1,2,24), (-1,1,1,1,0,0,128),
  (-1,1,1,1,0,1,-72), (-1,1,1,1,0,2,4), (-1,1,1,1,1,0,-128), (-1,1,1,1,1,1,104), (-1,1,1,1,1,2,-20),
  (0,-1,1,1,1,2,-4), (0,0,0,1,1,0,-128), (0,0,0,1,1,2,24), (0,0,1,0,1,0,-192), (0,0,1,0,1,1,40),
  (0,0,1,0,1,2,24), (0,0,1,1,0,0,192), (0,0,1,1,0,1,-104), (0,0,1,1,0,2,8), (0,0,1,1,1,0,256),
  (0,0,1,1,1,1,-80), (0,0,1,1,1,2,-16), (0,1,0,0,1,0,-128), (0,1,0,0,1,2,16), (0,1,0,1,0,0,128),
  (0,1,0,1,0,2,-16), (0,1,0,1,1,0,-256), (0,1,0,1,1,1,208), (0,1,0,1,1,2,-40), (0,1,1,-1,1,0,192),
  (0,1,1,-1,1,1,-104), (0,1,1,-1,1,2,20), (0,1,1,0,0,2,-16), (0,1,1,0,1,0,-512), (0,1,1,0,1,1,352),
  (0,1,1,0,1,2,-64), (0,1,1,1,-1,0,-192), (0,1,1,1,-1,1,104), (0,1,1,1,-1,2,-4), (0,1,1,1,0,0,-256),
  (0,1,1,1,0,1,80), (0,1,1,1,0,2,8), (0,1,1,1,1,0,256), (0,1,1,1,1,1,-208), (0,1,1,1,1,2,40),
  (1,-1,0,1,1,0,256), (1,-1,0,1,1,1,-112), (1,-1,0,1,1,2,4), (1,-1,1,1,0,2,4), (1,0,-1,1,1,0,128),
  (1,0,-1,1,1,1,-32), (1,0,0,0,1,0,-192), (1,0,0,0,1,1,40), (1,0,0,0,1,2,16), (1,0,0,1,0,0,-192),
  (1,0,0,1,0,1,104), (1,0,0,1,0,2,-16), (1,0,0,1,1,0,-256), (1,0,0,1,1,1,144), (1,0,0,1,1,2,-24),
  (1,0,1,-1,1,0,128), (1,0,1,-1,1,1,-104), (1,0,1,-1,1,2,20), (1,0,1,0,0,0,192), (1,0,1,0,0,1,-40),
  (1,0,1,0,0,2,-16), (1,0,1,0,1,0,-256), (1,0,1,0,1,1,208), (1,0,1,0,1,2,-40), (1,0,1,1,-1,0,-64),
  (1,0,1,1,-1,1,32), (1,0,1,1,-1,2,-4), (1,0,1,1,0,0,-256), (1,0,1,1,0,1,80), (1,0,1,1,0,2,8),
  (1,0,1,1,1,0,128), (1,0,1,1,1,1,-104), (1,0,1,1,1,2,20), (1,1,0,-1,1,0,-64), (1,1,0,-1,1,1,32),
  (1,1,0,0,0,0,128), (1,1,0,0,0,1,-64), (1,1,0,0,1,0,128), (1,1,0,0,1,2,-16), (1,1,0,1,-1,0,-64),
  (1,1,0,1,-1,1,32), (1,1,0,1,0,0,-128), (1,1,0,1,0,2,16), (1,1,0,1,1,0,128), (1,1,0,1,1,1,-104),
  (1,1,0,1,1,2,20), (1,1,1,-1,0,0,64), (1,1,1,-1,0,1,-32), (1,1,1,-1,1,0,-128), (1,1,1,-1,1,1,104),
  (1,1,1,-1,1,2,-20), (1,1,1,0,-1,0,-128), (1,1,1,0,-1,1,64), (1,1,1,0,0,0,-128), (1,1,1,0,0,2,16),
  (1,1,1,0,1,0,256), (1,1,1,0,1,1,-208), (1,1,1,0,1,2,40), (1,1,1,1,-2,0,64), (1,1,1,1,-2,1,-32),
  (1,1,1,1,-1,0,256), (1,1,1,1,-1,1,-104), (1,1,1,1,-1,2,4), (1,1,1,1,0,0,128), (1,1,1,1,0,1,-8),
  (1,1,1,1,0,2,-12), (1,1,1,1,1,0,-128), (1,1,1,1,1,1,104), (1,1,1,1,1,2,-20)]

theorem v3v3_200_208 : same (classVal clsV3V3 inj4 2 (1) 200 208) (litEval lit_v3v3_200_208) = true := by decide +kernel
#print axioms v3v3_200_208

def lit_v3v3_208_216 : List LEntry := [
  (-1,0,1,1,1,0,-64), (-1,0,1,1,1,1,40), (-1,0,1,1,1,2,-4), (-1,1,0,1,1,1,-8), (-1,1,0,1,1,2,4),
  (-1,1,1,0,1,0,320), (-1,1,1,0,1,1,-48), (-1,1,1,0,1,2,8), (-1,1,1,1,0,0,64), (-1,1,1,1,0,1,-40),
  (-1,1,1,1,0,2,4), (-1,1,1,1,1,1,8), (-1,1,1,1,1,2,-4), (0,-1,1,1,1,0,-32), (0,-1,1,1,1,1,24),
  (0,-1,1,1,1,2,-4), (0,0,0,1,1,0,-256), (0,0,0,1,1,1,16), (0,0,0,1,1,2,8), (0,0,1,0,1,0,-320),
  (0,0,1,0,1,1,40), (0,0,1,0,1,2,8), (0,0,1,1,0,0,128), (0,0,1,1,0,1,-88), (0,0,1,1,0,2,8),
  (0,0,1,1,1,0,384), (0,0,1,1,1,1,-96), (0,1,0,0,1,0,-512), (0,1,0,0,1,1,144), (0,1,0,1,0,0,384),
  (0,1,0,1,0,1,-80), (0,1,0,1,1,1,16), (0,1,0,1,1,2,-8), (0,1,1,-1,1,0,352), (0,1,1,-1,1,1,-64),
  (0,1,1,-1,1,2,4), (0,1,1,0,0,0,-128), (0,1,1,0,0,1,-64), (0,1,1,0,1,0,-384), (0,1,1,0,1,1,112),
  (0,1,1,0,1,2,-16), (0,1,1,1,-1,0,-96), (0,1,1,1,-1,1,64), (0,1,1,1,-1,2,-4), (0,1,1,1,0,0,-512),
  (0,1,1,1,0,1,160), (0,1,1,1,0,2,-8), (0,1,1,1,1,1,-16), (0,1,1,1,1,2,8), (1,-1,0,1,1,0,416),
  (1,-1,0,1,1,1,-120), (1,-1,0,1,1,2,4), (1,-1,1,1,0,0,32), (1,-1,1,1,0,1,-24), (1,-1,1,1,0,2,4),
  (1,0,-1,1,1,0,448), (1,0,-1,1,1,1,-128), (1,0,0,0,1,0,-320), (1,0,0,0,1,1,56), (1,0,0,1,0,0,-448),
  (1,0,0,1,0,1,120), (1,0,0,1,1,0,-512), (1,0,0,1,1,1,176), (1,0,0,1,1,2,-8), (1,0,1,-1,1,1,-8),
  (1,0,1,-1,1,2,4), (1,0,1,0,0,0,384), (1,0,1,0,0,1,-88), (1,0,1,0,1,1,16), (1,0,1,0,1,2,-8),
  (1,0,1,1,-1,0,-64), (1,0,1,1,-1,1,48), (1,0,1,1,-1,2,-4), (1,0,1,1,0,0,-448), (1,0,1,1,0,1,144),
  (1,0,1,1,0,2,-8), (1,0,1,1,1,1,-8), (1,0,1,1,1,2,4), (1,1,-1,0,1,0,64), (1,1,-1,0,1,1,-32),
  (1,1,-1,1,0,0,-64), (1,1,-1,1,0,1,32), (1,1,0,-1,1,0,-96), (1,1,0,-1,1,1,56), (1,1,0,0,0,0,64),
  (1,1,0,0,0,1,-48), (1,1,0,0,1,0,512), (1,1,0,0,1,1,-160), (1,1,0,1,-1,0,32), (1,1,0,1,-1,1,-8),
  (1,1,0,1,0,0,-384), (1,1,0,1,0,1,96), (1,1,0,1,1,1,-8), (1,1,0,1,1,2,4), (1,1,1,-1,0,0,96),
  (1,1,1,-1,0,1,-56), (1,1,1,-1,1,1,8), (1,1,1,-1,1,2,-4), (1,1,1,0,-1,0,-128), (1,1,1,0,-1,1,80),
  (1,1,1,0,0,0,-576), (1,1,1,0,0,1,192), (1,1,1,0,1,1,-16), (1,1,1,0,1,2,8), (1,1,1,1,-2,0,32),
  (1,1,1,1,-2,1,-24), (1,1,1,1,-1,0,448), (1,1,1,1,-1,1,-136), (1,1,1,1,-1,2,4), (1,1,1,1,0,0,512),
  (1,1,1,1,0,1,-168), (1,1,1,1,0,2,4), (1,1,1,1,1,1,8), (1,1,1,1,1,2,-4)]

theorem v3v3_208_216 : same (classVal clsV3V3 inj4 2 (1) 208 216) (litEval lit_v3v3_208_216) = true := by decide +kernel
#print axioms v3v3_208_216

def lit_v3v3_216_224 : List LEntry := [
  (-1,0,1,1,1,2,-4), (-1,1,1,0,1,0,192), (-1,1,1,0,1,1,-72), (-1,1,1,0,1,2,4), (-1,1,1,1,0,2,4),
  (0,-1,1,1,1,0,-64), (0,-1,1,1,1,1,40), (0,-1,1,1,1,2,-4), (0,0,0,1,1,0,-320), (0,0,0,1,1,1,152),
  (0,0,0,1,1,2,4), (0,0,1,0,1,0,-192), (0,0,1,0,1,1,72), (0,0,1,0,1,2,4), (0,0,1,1,0,0,64),
  (0,0,1,1,0,1,-40), (0,0,1,1,0,2,8), (0,0,1,1,1,0,384), (0,0,1,1,1,1,-192), (0,0,1,1,1,2,4),
  (0,1,-1,1,1,0,128), (0,1,-1,1,1,1,-104), (0,1,-1,1,1,2,20), (0,1,0,0,1,0,64), (0,1,0,0,1,1,-120),
  (0,1,0,0,1,2,36), (0,1,0,1,0,0,320), (0,1,0,1,0,1,-152), (0,1,0,1,0,2,4), (0,1,0,1,1,0,-256),
  (0,1,0,1,1,1,208), (0,1,0,1,1,2,-40), (0,1,1,-1,1,0,128), (0,1,1,-1,1,1,-72), (0,1,1,-1,1,2,20),
  (0,1,1,0,0,0,-128), (0,1,1,0,0,1,32), (0,1,1,0,0,2,4), (0,1,1,0,1,0,-384), (0,1,1,0,1,1,256),
  (0,1,1,0,1,2,-44), (0,1,1,1,-1,2,-4), (0,1,1,1,0,0,-384), (0,1,1,1,0,1,192), (0,1,1,1,0,2,-12),
  (0,1,1,1,1,0,128), (0,1,1,1,1,1,-104), (0,1,1,1,1,2,20), (1,-1,0,1,1,0,256), (1,-1,0,1,1,1,-128),
  (1,-1,0,1,1,2,4), (1,-1,1,1,0,0,64), (1,-1,1,1,0,1,-40), (1,-1,1,1,0,2,4), (1,0,-1,1,1,0,192),
  (1,0,-1,1,1,1,-128), (1,0,-1,1,1,2,20), (1,0,0,0,1,0,-64), (1,0,0,0,1,1,-56), (1,0,0,0,1,2,36),
  (1,0,0,1,0,1,-16), (1,0,0,1,0,2,4), (1,0,0,1,1,0,-384), (1,0,0,1,1,1,272), (1,0,0,1,1,2,-44),
  (1,0,1,-1,1,0,128), (1,0,1,-1,1,1,-104), (1,0,1,-1,1,2,20), (1,0,1,0,0,0,320), (1,0,1,0,0,1,-152),
  (1,0,1,0,0,2,4), (1,0,1,0,1,0,-256), (1,0,1,0,1,1,208), (1,0,1,0,1,2,-40), (1,0,1,1,-1,0,-64),
  (1,0,1,1,-1,1,40), (1,0,1,1,-1,2,-4), (1,0,1,1,0,0,-512), (1,0,1,1,0,1,272), (1,0,1,1,0,2,-12),
  (1,0,1,1,1,0,128), (1,0,1,1,1,1,-104), (1,0,1,1,1,2,20), (1,1,-1,0,1,0,-128), (1,1,-1,0,1,1,64),
  (1,1,-1,1,0,0,128), (1,1,-1,1,0,1,-64), (1,1,-1,1,1,0,-128), (1,1,-1,1,1,1,104), (1,1,-1,1,1,2,-20),
  (1,1,0,-1,1,0,-64), (1,1,0,-1,1,1,40), (1,1,0,0,0,0,192), (1,1,0,0,0,1,-104), (1,1,0,0,1,1,80),
  (1,1,0,0,1,2,-36), (1,1,0,1,-1,0,-128), (1,1,0,1,-1,1,64), (1,1,0,1,0,0,-384), (1,1,0,1,0,1,192),
  (1,1,0,1,0,2,-4), (1,1,0,1,1,0,256), (1,1,0,1,1,1,-208), (1,1,0,1,1,2,40), (1,1,1,-1,0,0,64),
  (1,1,1,-1,0,1,-40), (1,1,1,-1,1,0,-128), (1,1,1,-1,1,1,104), (1,1,1,-1,1,2,-20), (1,1,1,0,-1,0,-64),
  (1,1,1,0,-1,1,40), (1,1,1,0,0,0,-256), (1,1,1,0,0,1,128), (1,1,1,0,0,2,-4), (1,1,1,0,1,0,256),
  (1,1,1,0,1,1,-208), (1,1,1,0,1,2,40), (1,1,1,1,-1,0,384), (1,1,1,1,-1,1,-192), (1,1,1,1,-1,2,4),
  (1,1,1,1,0,0,320), (1,1,1,1,0,1,-168), (1,1,1,1,0,2,8), (1,1,1,1,1,0,-128), (1,1,1,1,1,1,104),
  (1,1,1,1,1,2,-20)]

theorem v3v3_216_224 : same (classVal clsV3V3 inj4 2 (1) 216 224) (litEval lit_v3v3_216_224) = true := by decide +kernel
#print axioms v3v3_216_224

def lit_v3v3_224_232 : List LEntry := [
  (-1,0,1,1,1,0,-32), (-1,0,1,1,1,1,16), (-1,0,1,1,1,2,-4), (-1,1,1,0,1,0,96), (-1,1,1,0,1,1,-40),
  (-1,1,1,0,1,2,12), (-1,1,1,1,0,0,32), (-1,1,1,1,0,1,-16), (-1,1,1,1,0,2,4), (0,-1,1,1,1,0,-32),
  (0,-1,1,1,1,1,16), (0,-1,1,1,1,2,-4), (0,0,0,1,1,0,-64), (0,0,0,1,1,1,8), (0,0,0,1,1,2,4),
  (0,0,1,0,1,0,-64), (0,0,1,0,1,1,8), (0,0,1,0,1,2,20), (0,0,1,1,0,0,64), (0,0,1,1,0,1,-24),
  (0,0,1,1,0,2,8), (0,0,1,1,1,0,128), (0,0,1,1,1,1,-48), (0,0,1,1,1,2,4), (0,1,-1,1,1,1,-8),
  (0,1,-1,1,1,2,4), (0,1,0,0,1,0,-64), (0,1,0,0,1,1,-8), (0,1,0,0,1,2,4), (0,1,0,1,0,0,128),
  (0,1,0,1,0,1,-40), (0,1,0,1,0,2,4), (0,1,0,1,1,1,16), (0,1,0,1,1,2,-8), (0,1,1,-1,1,0,96),
  (0,1,1,-1,1,1,-16), (0,1,1,-1,1,2,4), (0,1,1,0,0,1,-32), (0,1,1,0,0,2,4), (0,1,1,0,1,0,-128),
  (0,1,1,0,1,1,80), (0,1,1,0,1,2,-28), (0,1,1,1,-1,0,-32), (0,1,1,1,-1,1,8), (0,1,1,1,-1,2,-4),
  (0,1,1,1,0,0,-192), (0,1,1,1,0,1,80), (0,1,1,1,0,2,-12), (0,1,1,1,1,1,-8), (0,1,1,1,1,2,4),
  (1,-1,0,1,1,0,96), (1,-1,0,1,1,1,-24), (1,-1,0,1,1,2,4), (1,-1,1,0,1,1,-16), (1,-1,1,0,1,2,8),
  (1,-1,1,1,0,0,32), (1,-1,1,1,0,1,-16), (1,-1,1,1,0,2,4), (1,0,-1,1,1,0,96), (1,0,-1,1,1,1,-16),
  (1,0,-1,1,1,2,4), (1,0,0,0,1,0,-64), (1,0,0,0,1,1,-8), (1,0,0,0,1,2,4), (1,0,0,1,0,1,-32),
  (1,0,0,1,0,2,4), (1,0,0,1,1,0,-128), (1,0,0,1,1,1,48), (1,0,0,1,1,2,-12), (1,0,1,-1,1,1,-8),
  (1,0,1,-1,1,2,4), (1,0,1,0,0,0,128), (1,0,1,0,0,1,-40), (1,0,1,0,0,2,4), (1,0,1,0,1,1,48),
  (1,0,1,0,1,2,-24), (1,0,1,1,-1,0,-32), (1,0,1,1,-1,1,8), (1,0,1,1,-1,2,-4), (1,0,1,1,0,0,-192),
  (1,0,1,1,0,1,80), (1,0,1,1,0,2,-12), (1,0,1,1,1,1,-8), (1,0,1,1,1,2,4), (1,1,-1,0,1,0,-32),
  (1,1,-1,0,1,1,16), (1,1,-1,1,0,0,32), (1,1,-1,1,0,1,-16), (1,1,-1,1,1,1,8), (1,1,-1,1,1,2,-4),
  (1,1,0,-1,1,0,-32), (1,1,0,-1,1,1,16), (1,1,0,0,0,0,64), (1,1,0,0,0,1,-24), (1,1,0,0,1,0,128),
  (1,1,0,0,1,1,-16), (1,1,0,0,1,2,-4), (1,1,0,1,-1,0,-32), (1,1,0,1,-1,1,8), (1,1,0,1,0,0,-192),
  (1,1,0,1,0,1,64), (1,1,0,1,0,2,-4), (1,1,0,1,1,1,-16), (1,1,0,1,1,2,8), (1,1,1,-1,0,0,32),
  (1,1,1,-1,0,1,-16), (1,1,1,-1,1,1,8), (1,1,1,-1,1,2,-4), (1,1,1,0,-1,0,-32), (1,1,1,0,-1,1,8),
  (1,1,1,0,0,0,-192), (1,1,1,0,0,1,64), (1,1,1,0,0,2,-4), (1,1,1,0,1,1,-32), (1,1,1,0,1,2,16),
  (1,1,1,1,-2,1,8), (1,1,1,1,-1,0,128), (1,1,1,1,-1,1,-32), (1,1,1,1,-1,2,4), (1,1,1,1,0,0,192),
  (1,1,1,1,0,1,-72), (1,1,1,1,0,2,8), (1,1,1,1,1,1,8), (1,1,1,1,1,2,-4)]

theorem v3v3_224_232 : same (classVal clsV3V3 inj4 2 (1) 224 232) (litEval lit_v3v3_224_232) = true := by decide +kernel
#print axioms v3v3_224_232

def lit_v3v3_232_240 : List LEntry := [
  (-1,1,1,0,1,0,384), (-1,1,1,0,1,1,-320), (-1,1,1,0,1,2,64), (0,0,1,0,1,0,-384), (0,0,1,0,1,2,128),
  (0,1,0,0,1,0,128), (0,1,0,0,1,1,-112), (0,1,0,0,1,2,24), (0,1,1,0,0,0,-128), (0,1,1,0,0,1,112),
  (0,1,1,0,0,2,-24), (0,1,1,0,1,0,-768), (0,1,1,0,1,1,640), (0,1,1,0,1,2,-128), (1,-1,1,0,1,0,384),
  (1,-1,1,0,1,1,-320), (1,-1,1,0,1,2,64), (1,0,0,0,1,0,-128), (1,0,0,0,1,2,48), (1,0,1,0,0,0,128),
  (1,0,1,0,0,2,-48), (1,0,1,0,1,0,-768), (1,0,1,0,1,1,640), (1,0,1,0,1,2,-128), (1,1,0,0,1,0,-256),
  (1,1,0,0,1,1,224), (1,1,0,0,1,2,-48), (1,1,1,0,0,0,256), (1,1,1,0,0,1,-224), (1,1,1,0,0,2,48),
  (1,1,1,0,1,0,384), (1,1,1,0,1,1,-320), (1,1,1,0,1,2,64), (2,-1,0,0,1,0,128), (2,-1,0,0,1,1,-112),
  (2,-1,0,0,1,2,24), (2,-1,1,0,0,0,-128), (2,-1,1,0,0,1,112), (2,-1,1,0,0,2,-24), (2,0,0,0,1,0,-256),
  (2,0,0,0,1,1,224), (2,0,0,0,1,2,-48), (2,0,1,0,0,0,256), (2,0,1,0,0,1,-224), (2,0,1,0,0,2,48),
  (2,1,0,0,1,0,128), (2,1,0,0,1,1,-112), (2,1,0,0,1,2,24), (2,1,1,0,0,0,-128), (2,1,1,0,0,1,112),
  (2,1,1,0,0,2,-24)]

theorem v3v3_232_240 : same (classVal clsV3V3 inj4 2 (1) 232 240) (litEval lit_v3v3_232_240) = true := by decide +kernel
#print axioms v3v3_232_240

def lit_v3v3_240_248 : List LEntry := [
  (-1,0,1,1,1,0,-192), (-1,0,1,1,1,1,112), (-1,0,1,1,1,2,-8), (-1,1,0,1,1,0,128), (-1,1,0,1,1,1,-112),
  (-1,1,0,1,1,2,24), (-1,1,1,0,1,0,512), (-1,1,1,0,1,1,-240), (-1,1,1,0,1,2,32), (-1,1,1,1,0,0,192),
  (-1,1,1,1,0,1,-112), (-1,1,1,1,0,2,8), (-1,1,1,1,1,0,-128), (-1,1,1,1,1,1,112), (-1,1,1,1,1,2,-24),
  (0,-1,1,1,1,0,-192), (0,-1,1,1,1,1,112), (0,-1,1,1,1,2,-8), (0,0,0,1,1,0,-128), (0,0,0,1,1,1,-96),
  (0,0,0,1,1,2,56), (0,0,1,0,1,0,-128), (0,0,1,0,1,1,-96), (0,0,1,0,1,2,56), (0,0,1,1,0,0,384),
  (0,0,1,1,0,1,-224), (0,0,1,1,0,2,16), (0,0,1,1,1,0,384), (0,0,1,1,1,1,-64), (0,0,1,1,1,2,-40),
  (0,1,0,0,1,0,-512), (0,1,0,0,1,1,192), (0,1,0,0,1,2,-8), (0,1,0,1,0,0,512), (0,1,0,1,0,1,-192),
  (0,1,0,1,0,2,8), (0,1,0,1,1,0,-256), (0,1,0,1,1,1,224), (0,1,0,1,1,2,-48), (0,1,1,-1,1,0,320),
  (0,1,1,-1,1,1,-80), (0,1,1,0,0,0,-128), (0,1,1,0,0,1,-32), (0,1,1,0,0,2,8), (0,1,1,0,1,0,-640),
  (0,1,1,0,1,1,352), (0,1,1,0,1,2,-56), (0,1,1,1,-1,0,-192), (0,1,1,1,-1,1,112), (0,1,1,1,-1,2,-8),
  (0,1,1,1,0,0,-768), (0,1,1,1,0,1,352), (0,1,1,1,0,2,-24), (0,1,1,1,1,0,256), (0,1,1,1,1,1,-224),
  (0,1,1,1,1,2,48), (1,-1,0,1,1,0,512), (1,-1,0,1,1,1,-240), (1,-1,0,1,1,2,32), (1,-1,1,0,1,0,128),
  (1,-1,1,0,1,1,-112), (1,-1,1,0,1,2,24), (1,-1,1,1,0,0,192), (1,-1,1,1,0,1,-112), (1,-1,1,1,0,2,8),
  (1,-1,1,1,1,0,-128), (1,-1,1,1,1,1,112), (1,-1,1,1,1,2,-24), (1,0,-1,1,1,0,320), (1,0,-1,1,1,1,-80),
  (1,0,0,0,1,0,-512), (1,0,0,0,1,1,192), (1,0,0,0,1,2,-8), (1,0,0,1,0,0,-128), (1,0,0,1,0,1,-32),
  (1,0,0,1,0,2,8), (1,0,0,1,1,0,-640), (1,0,0,1,1,1,352), (1,0,0,1,1,2,-56), (1,0,1,0,0,0,512),
  (1,0,1,0,0,1,-192), (1,0,1,0,0,2,8), (1,0,1,0,1,0,-256), (1,0,1,0,1,1,224), (1,0,1,0,1,2,-48),
  (1,0,1,1,-1,0,-192), (1,0,1,1,-1,1,112), (1,0,1,1,-1,2,-8), (1,0,1,1,0,0,-768), (1,0,1,1,0,1,352),
  (1,0,1,1,0,2,-24), (1,0,1,1,1,0,256), (1,0,1,1,1,1,-224), (1,0,1,1,1,2,48), (1,1,0,0,1,0,512),
  (1,1,0,0,1,1,-192), (1,1,0,0,1,2,8), (1,1,0,1,0,0,-512), (1,1,0,1,0,1,192), (1,1,0,1,0,2,-8),
  (1,1,0,1,1,0,128), (1,1,0,1,1,1,-112), (1,1,0,1,1,2,24), (1,1,1,0,0,0,-512), (1,1,1,0,0,1,192),
  (1,1,1,0,0,2,-8), (1,1,1,0,1,0,128), (1,1,1,0,1,1,-112), (1,1,1,0,1,2,24), (1,1,1,1,-1,0,512),
  (1,1,1,1,-1,1,-192), (1,1,1,1,-1,2,8), (1,1,1,1,0,0,576), (1,1,1,1,0,1,-240), (1,1,1,1,0,2,16),
  (1,1,1,1,1,0,-128), (1,1,1,1,1,1,112), (1,1,1,1,1,2,-24)]

theorem v3v3_240_248 : same (classVal clsV3V3 inj4 2 (1) 240 248) (litEval lit_v3v3_240_248) = true := by decide +kernel
#print axioms v3v3_240_248

def lit_v3v3_248_256 : List LEntry := [
  (-1,1,1,0,1,1,96), (0,0,0,1,1,0,-128), (0,0,1,0,1,0,-128), (0,0,1,1,1,0,128), (0,1,0,0,1,0,-128),
  (0,1,0,1,0,0,128), (0,1,1,-1,1,0,128), (0,1,1,0,0,0,-128), (0,1,1,0,1,0,-128), (0,1,1,1,0,0,-128),
  (1,-1,0,1,1,0,256), (1,-1,0,1,1,1,-96), (1,0,-1,1,1,0,256), (1,0,-1,1,1,1,-96), (1,0,0,0,1,0,-256),
  (1,0,0,0,1,1,96), (1,0,0,1,0,0,-256), (1,0,0,1,0,1,96), (1,0,0,1,1,0,-256), (1,0,0,1,1,1,96),
  (1,0,1,0,0,0,256), (1,0,1,0,0,1,-96), (1,0,1,1,0,0,-256), (1,0,1,1,0,1,96), (1,1,0,0,1,0,256),
  (1,1,0,0,1,1,-96), (1,1,0,1,0,0,-256), (1,1,0,1,0,1,96), (1,1,1,0,0,0,-256), (1,1,1,0,0,1,96),
  (1,1,1,1,-1,0,256), (1,1,1,1,-1,1,-96), (1,1,1,1,0,0,256), (1,1,1,1,0,1,-96)]

theorem v3v3_248_256 : same (classVal clsV3V3 inj4 2 (1) 248 256) (litEval lit_v3v3_248_256) = true := by decide +kernel
#print axioms v3v3_248_256

def lit_v3v3_256_264 : List LEntry := [
  (-1,0,1,1,1,0,-32), (-1,0,1,1,1,1,16), (-1,0,1,1,1,2,-8), (-1,1,1,0,1,0,352), (-1,1,1,0,1,1,-144),
  (-1,1,1,0,1,2,8), (-1,1,1,1,0,0,32), (-1,1,1,1,0,1,-16), (-1,1,1,1,0,2,8), (0,-1,1,1,1,0,-192),
  (0,-1,1,1,1,1,112), (0,-1,1,1,1,2,-8), (0,0,0,1,1,0,-256), (0,0,0,1,1,1,48), (0,0,0,1,1,2,32),
  (0,0,1,0,1,0,-128), (0,0,1,0,1,1,-32), (0,0,1,0,1,2,32), (0,0,1,1,0,0,320), (0,0,1,1,0,1,-176),
  (0,0,1,1,0,2,16), (0,0,1,1,1,0,384), (0,0,1,1,1,1,-128), (0,0,1,1,1,2,-16), (0,1,-1,1,1,0,128),
  (0,1,-1,1,1,1,-112), (0,1,-1,1,1,2,24), (0,1,0,0,1,0,-256), (0,1,0,0,1,1,48), (0,1,0,0,1,2,16),
  (0,1,0,1,0,0,320), (0,1,0,1,0,1,-80), (0,1,0,1,0,2,-16), (0,1,0,1,1,0,-256), (0,1,0,1,1,1,224),
  (0,1,0,1,1,2,-48), (0,1,1,-1,1,0,192), (0,1,1,-1,1,1,-32), (0,1,1,0,0,0,-256), (0,1,1,0,0,1,112),
  (0,1,1,0,0,2,-16), (0,1,1,0,1,0,-384), (0,1,1,0,1,1,192), (0,1,1,0,1,2,-32), (0,1,1,1,-1,0,-128),
  (0,1,1,1,-1,1,64), (0,1,1,1,-1,2,-8), (0,1,1,1,0,0,-448), (0,1,1,1,0,1,160), (0,1,1,1,1,0,128),
  (0,1,1,1,1,1,-112), (0,1,1,1,1,2,24), (1,-1,0,1,1,0,384), (1,-1,0,1,1,1,-192), (1,-1,0,1,1,2,32),
  (1,-1,1,0,1,0,128), (1,-1,1,0,1,1,-112), (1,-1,1,0,1,2,24), (1,-1,1,1,0,0,192), (1,-1,1,1,0,1,-112),
  (1,-1,1,1,0,2,8), (1,-1,1,1,1,0,-128), (1,-1,1,1,1,1,112), (1,-1,1,1,1,2,-24), (1,0,-1,1,1,0,288),
  (1,0,-1,1,1,1,-128), (1,0,-1,1,1,2,24), (1,0,0,0,1,0,-256), (1,0,0,0,1,1,32), (1,0,0,0,1,2,16),
  (1,0,0,1,0,1,-32), (1,0,0,1,0,2,-16), (1,0,0,1,1,0,-640), (1,0,0,1,1,1,416), (1,0,0,1,1,2,-80),
  (1,0,1,0,0,0,256), (1,0,1,0,0,1,-32), (1,0,1,0,0,2,-16), (1,0,1,0,1,0,-256), (1,0,1,0,1,1,224),
  (1,0,1,0,1,2,-48), (1,0,1,1,-1,0,-288), (1,0,1,1,-1,1,160), (1,0,1,1,-1,2,-8), (1,0,1,1,0,0,-512),
  (1,0,1,1,0,1,192), (1,0,1,1,1,0,256), (1,0,1,1,1,1,-224), (1,0,1,1,1,2,48), (1,1,-1,0,1,0,-96),
  (1,1,-1,0,1,1,48), (1,1,-1,1,0,0,96), (1,1,-1,1,0,1,-48), (1,1,-1,1,1,0,-128), (1,1,-1,1,1,1,112),
  (1,1,-1,1,1,2,-24), (1,1,0,0,0,0,192), (1,1,0,0,0,1,-96), (1,1,0,0,1,0,256), (1,1,0,0,1,1,-32),
  (1,1,0,0,1,2,-16), (1,1,0,1,-1,0,-192), (1,1,0,1,-1,1,96), (1,1,0,1,0,0,-320), (1,1,0,1,0,1,64),
  (1,1,0,1,0,2,16), (1,1,0,1,1,0,256), (1,1,0,1,1,1,-224), (1,1,0,1,1,2,48), (1,1,1,0,-1,0,-96),
  (1,1,1,0,-1,1,48), (1,1,1,0,0,0,-256), (1,1,1,0,0,1,32), (1,1,1,0,0,2,16), (1,1,1,0,1,0,128),
  (1,1,1,0,1,1,-112), (1,1,1,0,1,2,24), (1,1,1,1,-2,0,96), (1,1,1,1,-2,1,-48), (1,1,1,1,-1,0,448),
  (1,1,1,1,-1,1,-176), (1,1,1,1,-1,2,8), (1,1,1,1,0,0,320), (1,1,1,1,0,1,-80), (1,1,1,1,0,2,-8),
  (1,1,1,1,1,0,-128), (1,1,1,1,1,1,112), (1,1,1,1,1,2,-24)]

theorem v3v3_256_264 : same (classVal clsV3V3 inj4 2 (1) 256 264) (litEval lit_v3v3_256_264) = true := by decide +kernel
#print axioms v3v3_256_264

def lit_v3v3_264_272 : List LEntry := []

theorem v3v3_264_272 : same (classVal clsV3V3 inj4 2 (1) 264 272) (litEval lit_v3v3_264_272) = true := by decide +kernel
#print axioms v3v3_264_272

def lit_v3v3_272_280 : List LEntry := [
  (0,0,1,0,1,2,-16), (0,1,1,-1,1,2,16), (1,0,0,0,1,2,16), (1,0,1,-1,1,2,-16), (1,0,1,0,0,2,32),
  (1,0,1,0,1,2,16), (1,1,0,-1,1,2,-16), (1,1,0,0,0,2,16), (1,1,1,-2,1,2,16), (1,1,1,-1,0,2,-16),
  (1,1,1,-1,1,2,-16), (1,1,1,0,0,2,-16), (2,-1,0,0,1,2,16), (2,0,0,-1,1,2,-16), (2,0,0,0,0,2,16),
  (2,0,0,0,1,2,-16), (2,0,1,-1,0,2,16), (2,0,1,0,-1,2,-16), (2,0,1,0,0,2,-16), (2,1,0,-1,1,2,16),
  (2,1,0,0,0,2,-16), (2,1,1,-1,0,2,-16), (2,1,1,0,-1,2,16), (2,1,1,0,0,2,16)]

theorem v3v3_272_280 : same (classVal clsV3V3 inj4 2 (1) 272 280) (litEval lit_v3v3_272_280) = true := by decide +kernel
#print axioms v3v3_272_280

def lit_v3v3_280_288 : List LEntry := [
  (0,0,1,0,1,0,-128), (0,0,1,0,1,1,224), (0,0,1,0,1,2,-80), (0,1,1,-1,1,0,256), (0,1,1,-1,1,1,-352),
  (0,1,1,-1,1,2,80), (1,0,0,0,1,1,-96), (1,0,0,0,1,2,80), (1,0,1,-1,1,0,-256), (1,0,1,-1,1,1,352),
  (1,0,1,-1,1,2,-80), (1,0,1,0,0,0,256), (1,0,1,0,0,1,-448), (1,0,1,0,0,2,160), (1,0,1,0,1,0,256),
  (1,0,1,0,1,1,-352), (1,0,1,0,1,2,80), (1,1,0,-1,1,0,-256), (1,1,0,-1,1,1,352), (1,1,0,-1,1,2,-80),
  (1,1,0,0,0,0,256), (1,1,0,0,0,1,-352), (1,1,0,0,0,2,80), (1,1,1,-2,1,0,256), (1,1,1,-2,1,1,-352),
  (1,1,1,-2,1,2,80), (1,1,1,-1,0,0,-256), (1,1,1,-1,0,1,352), (1,1,1,-1,0,2,-80), (1,1,1,-1,1,0,-256),
  (1,1,1,-1,1,1,352), (1,1,1,-1,1,2,-80), (1,1,1,0,0,0,-256), (1,1,1,0,0,1,352), (1,1,1,0,0,2,-80),
  (2,-1,0,0,1,0,256), (2,-1,0,0,1,1,-352), (2,-1,0,0,1,2,80), (2,0,-1,0,1,0,128), (2,0,-1,0,1,1,-128),
  (2,0,0,-1,1,0,-256), (2,0,0,-1,1,1,352), (2,0,0,-1,1,2,-80), (2,0,0,0,0,1,-96), (2,0,0,0,0,2,80),
  (2,0,0,0,1,0,-256), (2,0,0,0,1,1,352), (2,0,0,0,1,2,-80), (2,0,1,-1,0,0,256), (2,0,1,-1,0,1,-352),
  (2,0,1,-1,0,2,80), (2,0,1,0,-1,0,-128), (2,0,1,0,-1,1,224), (2,0,1,0,-1,2,-80), (2,0,1,0,0,0,-256),
  (2,0,1,0,0,1,352), (2,0,1,0,0,2,-80), (2,1,0,-1,1,0,256), (2,1,0,-1,1,1,-352), (2,1,0,-1,1,2,80),
  (2,1,0,0,0,0,-256), (2,1,0,0,0,1,352), (2,1,0,0,0,2,-80), (2,1,1,-1,0,0,-256), (2,1,1,-1,0,1,352),
  (2,1,1,-1,0,2,-80), (2,1,1,0,-1,0,256), (2,1,1,0,-1,1,-352), (2,1,1,0,-1,2,80), (2,1,1,0,0,0,256),
  (2,1,1,0,0,1,-352), (2,1,1,0,0,2,80)]

theorem v3v3_280_288 : same (classVal clsV3V3 inj4 2 (1) 280 288) (litEval lit_v3v3_280_288) = true := by decide +kernel
#print axioms v3v3_280_288

def lit_v3v3_288_296 : List LEntry := [
  (-1,1,1,0,1,0,256), (-1,1,1,0,1,1,-96), (0,0,0,1,1,0,-128), (0,0,1,0,1,0,-128), (0,0,1,1,1,0,128),
  (0,1,0,0,1,0,-256), (0,1,0,0,1,1,96), (0,1,0,1,0,0,256), (0,1,0,1,0,1,-96), (0,1,1,-1,1,0,256),
  (0,1,1,-1,1,1,-96), (0,1,1,0,0,0,-256), (0,1,1,0,0,1,96), (0,1,1,0,1,0,-256), (0,1,1,0,1,1,96),
  (0,1,1,1,0,0,-256), (0,1,1,1,0,1,96), (1,-1,0,1,1,1,96), (1,0,-1,1,1,0,128), (1,0,0,0,1,0,-128),
  (1,0,0,1,0,0,-128), (1,0,0,1,1,0,-128), (1,0,1,0,0,0,128), (1,0,1,1,0,0,-128), (1,1,0,0,1,0,256),
  (1,1,0,0,1,1,-96), (1,1,0,1,0,0,-256), (1,1,0,1,0,1,96), (1,1,1,0,0,0,-256), (1,1,1,0,0,1,96),
  (1,1,1,1,-1,0,256), (1,1,1,1,-1,1,-96), (1,1,1,1,0,0,256), (1,1,1,1,0,1,-96)]

theorem v3v3_288_296 : same (classVal clsV3V3 inj4 2 (1) 288 296) (litEval lit_v3v3_288_296) = true := by decide +kernel
#print axioms v3v3_288_296

def lit_v3v3_296_304 : List LEntry := [
  (-1,1,1,0,1,0,256), (-1,1,1,0,1,1,-128), (0,0,0,1,1,0,-512), (0,0,0,1,1,1,288), (0,0,0,1,1,2,-32),
  (0,0,1,0,1,0,-512), (0,0,1,0,1,1,288), (0,0,1,0,1,2,-32), (0,0,1,1,1,0,512), (0,0,1,1,1,1,-288),
  (0,0,1,1,1,2,32), (0,1,0,0,1,1,-32), (0,1,0,0,1,2,32), (0,1,0,1,0,0,512), (0,1,0,1,0,1,-288),
  (0,1,0,1,0,2,32), (0,1,1,-1,1,0,512), (0,1,1,-1,1,1,-288), (0,1,1,-1,1,2,32), (0,1,1,0,0,1,-32),
  (0,1,1,0,0,2,32), (0,1,1,0,1,0,-512), (0,1,1,0,1,1,288), (0,1,1,0,1,2,-32), (0,1,1,1,0,0,-512),
  (0,1,1,1,0,1,288), (0,1,1,1,0,2,-32), (1,-1,0,1,1,0,256), (1,-1,0,1,1,1,-128), (1,0,-1,1,1,0,512),
  (1,0,-1,1,1,1,-288), (1,0,-1,1,1,2,32), (1,0,0,0,1,1,-32), (1,0,0,0,1,2,32), (1,0,0,1,0,1,-32),
  (1,0,0,1,0,2,32), (1,0,0,1,1,0,-512), (1,0,0,1,1,1,288), (1,0,0,1,1,2,-32), (1,0,1,0,0,0,512),
  (1,0,1,0,0,1,-288), (1,0,1,0,0,2,32), (1,0,1,1,0,0,-512), (1,0,1,1,0,1,288), (1,0,1,1,0,2,-32),
  (1,1,-1,0,1,0,-256), (1,1,-1,0,1,1,160), (1,1,-1,0,1,2,-32), (1,1,-1,1,0,0,256), (1,1,-1,1,0,1,-160),
  (1,1,-1,1,0,2,32), (1,1,0,-1,1,0,-256), (1,1,0,-1,1,1,160), (1,1,0,-1,1,2,-32), (1,1,0,0,0,0,512),
  (1,1,0,0,0,1,-320), (1,1,0,0,0,2,64), (1,1,0,0,1,0,512), (1,1,0,0,1,1,-288), (1,1,0,0,1,2,32),
  (1,1,0,1,-1,0,-256), (1,1,0,1,-1,1,160), (1,1,0,1,-1,2,-32), (1,1,0,1,0,0,-1024), (1,1,0,1,0,1,608),
  (1,1,0,1,0,2,-96), (1,1,1,-1,0,0,256), (1,1,1,-1,0,1,-160), (1,1,1,-1,0,2,32), (1,1,1,0,-1,0,-256),
  (1,1,1,0,-1,1,160), (1,1,1,0,-1,2,-32), (1,1,1,0,0,0,-1024), (1,1,1,0,0,1,608), (1,1,1,0,0,2,-96),
  (1,1,1,1,-1,0,512), (1,1,1,1,-1,1,-288), (1,1,1,1,-1,2,32), (1,1,1,1,0,0,768), (1,1,1,1,0,1,-448),
  (1,1,1,1,0,2,64)]

theorem v3v3_296_304 : same (classVal clsV3V3 inj4 2 (1) 296 304) (litEval lit_v3v3_296_304) = true := by decide +kernel
#print axioms v3v3_296_304

def lit_v3v3_304_312 : List LEntry := [
  (-1,0,1,1,1,0,-64), (-1,0,1,1,1,1,48), (-1,1,1,0,1,0,448), (-1,1,1,0,1,1,-144), (-1,1,1,1,0,0,64),
  (-1,1,1,1,0,1,-48), (0,0,0,1,1,0,-256), (0,0,1,0,1,0,-384), (0,0,1,0,1,1,96), (0,0,1,1,0,0,128),
  (0,0,1,1,0,1,-96), (0,0,1,1,1,0,384), (0,0,1,1,1,1,-96), (0,1,0,0,1,0,-384), (0,1,0,0,1,1,96),
  (0,1,0,1,0,0,384), (0,1,0,1,0,1,-96), (0,1,1,-1,1,0,512), (0,1,1,-1,1,1,-192), (0,1,1,0,0,0,-384),
  (0,1,1,0,0,1,96), (0,1,1,0,1,0,-512), (0,1,1,0,1,1,192), (0,1,1,1,-1,0,-128), (0,1,1,1,-1,1,96),
  (0,1,1,1,0,0,-512), (0,1,1,1,0,1,192), (1,-1,0,1,1,0,256), (1,0,-1,1,1,0,320), (1,0,-1,1,1,1,-48),
  (1,0,0,0,1,0,-384), (1,0,0,0,1,1,96), (1,0,0,1,0,0,-256), (1,0,0,1,1,0,-384), (1,0,0,1,1,1,96),
  (1,0,1,0,0,0,384), (1,0,1,0,0,1,-96), (1,0,1,1,-1,0,-64), (1,0,1,1,-1,1,48), (1,0,1,1,0,0,-384),
  (1,0,1,1,0,1,96), (1,1,-1,0,1,0,-64), (1,1,-1,0,1,1,48), (1,1,-1,1,0,0,64), (1,1,-1,1,0,1,-48),
  (1,1,0,0,0,0,128), (1,1,0,0,0,1,-96), (1,1,0,0,1,0,512), (1,1,0,0,1,1,-192), (1,1,0,1,-1,0,-128),
  (1,1,0,1,-1,1,96), (1,1,0,1,0,0,-512), (1,1,0,1,0,1,192), (1,1,1,0,-1,0,-64), (1,1,1,0,-1,1,48),
  (1,1,1,0,0,0,-512), (1,1,1,0,0,1,192), (1,1,1,1,-2,0,64), (1,1,1,1,-2,1,-48), (1,1,1,1,-1,0,512),
  (1,1,1,1,-1,1,-192), (1,1,1,1,0,0,512), (1,1,1,1,0,1,-192)]

theorem v3v3_304_312 : same (classVal clsV3V3 inj4 2 (1) 304 312) (litEval lit_v3v3_304_312) = true := by decide +kernel
#print axioms v3v3_304_312

def lit_v3v3_312_320 : List LEntry := []

theorem v3v3_312_320 : same (classVal clsV3V3 inj4 2 (1) 312 320) (litEval lit_v3v3_312_320) = true := by decide +kernel
#print axioms v3v3_312_320

def lit_v3v3_320_328 : List LEntry := [
  (-1,1,1,0,1,1,-8), (-1,1,1,0,1,2,4), (0,0,1,0,1,1,16), (0,0,1,0,1,2,8), (0,1,0,0,1,1,8),
  (0,1,0,0,1,2,-4), (0,1,1,-1,1,1,-16), (0,1,1,0,0,1,-8), (0,1,1,0,0,2,4), (0,1,1,0,1,1,16),
  (0,1,1,0,1,2,-8), (1,-1,1,0,1,1,-8), (1,-1,1,0,1,2,4), (1,0,0,0,1,1,-16), (1,0,0,0,1,2,-8),
  (1,0,1,-1,1,1,16), (1,0,1,0,0,1,-32), (1,0,1,0,0,2,8), (1,0,1,0,1,2,-8), (1,1,0,-1,1,1,16),
  (1,1,0,0,0,1,-16), (1,1,0,0,1,1,-16), (1,1,0,0,1,2,8), (1,1,1,-2,1,1,-16), (1,1,1,-1,0,1,16),
  (1,1,1,-1,1,1,16), (1,1,1,0,0,1,32), (1,1,1,0,0,2,-8), (1,1,1,0,1,1,-8), (1,1,1,0,1,2,4),
  (2,-1,0,0,1,1,-8), (2,-1,0,0,1,2,-4), (2,-1,1,0,0,1,-8), (2,-1,1,0,0,2,4), (2,0,0,-1,1,1,16),
  (2,0,0,0,0,1,-16), (2,0,0,0,1,2,8), (2,0,1,-1,0,1,-16), (2,0,1,0,-1,1,16), (2,0,1,0,0,1,32),
  (2,0,1,0,0,2,-8), (2,1,0,-1,1,1,-16), (2,1,0,0,0,1,16), (2,1,0,0,1,1,8), (2,1,0,0,1,2,-4),
  (2,1,1,-1,0,1,16), (2,1,1,0,-1,1,-16), (2,1,1,0,0,1,-24), (2,1,1,0,0,2,4)]

theorem v3v3_320_328 : same (classVal clsV3V3 inj4 2 (1) 320 328) (litEval lit_v3v3_320_328) = true := by decide +kernel
#print axioms v3v3_320_328

def lit_v3v3_328_336 : List LEntry := [
  (-1,1,1,0,1,0,128), (-1,1,1,0,1,1,-104), (-1,1,1,0,1,2,20), (0,0,1,0,1,0,-192), (0,0,1,0,1,1,32),
  (0,0,1,0,1,2,40), (0,1,0,0,1,0,128), (0,1,0,0,1,1,-120), (0,1,0,0,1,2,28), (0,1,1,-1,1,0,128),
  (0,1,1,-1,1,1,-32), (0,1,1,0,0,0,128), (0,1,1,0,0,1,-104), (0,1,1,0,0,2,20), (0,1,1,0,1,0,-256),
  (0,1,1,0,1,1,208), (0,1,1,0,1,2,-40), (1,-1,1,0,1,0,128), (1,-1,1,0,1,1,-104), (1,-1,1,0,1,2,20),
  (1,0,0,0,1,0,-128), (1,0,0,0,1,1,-32), (1,0,0,0,1,2,56), (1,0,1,-1,1,0,-128), (1,0,1,-1,1,1,32),
  (1,0,1,0,0,1,-64), (1,0,1,0,0,2,40), (1,0,1,0,1,0,-128), (1,0,1,0,1,1,176), (1,0,1,0,1,2,-40),
  (1,1,0,-1,1,0,-128), (1,1,0,-1,1,1,32), (1,1,0,0,0,0,128), (1,1,0,0,0,1,-32), (1,1,0,0,1,0,-256),
  (1,1,0,0,1,1,240), (1,1,0,0,1,2,-56), (1,1,1,-2,1,0,128), (1,1,1,-2,1,1,-32), (1,1,1,-1,0,0,-128),
  (1,1,1,-1,0,1,32), (1,1,1,-1,1,0,-128), (1,1,1,-1,1,1,32), (1,1,1,0,0,0,-384), (1,1,1,0,0,1,240),
  (1,1,1,0,0,2,-40), (1,1,1,0,1,0,128), (1,1,1,0,1,1,-104), (1,1,1,0,1,2,20), (2,-1,0,0,1,0,256),
  (2,-1,0,0,1,1,-152), (2,-1,0,0,1,2,28), (2,-1,1,0,0,0,128), (2,-1,1,0,0,1,-104), (2,-1,1,0,0,2,20),
  (2,0,-1,0,1,0,64), (2,0,0,-1,1,0,-128), (2,0,0,-1,1,1,32), (2,0,0,0,0,1,-32), (2,0,0,0,1,0,-384),
  (2,0,0,0,1,1,272), (2,0,0,0,1,2,-56), (2,0,1,-1,0,0,128), (2,0,1,-1,0,1,-32), (2,0,1,0,-1,0,-64),
  (2,0,1,0,-1,1,32), (2,0,1,0,0,0,-384), (2,0,1,0,0,1,240), (2,0,1,0,0,2,-40), (2,1,0,-1,1,0,128),
  (2,1,0,-1,1,1,-32), (2,1,0,0,0,0,-128), (2,1,0,0,0,1,32), (2,1,0,0,1,0,128), (2,1,0,0,1,1,-120),
  (2,1,0,0,1,2,28), (2,1,1,-1,0,0,-128), (2,1,1,-1,0,1,32), (2,1,1,0,-1,0,128), (2,1,1,0,-1,1,-32),
  (2,1,1,0,0,0,256), (2,1,1,0,0,1,-136), (2,1,1,0,0,2,20)]

theorem v3v3_328_336 : same (classVal clsV3V3 inj4 2 (1) 328 336) (litEval lit_v3v3_328_336) = true := by decide +kernel
#print axioms v3v3_328_336

def lit_v3v3_336_344 : List LEntry := [
  (-1,0,1,1,1,0,-192), (-1,0,1,1,1,1,112), (-1,0,1,1,1,2,-8), (-1,1,0,1,1,0,128), (-1,1,0,1,1,1,-112),
  (-1,1,0,1,1,2,24), (-1,1,1,0,1,0,384), (-1,1,1,0,1,1,-192), (-1,1,1,0,1,2,32), (-1,1,1,1,0,0,192),
  (-1,1,1,1,0,1,-112), (-1,1,1,1,0,2,8), (-1,1,1,1,1,0,-128), (-1,1,1,1,1,1,112), (-1,1,1,1,1,2,-24),
  (0,-1,1,1,1,0,-32), (0,-1,1,1,1,1,16), (0,-1,1,1,1,2,-8), (0,0,0,1,1,0,-128), (0,0,0,1,1,1,-32),
  (0,0,0,1,1,2,32), (0,0,1,0,1,0,-256), (0,0,1,0,1,1,48), (0,0,1,0,1,2,32), (0,0,1,1,0,0,320),
  (0,0,1,1,0,1,-176), (0,0,1,1,0,2,16), (0,0,1,1,1,0,384), (0,0,1,1,1,1,-128), (0,0,1,1,1,2,-16),
  (0,1,0,0,1,0,-256), (0,1,0,0,1,1,32), (0,1,0,0,1,2,16), (0,1,0,1,0,0,256), (0,1,0,1,0,1,-32),
  (0,1,0,1,0,2,-16), (0,1,0,1,1,0,-256), (0,1,0,1,1,1,224), (0,1,0,1,1,2,-48), (0,1,1,-1,1,0,288),
  (0,1,1,-1,1,1,-128), (0,1,1,-1,1,2,24), (0,1,1,0,0,1,-32), (0,1,1,0,0,2,-16), (0,1,1,0,1,0,-640),
  (0,1,1,0,1,1,416), (0,1,1,0,1,2,-80), (0,1,1,1,-1,0,-288), (0,1,1,1,-1,1,160), (0,1,1,1,-1,2,-8),
  (0,1,1,1,0,0,-512), (0,1,1,1,0,1,192), (0,1,1,1,1,0,256), (0,1,1,1,1,1,-224), (0,1,1,1,1,2,48),
  (1,-1,0,1,1,0,352), (1,-1,0,1,1,1,-144), (1,-1,0,1,1,2,8), (1,-1,1,1,0,0,32), (1,-1,1,1,0,1,-16),
  (1,-1,1,1,0,2,8), (1,0,-1,1,1,0,192), (1,0,-1,1,1,1,-32), (1,0,0,0,1,0,-256), (1,0,0,0,1,1,48),
  (1,0,0,0,1,2,16), (1,0,0,1,0,0,-256), (1,0,0,1,0,1,112), (1,0,0,1,0,2,-16), (1,0,0,1,1,0,-384),
  (1,0,0,1,1,1,192), (1,0,0,1,1,2,-32), (1,0,1,-1,1,0,128), (1,0,1,-1,1,1,-112), (1,0,1,-1,1,2,24),
  (1,0,1,0,0,0,320), (1,0,1,0,0,1,-80), (1,0,1,0,0,2,-16), (1,0,1,0,1,0,-256), (1,0,1,0,1,1,224),
  (1,0,1,0,1,2,-48), (1,0,1,1,-1,0,-128), (1,0,1,1,-1,1,64), (1,0,1,1,-1,2,-8), (1,0,1,1,0,0,-448),
  (1,0,1,1,0,1,160), (1,0,1,1,1,0,128), (1,0,1,1,1,1,-112), (1,0,1,1,1,2,24), (1,1,0,-1,1,0,-96),
  (1,1,0,-1,1,1,48), (1,1,0,0,0,0,192), (1,1,0,0,0,1,-96), (1,1,0,0,1,0,256), (1,1,0,0,1,1,-32),
  (1,1,0,0,1,2,-16), (1,1,0,1,-1,0,-96), (1,1,0,1,-1,1,48), (1,1,0,1,0,0,-256), (1,1,0,1,0,1,32),
  (1,1,0,1,0,2,16), (1,1,0,1,1,0,128), (1,1,0,1,1,1,-112), (1,1,0,1,1,2,24), (1,1,1,-1,0,0,96),
  (1,1,1,-1,0,1,-48), (1,1,1,-1,1,0,-128), (1,1,1,-1,1,1,112), (1,1,1,-1,1,2,-24), (1,1,1,0,-1,0,-192),
  (1,1,1,0,-1,1,96), (1,1,1,0,0,0,-320), (1,1,1,0,0,1,64), (1,1,1,0,0,2,16), (1,1,1,0,1,0,256),
  (1,1,1,0,1,1,-224), (1,1,1,0,1,2,48), (1,1,1,1,-2,0,96), (1,1,1,1,-2,1,-48), (1,1,1,1,-1,0,448),
  (1,1,1,1,-1,1,-176), (1,1,1,1,-1,2,8), (1,1,1,1,0,0,320), (1,1,1,1,0,1,-80), (1,1,1,1,0,2,-8),
  (1,1,1,1,1,0,-128), (1,1,1,1,1,1,112), (1,1,1,1,1,2,-24)]

theorem v3v3_336_344 : same (classVal clsV3V3 inj4 2 (1) 336 344) (litEval lit_v3v3_336_344) = true := by decide +kernel
#print axioms v3v3_336_344

def lit_v3v3_344_352 : List LEntry := [
  (-1,1,1,0,1,0,256), (0,-1,1,1,1,0,-64), (0,-1,1,1,1,1,48), (0,0,0,1,1,0,-384), (0,0,0,1,1,1,96),
  (0,0,1,0,1,0,-256), (0,0,1,1,0,0,128), (0,0,1,1,0,1,-96), (0,0,1,1,1,0,384), (0,0,1,1,1,1,-96),
  (0,1,0,0,1,0,-384), (0,1,0,0,1,1,96), (0,1,0,1,0,0,384), (0,1,0,1,0,1,-96), (0,1,1,-1,1,0,320),
  (0,1,1,-1,1,1,-48), (0,1,1,0,0,0,-256), (0,1,1,0,1,0,-384), (0,1,1,0,1,1,96), (0,1,1,1,-1,0,-64),
  (0,1,1,1,-1,1,48), (0,1,1,1,0,0,-384), (0,1,1,1,0,1,96), (1,-1,0,1,1,0,448), (1,-1,0,1,1,1,-144),
  (1,-1,1,1,0,0,64), (1,-1,1,1,0,1,-48), (1,0,-1,1,1,0,512), (1,0,-1,1,1,1,-192), (1,0,0,0,1,0,-384),
  (1,0,0,0,1,1,96), (1,0,0,1,0,0,-384), (1,0,0,1,0,1,96), (1,0,0,1,1,0,-512), (1,0,0,1,1,1,192),
  (1,0,1,0,0,0,384), (1,0,1,0,0,1,-96), (1,0,1,1,-1,0,-128), (1,0,1,1,-1,1,96), (1,0,1,1,0,0,-512),
  (1,0,1,1,0,1,192), (1,1,0,-1,1,0,-64), (1,1,0,-1,1,1,48), (1,1,0,0,0,0,128), (1,1,0,0,0,1,-96),
  (1,1,0,0,1,0,512), (1,1,0,0,1,1,-192), (1,1,0,1,-1,0,-64), (1,1,0,1,-1,1,48), (1,1,0,1,0,0,-512),
  (1,1,0,1,0,1,192), (1,1,1,-1,0,0,64), (1,1,1,-1,0,1,-48), (1,1,1,0,-1,0,-128), (1,1,1,0,-1,1,96),
  (1,1,1,0,0,0,-512), (1,1,1,0,0,1,192), (1,1,1,1,-2,0,64), (1,1,1,1,-2,1,-48), (1,1,1,1,-1,0,512),
  (1,1,1,1,-1,1,-192), (1,1,1,1,0,0,512), (1,1,1,1,0,1,-192)]

theorem v3v3_344_352 : same (classVal clsV3V3 inj4 2 (1) 344 352) (litEval lit_v3v3_344_352) = true := by decide +kernel
#print axioms v3v3_344_352

def lit_v3v3_352_360 : List LEntry := [
  (-1,0,1,1,1,0,-32), (-1,0,1,1,1,1,16), (-1,0,1,1,1,2,-8), (-1,1,1,0,1,0,224), (-1,1,1,0,1,1,-96),
  (-1,1,1,0,1,2,8), (-1,1,1,1,0,0,32), (-1,1,1,1,0,1,-16), (-1,1,1,1,0,2,8), (0,-1,1,1,1,0,-32),
  (0,-1,1,1,1,1,16), (0,-1,1,1,1,2,-8), (0,0,0,1,1,0,-256), (0,0,0,1,1,1,112), (0,0,0,1,1,2,8),
  (0,0,1,0,1,0,-256), (0,0,1,0,1,1,112), (0,0,1,0,1,2,8), (0,0,1,1,0,1,16), (0,0,1,1,0,2,16),
  (0,0,1,1,1,0,384), (0,0,1,1,1,1,-192), (0,0,1,1,1,2,8), (0,1,-1,1,1,0,128), (0,1,-1,1,1,1,-112),
  (0,1,-1,1,1,2,24), (0,1,0,0,1,1,-112), (0,1,0,0,1,2,40), (0,1,0,1,0,0,320), (0,1,0,1,0,1,-144),
  (0,1,0,1,0,2,8), (0,1,0,1,1,0,-256), (0,1,0,1,1,1,224), (0,1,0,1,1,2,-48), (0,1,1,-1,1,0,160),
  (0,1,1,-1,1,1,-80), (0,1,1,-1,1,2,24), (0,1,1,0,0,1,-32), (0,1,1,0,0,2,8), (0,1,1,0,1,0,-384),
  (0,1,1,0,1,1,256), (0,1,1,0,1,2,-56), (0,1,1,1,-1,0,32), (0,1,1,1,-1,1,-32), (0,1,1,1,-1,2,-8),
  (0,1,1,1,0,0,-448), (0,1,1,1,0,1,224), (0,1,1,1,0,2,-24), (0,1,1,1,1,0,128), (0,1,1,1,1,1,-112),
  (0,1,1,1,1,2,24), (1,-1,0,1,1,0,224), (1,-1,0,1,1,1,-96), (1,-1,0,1,1,2,8), (1,-1,1,1,0,0,32),
  (1,-1,1,1,0,1,-16), (1,-1,1,1,0,2,8), (1,0,-1,1,1,0,160), (1,0,-1,1,1,1,-80), (1,0,-1,1,1,2,24),
  (1,0,0,0,1,1,-112), (1,0,0,0,1,2,40), (1,0,0,1,0,1,-32), (1,0,0,1,0,2,8), (1,0,0,1,1,0,-384),
  (1,0,0,1,1,1,256), (1,0,0,1,1,2,-56), (1,0,1,-1,1,0,128), (1,0,1,-1,1,1,-112), (1,0,1,-1,1,2,24),
  (1,0,1,0,0,0,320), (1,0,1,0,0,1,-144), (1,0,1,0,0,2,8), (1,0,1,0,1,0,-256), (1,0,1,0,1,1,224),
  (1,0,1,0,1,2,-48), (1,0,1,1,-1,0,32), (1,0,1,1,-1,1,-32), (1,0,1,1,-1,2,-8), (1,0,1,1,0,0,-448),
  (1,0,1,1,0,1,224), (1,0,1,1,0,2,-24), (1,0,1,1,1,0,128), (1,0,1,1,1,1,-112), (1,0,1,1,1,2,24),
  (1,1,-1,0,1,0,-96), (1,1,-1,0,1,1,48), (1,1,-1,1,0,0,96), (1,1,-1,1,0,1,-48), (1,1,-1,1,1,0,-128),
  (1,1,-1,1,1,1,112), (1,1,-1,1,1,2,-24), (1,1,0,-1,1,0,-96), (1,1,0,-1,1,1,48), (1,1,0,0,0,0,128),
  (1,1,0,0,0,1,-48), (1,1,0,0,1,1,128), (1,1,0,0,1,2,-40), (1,1,0,1,-1,0,-32), (1,1,0,1,0,0,-320),
  (1,1,0,1,0,1,128), (1,1,0,1,0,2,-8), (1,1,0,1,1,0,256), (1,1,0,1,1,1,-224), (1,1,0,1,1,2,48),
  (1,1,1,-1,0,0,96), (1,1,1,-1,0,1,-48), (1,1,1,-1,1,0,-128), (1,1,1,-1,1,1,112), (1,1,1,-1,1,2,-24),
  (1,1,1,0,-1,0,-32), (1,1,1,0,0,0,-320), (1,1,1,0,0,1,128), (1,1,1,0,0,2,-8), (1,1,1,0,1,0,256),
  (1,1,1,0,1,1,-224), (1,1,1,0,1,2,48), (1,1,1,1,-2,0,-64), (1,1,1,1,-2,1,48), (1,1,1,1,-1,0,256),
  (1,1,1,1,-1,1,-96), (1,1,1,1,-1,2,8), (1,1,1,1,0,0,320), (1,1,1,1,0,1,-144), (1,1,1,1,0,2,16),
  (1,1,1,1,1,0,-128), (1,1,1,1,1,1,112), (1,1,1,1,1,2,-24)]

theorem v3v3_352_360 : same (classVal clsV3V3 inj4 2 (1) 352 360) (litEval lit_v3v3_352_360) = true := by decide +kernel
#print axioms v3v3_352_360

def lit_v3v3_360_368 : List LEntry := []

theorem v3v3_360_368 : same (classVal clsV3V3 inj4 2 (1) 360 368) (litEval lit_v3v3_360_368) = true := by decide +kernel
#print axioms v3v3_360_368

def lit_v3v3_368_372 : List LEntry := []

theorem v3v3_368_372 : same (classVal clsV3V3 inj4 2 (1) 368 372) (litEval lit_v3v3_368_372) = true := by decide +kernel
#print axioms v3v3_368_372

/-! ### class v4 : 24 matchings (24 connected) -/

theorem count_v4 : (pairsOf clsV4).length = 24 := by decide +kernel
#print axioms count_v4

def lit_v4_0_8 : List LEntry := [
  (0,0,1,1,0,0,-256), (0,0,1,1,0,1,200), (0,0,1,1,0,2,-32), (0,1,0,1,0,0,352), (0,1,0,1,0,1,-356),
  (0,1,0,1,0,2,104), (0,1,0,1,0,3,-8), (0,1,1,0,0,0,96), (0,1,1,0,0,1,-164), (0,1,1,0,0,2,72),
  (0,1,1,0,0,3,-8), (0,1,1,1,-1,0,256), (0,1,1,1,-1,1,-200), (0,1,1,1,-1,2,32), (0,1,1,1,0,0,-352),
  (0,1,1,1,0,1,356), (0,1,1,1,0,2,-104), (0,1,1,1,0,3,8), (1,0,0,1,0,0,96), (1,0,0,1,0,1,-164),
  (1,0,0,1,0,2,72), (1,0,0,1,0,3,-8), (1,0,1,0,0,0,352), (1,0,1,0,0,1,-356), (1,0,1,0,0,2,104),
  (1,0,1,0,0,3,-8), (1,0,1,1,-1,0,256), (1,0,1,1,-1,1,-200), (1,0,1,1,-1,2,32), (1,0,1,1,0,0,-352),
  (1,0,1,1,0,1,356), (1,0,1,1,0,2,-104), (1,0,1,1,0,3,8), (1,1,0,0,0,0,-256), (1,1,0,0,0,1,200),
  (1,1,0,0,0,2,-32), (1,1,0,1,-1,0,256), (1,1,0,1,-1,1,-200), (1,1,0,1,-1,2,32), (1,1,0,1,0,0,-352),
  (1,1,0,1,0,1,356), (1,1,0,1,0,2,-104), (1,1,0,1,0,3,8), (1,1,1,0,-1,0,256), (1,1,1,0,-1,1,-200),
  (1,1,1,0,-1,2,32), (1,1,1,0,0,0,-352), (1,1,1,0,0,1,356), (1,1,1,0,0,2,-104), (1,1,1,0,0,3,8),
  (1,1,1,1,-2,0,-256), (1,1,1,1,-2,1,200), (1,1,1,1,-2,2,-32), (1,1,1,1,-1,1,8), (1,1,1,1,0,0,352),
  (1,1,1,1,0,1,-356), (1,1,1,1,0,2,104), (1,1,1,1,0,3,-8)]

theorem v4_0_8 : same (classVal clsV4 inj3 2 (-1) 0 8) (litEval lit_v4_0_8) = true := by decide +kernel
#print axioms v4_0_8

def lit_v4_8_16 : List LEntry := [
  (0,0,1,1,0,0,-512), (0,0,1,1,0,1,400), (0,0,1,1,0,2,-64), (0,1,0,1,0,0,704), (0,1,0,1,0,1,-712),
  (0,1,0,1,0,2,208), (0,1,0,1,0,3,-16), (0,1,1,0,0,0,192), (0,1,1,0,0,1,-328), (0,1,1,0,0,2,144),
  (0,1,1,0,0,3,-16), (0,1,1,1,-1,0,512), (0,1,1,1,-1,1,-400), (0,1,1,1,-1,2,64), (0,1,1,1,0,0,-704),
  (0,1,1,1,0,1,712), (0,1,1,1,0,2,-208), (0,1,1,1,0,3,16), (1,0,0,1,0,0,192), (1,0,0,1,0,1,-328),
  (1,0,0,1,0,2,144), (1,0,0,1,0,3,-16), (1,0,1,0,0,0,704), (1,0,1,0,0,1,-712), (1,0,1,0,0,2,208),
  (1,0,1,0,0,3,-16), (1,0,1,1,-1,0,512), (1,0,1,1,-1,1,-400), (1,0,1,1,-1,2,64), (1,0,1,1,0,0,-704),
  (1,0,1,1,0,1,712), (1,0,1,1,0,2,-208), (1,0,1,1,0,3,16), (1,1,0,0,0,0,-512), (1,1,0,0,0,1,400),
  (1,1,0,0,0,2,-64), (1,1,0,1,-1,0,512), (1,1,0,1,-1,1,-400), (1,1,0,1,-1,2,64), (1,1,0,1,0,0,-704),
  (1,1,0,1,0,1,712), (1,1,0,1,0,2,-208), (1,1,0,1,0,3,16), (1,1,1,0,-1,0,512), (1,1,1,0,-1,1,-400),
  (1,1,1,0,-1,2,64), (1,1,1,0,0,0,-704), (1,1,1,0,0,1,712), (1,1,1,0,0,2,-208), (1,1,1,0,0,3,16),
  (1,1,1,1,-2,0,-512), (1,1,1,1,-2,1,400), (1,1,1,1,-2,2,-64), (1,1,1,1,-1,1,16), (1,1,1,1,0,0,704),
  (1,1,1,1,0,1,-712), (1,1,1,1,0,2,208), (1,1,1,1,0,3,-16)]

theorem v4_8_16 : same (classVal clsV4 inj3 2 (-1) 8 16) (litEval lit_v4_8_16) = true := by decide +kernel
#print axioms v4_8_16

def lit_v4_16_24 : List LEntry := [
  (0,0,1,1,0,0,-256), (0,0,1,1,0,1,200), (0,0,1,1,0,2,-32), (0,1,0,1,0,0,352), (0,1,0,1,0,1,-356),
  (0,1,0,1,0,2,104), (0,1,0,1,0,3,-8), (0,1,1,0,0,0,96), (0,1,1,0,0,1,-164), (0,1,1,0,0,2,72),
  (0,1,1,0,0,3,-8), (0,1,1,1,-1,0,256), (0,1,1,1,-1,1,-200), (0,1,1,1,-1,2,32), (0,1,1,1,0,0,-352),
  (0,1,1,1,0,1,356), (0,1,1,1,0,2,-104), (0,1,1,1,0,3,8), (1,0,0,1,0,0,96), (1,0,0,1,0,1,-164),
  (1,0,0,1,0,2,72), (1,0,0,1,0,3,-8), (1,0,1,0,0,0,352), (1,0,1,0,0,1,-356), (1,0,1,0,0,2,104),
  (1,0,1,0,0,3,-8), (1,0,1,1,-1,0,256), (1,0,1,1,-1,1,-200), (1,0,1,1,-1,2,32), (1,0,1,1,0,0,-352),
  (1,0,1,1,0,1,356), (1,0,1,1,0,2,-104), (1,0,1,1,0,3,8), (1,1,0,0,0,0,-256), (1,1,0,0,0,1,200),
  (1,1,0,0,0,2,-32), (1,1,0,1,-1,0,256), (1,1,0,1,-1,1,-200), (1,1,0,1,-1,2,32), (1,1,0,1,0,0,-352),
  (1,1,0,1,0,1,356), (1,1,0,1,0,2,-104), (1,1,0,1,0,3,8), (1,1,1,0,-1,0,256), (1,1,1,0,-1,1,-200),
  (1,1,1,0,-1,2,32), (1,1,1,0,0,0,-352), (1,1,1,0,0,1,356), (1,1,1,0,0,2,-104), (1,1,1,0,0,3,8),
  (1,1,1,1,-2,0,-256), (1,1,1,1,-2,1,200), (1,1,1,1,-2,2,-32), (1,1,1,1,-1,1,8), (1,1,1,1,0,0,352),
  (1,1,1,1,0,1,-356), (1,1,1,1,0,2,104), (1,1,1,1,0,3,-8)]

theorem v4_16_24 : same (classVal clsV4 inj3 2 (-1) 16 24) (litEval lit_v4_16_24) = true := by decide +kernel
#print axioms v4_16_24

/-! ### class gh : 10 matchings (8 connected) -/

theorem count_gh : (pairsOf clsGH).length = 10 := by decide +kernel
#print axioms count_gh

def lit_gh_0_8 : List LEntry := [
  (-1,2,0,0,1,0,256), (-1,2,0,0,1,1,-96), (0,0,0,1,1,0,-128), (0,0,0,1,1,1,96), (0,0,1,0,1,0,-64),
  (0,0,1,0,1,1,48), (0,1,-1,1,1,0,-256), (0,1,-1,1,1,1,96), (0,1,0,0,1,1,-96), (0,1,0,1,0,0,256),
  (0,1,0,1,0,1,-192), (0,1,0,1,1,0,256), (0,1,0,1,1,1,-96), (0,1,1,-1,1,0,128), (0,1,1,-1,1,1,-48),
  (0,2,-1,0,1,0,-256), (0,2,-1,0,1,1,96), (0,2,-1,1,0,0,256), (0,2,-1,1,0,1,-96), (0,2,0,-1,1,0,128),
  (0,2,0,0,0,1,-96), (0,2,0,0,1,0,-256), (0,2,0,0,1,1,96), (0,2,0,1,-1,0,-128), (0,2,0,1,-1,1,96),
  (0,2,0,1,0,0,-256), (0,2,0,1,0,1,96), (1,0,-1,1,1,0,256), (1,0,-1,1,1,1,-96), (1,0,0,0,1,1,-48),
  (1,0,1,-1,1,0,-128), (1,0,1,-1,1,1,48), (1,0,1,0,0,0,128), (1,0,1,0,0,1,-96), (1,0,1,0,1,0,128),
  (1,0,1,0,1,1,-48), (1,1,-2,1,1,0,256), (1,1,-2,1,1,1,-96), (1,1,-1,0,1,0,-256), (1,1,-1,0,1,1,96),
  (1,1,-1,1,0,0,-256), (1,1,-1,1,0,1,96), (1,1,-1,1,1,0,-256), (1,1,-1,1,1,1,96), (1,1,0,-1,1,0,-128),
  (1,1,0,-1,1,1,48), (1,1,0,0,0,0,384), (1,1,0,0,0,1,-144), (1,1,0,1,0,0,-256), (1,1,0,1,0,1,96),
  (1,1,1,-2,1,0,128), (1,1,1,-2,1,1,-48), (1,1,1,-1,0,0,-128), (1,1,1,-1,0,1,48), (1,1,1,-1,1,0,-128),
  (1,1,1,-1,1,1,48), (1,1,1,0,0,0,-128), (1,1,1,0,0,1,48), (1,2,-1,0,1,0,256), (1,2,-1,0,1,1,-96),
  (1,2,-1,1,0,0,-256), (1,2,-1,1,0,1,96), (1,2,0,0,0,0,-256), (1,2,0,0,0,1,96), (1,2,0,1,-1,0,256),
  (1,2,0,1,-1,1,-96), (1,2,0,1,0,0,256), (1,2,0,1,0,1,-96), (2,-1,0,0,1,0,128), (2,-1,0,0,1,1,-48),
  (2,0,-1,0,1,0,64), (2,0,0,-1,1,0,-128), (2,0,0,-1,1,1,48), (2,0,0,0,0,1,-48), (2,0,0,0,1,0,-128),
  (2,0,0,0,1,1,48), (2,0,1,-1,0,0,128), (2,0,1,-1,0,1,-48), (2,0,1,0,-1,0,-64), (2,0,1,0,-1,1,48),
  (2,0,1,0,0,0,-128), (2,0,1,0,0,1,48), (2,1,0,-1,1,0,128), (2,1,0,-1,1,1,-48), (2,1,0,0,0,0,-128),
  (2,1,0,0,0,1,48), (2,1,1,-1,0,0,-128), (2,1,1,-1,0,1,48), (2,1,1,0,-1,0,128), (2,1,1,0,-1,1,-48),
  (2,1,1,0,0,0,128), (2,1,1,0,0,1,-48)]

theorem gh_0_8 : same (classVal clsGH inj4 2 (1) 0 8) (litEval lit_gh_0_8) = true := by decide +kernel
#print axioms gh_0_8

def lit_gh_8_10 : List LEntry := [
  (0,0,1,0,1,0,-64), (0,0,1,0,1,1,48), (0,1,1,-1,1,0,128), (0,1,1,-1,1,1,-48), (1,0,0,0,1,1,-48),
  (1,0,1,-1,1,0,-128), (1,0,1,-1,1,1,48), (1,0,1,0,0,0,128), (1,0,1,0,0,1,-96), (1,0,1,0,1,0,128),
  (1,0,1,0,1,1,-48), (1,1,0,-1,1,0,-128), (1,1,0,-1,1,1,48), (1,1,0,0,0,0,128), (1,1,0,0,0,1,-48),
  (1,1,1,-2,1,0,128), (1,1,1,-2,1,1,-48), (1,1,1,-1,0,0,-128), (1,1,1,-1,0,1,48), (1,1,1,-1,1,0,-128),
  (1,1,1,-1,1,1,48), (1,1,1,0,0,0,-128), (1,1,1,0,0,1,48), (2,-1,0,0,1,0,128), (2,-1,0,0,1,1,-48),
  (2,0,-1,0,1,0,64), (2,0,0,-1,1,0,-128), (2,0,0,-1,1,1,48), (2,0,0,0,0,1,-48), (2,0,0,0,1,0,-128),
  (2,0,0,0,1,1,48), (2,0,1,-1,0,0,128), (2,0,1,-1,0,1,-48), (2,0,1,0,-1,0,-64), (2,0,1,0,-1,1,48),
  (2,0,1,0,0,0,-128), (2,0,1,0,0,1,48), (2,1,0,-1,1,0,128), (2,1,0,-1,1,1,-48), (2,1,0,0,0,0,-128),
  (2,1,0,0,0,1,48), (2,1,1,-1,0,0,-128), (2,1,1,-1,0,1,48), (2,1,1,0,-1,0,128), (2,1,1,0,-1,1,-48),
  (2,1,1,0,0,0,128), (2,1,1,0,0,1,-48)]

theorem gh_8_10 : same (classVal clsGH inj4 2 (1) 8 10) (litEval lit_gh_8_10) = true := by decide +kernel
#print axioms gh_8_10

/-! ### class t1a : 36 matchings (36 connected) -/

theorem count_t1a : (pairsOf clsT1a).length = 36 := by decide +kernel
#print axioms count_t1a

def lit_t1a_0_8 : List LEntry := [
  (-1,1,0,1,1,0,-768), (-1,1,0,1,1,1,608), (-1,1,0,1,1,2,-112), (0,0,0,1,1,0,768), (0,0,0,1,1,1,128),
  (0,0,0,1,1,2,-368), (0,1,-1,1,1,0,-256), (0,1,-1,1,1,1,416), (0,1,-1,1,1,2,-144), (0,1,0,0,1,1,-32),
  (0,1,0,1,0,0,256), (0,1,0,1,0,1,-384), (0,1,0,1,0,2,144), (0,1,0,1,1,0,1792), (0,1,0,1,1,1,-1632),
  (0,1,0,1,1,2,368), (1,-1,0,1,1,0,-1024), (1,-1,0,1,1,1,1024), (1,-1,0,1,1,2,-256), (1,0,-1,1,1,0,-256),
  (1,0,-1,1,1,1,416), (1,0,-1,1,1,2,-144), (1,0,0,1,0,0,256), (1,0,0,1,0,1,-416), (1,0,0,1,0,2,144),
  (1,0,0,1,1,0,2048), (1,0,0,1,1,1,-2048), (1,0,0,1,1,2,512), (1,1,-1,1,1,0,256), (1,1,-1,1,1,1,-416),
  (1,1,-1,1,1,2,144), (1,1,0,1,0,0,-256), (1,1,0,1,0,1,416), (1,1,0,1,0,2,-144), (1,1,0,1,1,0,-1024),
  (1,1,0,1,1,1,1024), (1,1,0,1,1,2,-256)]

theorem t1a_0_8 : same (classVal clsT1a inj3 2 (-4) 0 8) (litEval lit_t1a_0_8) = true := by decide +kernel
#print axioms t1a_0_8

def lit_t1a_8_16 : List LEntry := [
  (-1,1,0,1,1,0,-768), (-1,1,0,1,1,1,608), (-1,1,0,1,1,2,-112), (0,-1,1,1,1,0,512), (0,-1,1,1,1,1,-576),
  (0,-1,1,1,1,2,160), (0,0,0,1,1,0,-256), (0,0,0,1,1,1,1280), (0,0,0,1,1,2,-688), (0,0,1,0,1,0,-1536),
  (0,0,1,0,1,1,1984), (0,0,1,0,1,2,-640), (0,0,1,1,0,0,-512), (0,0,1,1,0,1,576), (0,0,1,1,0,2,-160),
  (0,0,1,1,1,0,1024), (0,0,1,1,1,1,-1408), (0,0,1,1,1,2,480), (0,1,-1,1,1,0,256), (0,1,-1,1,1,1,-160),
  (0,1,-1,1,1,2,16), (0,1,0,0,1,0,-512), (0,1,0,0,1,1,288), (0,1,0,1,0,0,256), (0,1,0,1,0,1,-128),
  (0,1,0,1,0,2,-16), (0,1,0,1,1,0,1280), (0,1,0,1,1,1,-1056), (0,1,0,1,1,2,208), (1,-1,0,1,1,1,-128),
  (1,-1,0,1,1,2,64), (1,-1,1,1,0,0,-512), (1,-1,1,1,0,1,576), (1,-1,1,1,0,2,-160), (1,0,-1,1,1,0,768),
  (1,0,-1,1,1,1,-736), (1,0,-1,1,1,2,176), (1,0,0,1,0,0,-1280), (1,0,0,1,0,1,1312), (1,0,0,1,0,2,-336),
  (1,0,0,1,1,0,512), (1,0,0,1,1,1,-320), (1,0,0,1,1,2,32), (1,0,1,1,-1,0,512), (1,0,1,1,-1,1,-576),
  (1,0,1,1,-1,2,160), (1,0,1,1,0,0,512), (1,0,1,1,0,1,-576), (1,0,1,1,0,2,160), (1,1,-1,1,1,0,-256),
  (1,1,-1,1,1,1,160), (1,1,-1,1,1,2,-16), (1,1,0,1,0,0,256), (1,1,0,1,0,1,-160), (1,1,0,1,0,2,16),
  (1,1,0,1,1,0,-512), (1,1,0,1,1,1,448), (1,1,0,1,1,2,-96)]

theorem t1a_8_16 : same (classVal clsT1a inj3 2 (-4) 8 16) (litEval lit_t1a_8_16) = true := by decide +kernel
#print axioms t1a_8_16

def lit_t1a_16_24 : List LEntry := [
  (0,-1,1,1,1,0,1536), (0,-1,1,1,1,1,-832), (0,-1,1,1,1,2,32), (0,0,0,1,1,0,-2048), (0,0,0,1,1,1,1216),
  (0,0,0,1,1,2,-96), (0,0,1,0,1,0,-3584), (0,0,1,0,1,1,2048), (0,0,1,0,1,2,-128), (0,0,1,1,0,0,-1536),
  (0,0,1,1,0,1,832), (0,0,1,1,0,2,-32), (0,0,1,1,1,0,2048), (0,0,1,1,1,1,-1216), (0,0,1,1,1,2,96),
  (1,-1,0,1,1,0,2560), (1,-1,0,1,1,1,-1472), (1,-1,0,1,1,2,32), (1,-1,1,1,0,0,-1536), (1,-1,1,1,0,1,832),
  (1,-1,1,1,0,2,-32), (1,0,-1,1,1,0,2048), (1,0,-1,1,1,1,-1152), (1,0,-1,1,1,2,32), (1,0,0,0,1,0,-512),
  (1,0,0,0,1,1,320), (1,0,0,1,0,0,-3584), (1,0,0,1,0,1,1984), (1,0,0,1,0,2,-64), (1,0,0,1,1,0,-2048),
  (1,0,0,1,1,1,1152), (1,0,0,1,1,2,-32), (1,0,1,0,0,0,512), (1,0,1,0,0,1,-320), (1,0,1,1,-1,0,1536),
  (1,0,1,1,-1,1,-832), (1,0,1,1,-1,2,32), (1,0,1,1,0,0,1024), (1,0,1,1,0,1,-512), (1,0,1,1,0,2,32)]

theorem t1a_16_24 : same (classVal clsT1a inj3 2 (-4) 16 24) (litEval lit_t1a_16_24) = true := by decide +kernel
#print axioms t1a_16_24

def lit_t1a_24_32 : List LEntry := [
  (0,-1,1,1,1,0,256), (0,-1,1,1,1,1,-416), (0,-1,1,1,1,2,160), (0,0,0,1,1,0,-1024), (0,0,0,1,1,1,1152),
  (0,0,0,1,1,2,-320), (0,0,1,0,1,0,-1280), (0,0,1,0,1,1,1568), (0,0,1,0,1,2,-480), (0,0,1,1,0,0,-256),
  (0,0,1,1,0,1,416), (0,0,1,1,0,2,-160), (0,0,1,1,1,0,1024), (0,0,1,1,1,1,-1152), (0,0,1,1,1,2,320),
  (1,-1,0,1,1,0,1280), (1,-1,0,1,1,1,-1056), (1,-1,0,1,1,2,160), (1,-1,1,1,0,0,-256), (1,-1,1,1,0,1,416),
  (1,-1,1,1,0,2,-160), (1,0,-1,1,1,0,512), (1,0,-1,1,1,1,-320), (1,0,0,0,1,0,-768), (1,0,0,0,1,1,736),
  (1,0,0,0,1,2,-160), (1,0,0,1,0,0,-768), (1,0,0,1,0,1,736), (1,0,0,1,0,2,-160), (1,0,0,1,1,0,-512),
  (1,0,0,1,1,1,320), (1,0,1,0,0,0,768), (1,0,1,0,0,1,-736), (1,0,1,0,0,2,160), (1,0,1,1,-1,0,256),
  (1,0,1,1,-1,1,-416), (1,0,1,1,-1,2,160), (1,0,1,1,0,0,-512), (1,0,1,1,0,1,320)]

theorem t1a_24_32 : same (classVal clsT1a inj3 2 (-4) 24 32) (litEval lit_t1a_24_32) = true := by decide +kernel
#print axioms t1a_24_32

def lit_t1a_32_36 : List LEntry := [
  (0,-1,1,1,1,0,768), (0,-1,1,1,1,1,-416), (0,-1,1,1,1,2,32), (0,0,0,1,1,0,-1024), (0,0,0,1,1,1,576),
  (0,0,0,1,1,2,-64), (0,0,1,0,1,0,-1792), (0,0,1,0,1,1,992), (0,0,1,0,1,2,-96), (0,0,1,1,0,0,-768),
  (0,0,1,1,0,1,416), (0,0,1,1,0,2,-32), (0,0,1,1,1,0,1024), (0,0,1,1,1,1,-576), (0,0,1,1,1,2,64),
  (1,-1,0,1,1,0,1280), (1,-1,0,1,1,1,-672), (1,-1,0,1,1,2,32), (1,-1,1,1,0,0,-768), (1,-1,1,1,0,1,416),
  (1,-1,1,1,0,2,-32), (1,0,-1,1,1,0,1024), (1,0,-1,1,1,1,-512), (1,0,0,0,1,0,-256), (1,0,0,0,1,1,160),
  (1,0,0,0,1,2,-32), (1,0,0,1,0,0,-1792), (1,0,0,1,0,1,928), (1,0,0,1,0,2,-32), (1,0,0,1,1,0,-1024),
  (1,0,0,1,1,1,512), (1,0,1,0,0,0,256), (1,0,1,0,0,1,-160), (1,0,1,0,0,2,32), (1,0,1,1,-1,0,768),
  (1,0,1,1,-1,1,-416), (1,0,1,1,-1,2,32), (1,0,1,1,0,0,512), (1,0,1,1,0,1,-256)]

theorem t1a_32_36 : same (classVal clsT1a inj3 2 (-4) 32 36) (litEval lit_t1a_32_36) = true := by decide +kernel
#print axioms t1a_32_36

/-! ### class t1b : 36 matchings (36 connected) -/

theorem count_t1b : (pairsOf clsT1b).length = 36 := by decide +kernel
#print axioms count_t1b

def lit_t1b_0_8 : List LEntry := [
  (-1,1,0,1,1,0,-768), (-1,1,0,1,1,1,736), (-1,1,0,1,1,2,-176), (0,0,0,1,1,0,768), (0,0,0,1,1,1,128),
  (0,0,0,1,1,2,-368), (0,1,-1,1,1,1,-128), (0,1,-1,1,1,2,64), (0,1,0,0,1,0,512), (0,1,0,0,1,1,-416),
  (0,1,0,0,1,2,80), (0,1,0,1,0,0,-512), (0,1,0,1,0,1,544), (0,1,0,1,0,2,-144), (0,1,0,1,1,0,1536),
  (0,1,0,1,1,1,-1344), (0,1,0,1,1,2,288), (1,-1,0,1,1,0,-1024), (1,-1,0,1,1,1,896), (1,-1,0,1,1,2,-192),
  (1,0,-1,1,1,0,-256), (1,0,-1,1,1,1,32), (1,0,-1,1,1,2,64), (1,0,0,0,1,0,256), (1,0,0,0,1,1,-288),
  (1,0,0,0,1,2,80), (1,0,0,1,0,1,256), (1,0,0,1,0,2,-144), (1,0,0,1,1,0,1792), (1,0,0,1,1,1,-1504),
  (1,0,0,1,1,2,304), (1,1,-1,1,1,1,128), (1,1,-1,1,1,2,-64), (1,1,0,0,1,0,-256), (1,1,0,0,1,1,288),
  (1,1,0,0,1,2,-80), (1,1,0,1,0,0,256), (1,1,0,1,0,1,-416), (1,1,0,1,0,2,144), (1,1,0,1,1,0,-768),
  (1,1,0,1,1,1,608), (1,1,0,1,1,2,-112)]

theorem t1b_0_8 : same (classVal clsT1b inj3 2 (-4) 0 8) (litEval lit_t1b_0_8) = true := by decide +kernel
#print axioms t1b_0_8

def lit_t1b_8_16 : List LEntry := [
  (0,0,0,1,1,0,1536), (0,0,0,1,1,1,-1120), (0,0,0,1,1,2,176), (0,1,0,0,1,0,-768), (0,1,0,0,1,1,672),
  (0,1,0,0,1,2,-176), (0,1,0,1,0,0,-1792), (0,1,0,1,0,1,1568), (0,1,0,1,0,2,-368), (1,-1,0,1,1,0,-384),
  (1,-1,0,1,1,1,240), (1,-1,0,1,1,2,-16), (1,0,-1,1,1,0,-1920), (1,0,-1,1,1,1,1360), (1,0,-1,1,1,2,-192),
  (1,0,0,0,1,0,384), (1,0,0,0,1,1,-240), (1,0,0,0,1,2,16), (1,0,0,1,0,0,-1024), (1,0,0,1,0,1,1120),
  (1,0,0,1,0,2,-368), (1,0,0,1,1,0,384), (1,0,0,1,1,1,-240), (1,0,0,1,1,2,16), (1,1,-1,0,1,0,1152),
  (1,1,-1,0,1,1,-912), (1,1,-1,0,1,2,192), (1,1,-1,1,0,0,-1152), (1,1,-1,1,0,1,912), (1,1,-1,1,0,2,-192),
  (1,1,0,0,0,0,-1152), (1,1,0,0,0,1,912), (1,1,0,0,0,2,-192), (1,1,0,0,1,0,-384), (1,1,0,0,1,1,240),
  (1,1,0,0,1,2,-16), (1,1,0,1,-1,0,1152), (1,1,0,1,-1,1,-912), (1,1,0,1,-1,2,192), (1,1,0,1,0,0,2944),
  (1,1,0,1,0,1,-2480), (1,1,0,1,0,2,560)]

theorem t1b_8_16 : same (classVal clsT1b inj3 2 (-4) 8 16) (litEval lit_t1b_8_16) = true := by decide +kernel
#print axioms t1b_8_16

def lit_t1b_16_24 : List LEntry := [
  (-1,1,1,0,1,0,-256), (-1,1,1,0,1,1,448), (-1,1,1,0,1,2,-192), (0,0,0,1,1,0,512), (0,0,0,1,1,1,-288),
  (0,0,1,0,1,1,448), (0,0,1,0,1,2,-288), (0,1,0,0,1,0,-768), (0,1,0,0,1,1,576), (0,1,0,0,1,2,-96),
  (0,1,0,1,0,0,-512), (0,1,0,1,0,1,320), (0,1,0,1,0,2,-32), (0,1,1,-1,1,0,768), (0,1,1,-1,1,1,-448),
  (0,1,1,0,0,0,-256), (0,1,1,0,0,2,96), (0,1,1,0,1,0,768), (0,1,1,0,1,1,-896), (0,1,1,0,1,2,288),
  (1,-1,0,1,1,0,-128), (1,-1,0,1,1,1,80), (1,-1,1,0,1,0,-512), (1,-1,1,0,1,1,448), (1,-1,1,0,1,2,-96),
  (1,0,-1,1,1,0,-640), (1,0,-1,1,1,1,368), (1,0,0,0,1,0,-384), (1,0,0,0,1,1,368), (1,0,0,0,1,2,-96),
  (1,0,0,1,0,0,-256), (1,0,0,1,0,1,160), (1,0,0,1,0,2,-32), (1,0,0,1,1,0,128), (1,0,0,1,1,1,-80),
  (1,0,1,0,0,0,512), (1,0,1,0,0,1,-448), (1,0,1,0,0,2,96), (1,0,1,0,1,0,1024), (1,0,1,0,1,1,-896),
  (1,0,1,0,1,2,192), (1,1,-1,0,1,0,384), (1,1,-1,0,1,1,-208), (1,1,-1,1,0,0,-384), (1,1,-1,1,0,1,208),
  (1,1,0,0,0,0,-384), (1,1,0,0,0,1,208), (1,1,0,0,1,0,384), (1,1,0,0,1,1,-368), (1,1,0,0,1,2,96),
  (1,1,0,1,-1,0,384), (1,1,0,1,-1,1,-208), (1,1,0,1,0,0,896), (1,1,0,1,0,1,-528), (1,1,0,1,0,2,32),
  (1,1,1,0,0,0,-512), (1,1,1,0,0,1,448), (1,1,1,0,0,2,-96), (1,1,1,0,1,0,-512), (1,1,1,0,1,1,448),
  (1,1,1,0,1,2,-96)]

theorem t1b_16_24 : same (classVal clsT1b inj3 2 (-4) 16 24) (litEval lit_t1b_16_24) = true := by decide +kernel
#print axioms t1b_16_24

def lit_t1b_24_32 : List LEntry := [
  (-1,1,1,0,1,0,768), (-1,1,1,0,1,1,-544), (-1,1,1,0,1,2,112), (0,0,1,0,1,0,256), (0,0,1,0,1,2,-96),
  (0,1,0,0,1,0,-1024), (0,1,0,0,1,1,832), (0,1,0,0,1,2,-192), (0,1,1,-1,1,0,1024), (0,1,1,-1,1,1,-704),
  (0,1,1,-1,1,2,128), (0,1,1,0,0,0,-2048), (0,1,1,0,0,1,1536), (0,1,1,0,0,2,-320), (0,1,1,0,1,0,-512),
  (0,1,1,0,1,1,256), (0,1,1,0,1,2,-32), (1,-1,1,0,1,0,-256), (1,-1,1,0,1,1,160), (1,-1,1,0,1,2,-16),
  (1,0,0,0,1,0,-2304), (1,0,0,0,1,1,1792), (1,0,0,0,1,2,-384), (1,0,1,-1,1,1,128), (1,0,1,-1,1,2,-64),
  (1,0,1,0,0,0,256), (1,0,1,0,0,1,-256), (1,0,1,0,0,2,64), (1,0,1,0,1,0,512), (1,0,1,0,1,1,-448),
  (1,0,1,0,1,2,96), (1,1,0,-1,1,0,1024), (1,1,0,-1,1,1,-832), (1,1,0,-1,1,2,192), (1,1,0,0,0,0,-1024),
  (1,1,0,0,0,1,832), (1,1,0,0,0,2,-192), (1,1,0,0,1,0,1024), (1,1,0,0,1,1,-832), (1,1,0,0,1,2,192),
  (1,1,1,-1,0,0,-1024), (1,1,1,-1,0,1,832), (1,1,1,-1,0,2,-192), (1,1,1,-1,1,1,-128), (1,1,1,-1,1,2,64),
  (1,1,1,0,-1,0,1024), (1,1,1,0,-1,1,-832), (1,1,1,0,-1,2,192), (1,1,1,0,0,0,1024), (1,1,1,0,0,1,-704),
  (1,1,1,0,0,2,128), (1,1,1,0,1,0,-256), (1,1,1,0,1,1,288), (1,1,1,0,1,2,-80)]

theorem t1b_24_32 : same (classVal clsT1b inj3 2 (-4) 24 32) (litEval lit_t1b_24_32) = true := by decide +kernel
#print axioms t1b_24_32

def lit_t1b_32_36 : List LEntry := [
  (-1,1,1,0,1,0,768), (-1,1,1,0,1,1,-448), (0,0,1,0,1,0,-256), (0,0,1,0,1,1,160), (0,1,0,0,1,0,-1024),
  (0,1,0,0,1,1,896), (0,1,0,0,1,2,-192), (0,1,1,-1,1,0,1024), (0,1,1,-1,1,1,-608), (0,1,1,0,0,0,-1280),
  (0,1,1,0,0,1,736), (0,1,1,0,1,0,-768), (0,1,1,0,1,1,448), (1,0,0,0,1,0,-1536), (1,0,0,0,1,1,1184),
  (1,0,0,0,1,2,-192), (1,0,1,0,0,0,256), (1,0,1,0,0,1,-160), (1,1,0,-1,1,0,512), (1,1,0,-1,1,1,-288),
  (1,1,0,0,0,0,-512), (1,1,0,0,0,1,288), (1,1,0,0,1,0,1024), (1,1,0,0,1,1,-896), (1,1,0,0,1,2,192),
  (1,1,1,-1,0,0,-512), (1,1,1,-1,0,1,288), (1,1,1,0,-1,0,512), (1,1,1,0,-1,1,-288), (1,1,1,0,0,0,256),
  (1,1,1,0,0,1,-128)]

theorem t1b_32_36 : same (classVal clsT1b inj3 2 (-4) 32 36) (litEval lit_t1b_32_36) = true := by decide +kernel
#print axioms t1b_32_36

/-! ### class t1t1 : 6 matchings (6 connected) -/

theorem count_t1t1 : (pairsOf clsT1T1).length = 6 := by decide +kernel
#print axioms count_t1t1

def lit_t1t1_0_6 : List LEntry := [
  (0,0,0,1,1,0,2560), (0,0,0,1,1,1,-4160), (0,0,0,1,1,2,1600), (1,-1,0,1,1,0,512), (1,-1,0,1,1,1,-832),
  (1,-1,0,1,1,2,320), (1,0,0,1,1,0,-512), (1,0,0,1,1,1,832), (1,0,0,1,1,2,-320)]

theorem t1t1_0_6 : same (classVal clsT1T1 inj2 2 (8) 0 6) (litEval lit_t1t1_0_6) = true := by decide +kernel
#print axioms t1t1_0_6

/-! ### assembly -/

def lit1 : List Entry := [
  (-1,1,0,0,0,512,-448,96,0), (0,0,0,0,0,-512,0,192,0), (0,1,0,0,0,-1024,896,-192,0), (1,-1,0,0,0,512,-448,96,0),
  (1,0,0,0,0,-1024,896,-192,0), (1,1,0,0,0,512,-448,96,0)]

def lit2 : List Entry := [
  (-1,0,1,1,1,-1024,608,-64,0), (-1,1,0,1,1,-768,608,-112,0), (-1,1,1,0,1,7680,-3328,272,0), (-1,1,1,1,0,1024,-608,64,0),
  (-1,1,1,1,1,-512,448,-96,0), (-1,2,0,0,1,1280,-1120,240,0), (-1,2,0,1,0,256,-224,48,0), (0,-1,1,1,1,2048,-1632,320,0),
  (0,0,0,1,1,-4096,384,256,0), (0,0,1,0,1,-14080,8672,-1344,0), (0,0,1,1,0,-1536,1536,-384,0), (0,0,1,1,1,11264,-6336,896,0),
  (0,1,-1,1,1,-512,576,-160,0), (0,1,0,0,1,-7680,2816,0,0), (0,1,0,1,0,6016,-2832,512,-32), (0,1,0,1,1,1536,-1344,288,0),
  (0,1,1,-1,1,9216,-4544,480,0), (0,1,1,0,0,-6016,1968,96,-32), (0,1,1,0,1,-10240,5376,-640,0), (0,1,1,1,-1,-512,96,64,0),
  (0,1,1,1,0,-9344,4624,-576,32), (0,1,1,1,1,1536,-1344,288,0), (0,2,-1,0,1,-1024,896,-192,0), (0,2,-1,1,0,1024,-896,192,0),
  (0,2,0,-1,1,512,-256,0,0), (0,2,0,0,0,0,-384,192,0), (0,2,0,0,1,-1536,1344,-288,0), (0,2,0,1,-1,-512,640,-192,0),
  (0,2,0,1,0,-1536,1344,-288,0), (1,-1,0,1,1,9472,-4704,496,0), (1,-1,1,0,1,768,-736,176,0), (1,-1,1,1,0,-2048,1632,-320,0),
  (1,-1,1,1,1,-512,448,-96,0), (1,0,-1,1,1,7680,-3328,288,0), (1,0,0,0,1,-9728,4256,-144,0), (1,0,0,1,0,-10624,5552,-624,-32),
  (1,0,0,1,1,-8960,4192,-384,0), (1,0,1,-1,1,-512,576,-160,0), (1,0,1,0,0,11136,-6832,1184,-32), (1,0,1,0,1,-1536,1344,-288,0),
  (1,0,1,1,-1,2560,-2144,448,0), (1,0,1,1,0,-7808,3600,-384,32), (1,0,1,1,1,1536,-1344,288,0), (1,1,-2,1,1,1024,-896,192,0),
  (1,1,-1,0,1,-512,384,-64,0), (1,1,-1,1,0,-1536,1408,-320,0), (1,1,-1,1,1,-1536,1216,-224,0), (1,1,0,-1,1,-512,384,-64,0),
  (1,1,0,0,0,512,-256,0,0), (1,1,0,0,1,6400,-2208,32,0), (1,1,0,1,-1,1024,-1024,256,0), (1,1,0,1,0,-6784,2800,-256,32),
  (1,1,0,1,1,256,-160,16,0), (1,1,1,-2,1,1024,-896,192,0), (1,1,1,-1,0,-1536,1408,-320,0), (1,1,1,-1,1,-1536,1216,-224,0),
  (1,1,1,0,-1,1024,-1024,256,0), (1,1,1,0,0,-9600,5136,-736,32), (1,1,1,0,1,1792,-1504,304,0), (1,1,1,1,-2,-512,512,-128,0),
  (1,1,1,1,-1,7424,-2976,128,0), (1,1,1,1,0,9088,-4560,576,-32), (1,1,1,1,1,-1024,896,-192,0), (1,2,-1,0,1,1024,-896,192,0),
  (1,2,-1,1,0,-1024,896,-192,0), (1,2,0,0,0,-1024,896,-192,0), (1,2,0,0,1,256,-224,48,0), (1,2,0,1,-1,1024,-896,192,0),
  (1,2,0,1,0,1280,-1120,240,0), (2,-1,0,0,1,1536,-1344,288,0), (2,0,-1,0,1,512,-256,0,0), (2,0,0,-1,1,-1024,896,-192,0),
  (2,0,0,0,0,0,-384,192,0), (2,0,0,0,1,-2048,1792,-384,0), (2,0,1,-1,0,1024,-896,192,0), (2,0,1,0,-1,-512,640,-192,0),
  (2,0,1,0,0,-1024,896,-192,0), (2,1,0,-1,1,1024,-896,192,0), (2,1,0,0,0,-1024,896,-192,0), (2,1,0,0,1,512,-448,96,0),
  (2,1,1,-1,0,-1024,896,-192,0), (2,1,1,0,-1,1024,-896,192,0), (2,1,1,0,0,1024,-896,192,0)]

/-- one loop: the free class is the grouped table lit1 -/
theorem assemble1 : same (litEval lit_free_0_2) (litEval (ungroup lit1)) = true := by decide +kernel
#print axioms assemble1

/-- two loops: the sum of all chunks of all order-g^2 classes is the grouped table lit2 -/
theorem assemble2 :
    same (sumRes [litEval lit_v3v3_0_8,
      litEval lit_v3v3_8_16,
      litEval lit_v3v3_16_24,
      litEval lit_v3v3_24_32,
      litEval lit_v3v3_32_40,
      litEval lit_v3v3_40_48,
      litEval lit_v3v3_48_56,
      litEval lit_v3v3_56_64,
      litEval lit_v3v3_64_72,
      litEval lit_v3v3_72_80,
      litEval lit_v3v3_80_88,
      litEval lit_v3v3_88_96,
      litEval lit_v3v3_96_104,
      litEval lit_v3v3_104_112,
      litEval lit_v3v3_112_120,
      litEval lit_v3v3_120_128,
      litEval lit_v3v3_128_136,
      litEval lit_v3v3_136_144,
      litEval lit_v3v3_144_152,
      litEval lit_v3v3_152_160,
      litEval lit_v3v3_160_168,
      litEval lit_v3v3_168_176,
      litEval lit_v3v3_176_184,
      litEval lit_v3v3_184_192,
      litEval lit_v3v3_192_200,
      litEval lit_v3v3_200_208,
      litEval lit_v3v3_208_216,
      litEval lit_v3v3_216_224,
      litEval lit_v3v3_224_232,
      litEval lit_v3v3_232_240,
      litEval lit_v3v3_240_248,
      litEval lit_v3v3_248_256,
      litEval lit_v3v3_256_264,
      litEval lit_v3v3_264_272,
      litEval lit_v3v3_272_280,
      litEval lit_v3v3_280_288,
      litEval lit_v3v3_288_296,
      litEval lit_v3v3_296_304,
      litEval lit_v3v3_304_312,
      litEval lit_v3v3_312_320,
      litEval lit_v3v3_320_328,
      litEval lit_v3v3_328_336,
      litEval lit_v3v3_336_344,
      litEval lit_v3v3_344_352,
      litEval lit_v3v3_352_360,
      litEval lit_v3v3_360_368,
      litEval lit_v3v3_368_372,
      litEval lit_v4_0_8,
      litEval lit_v4_8_16,
      litEval lit_v4_16_24,
      litEval lit_gh_0_8,
      litEval lit_gh_8_10,
      litEval lit_t1a_0_8,
      litEval lit_t1a_8_16,
      litEval lit_t1a_16_24,
      litEval lit_t1a_24_32,
      litEval lit_t1a_32_36,
      litEval lit_t1b_0_8,
      litEval lit_t1b_8_16,
      litEval lit_t1b_16_24,
      litEval lit_t1b_24_32,
      litEval lit_t1b_32_36,
      litEval lit_t1t1_0_6])
      (litEval (ungroup lit2)) = true := by decide +kernel
#print axioms assemble2


end Wick2541
