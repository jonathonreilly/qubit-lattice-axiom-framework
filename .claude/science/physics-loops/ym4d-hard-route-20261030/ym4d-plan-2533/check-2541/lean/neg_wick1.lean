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

/-! ### class t1t1 : 6 matchings (6 connected) -/

theorem count_t1t1 : (pairsOf clsT1T1).length = 6 := by decide +kernel
#print axioms count_t1t1

def lit_t1t1_0_6 : List LEntry := [
  (0,0,0,1,1,0,2561), (0,0,0,1,1,1,-4160), (0,0,0,1,1,2,1600), (1,-1,0,1,1,0,512), (1,-1,0,1,1,1,-832),
  (1,-1,0,1,1,2,320), (1,0,0,1,1,0,-512), (1,0,0,1,1,1,832), (1,0,0,1,1,2,-320)]

theorem t1t1_0_6 : same (classVal clsT1T1 inj2 2 (8) 0 6) (litEval lit_t1t1_0_6) = true := by decide +kernel
#print axioms t1t1_0_6


end Wick2541
