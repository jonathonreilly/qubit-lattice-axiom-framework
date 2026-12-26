/-
  Pole2541.lean  --  check 2541 (checker's own kernel encoding), part B.

  What is certified here (Lean 4.36.0 kernel, `decide +kernel`, no imports beyond the prelude):
  exact rational arithmetic that takes
    * the literal one-loop and two-loop integrands `lit1`, `lit2` of the bare contraction
      256 * <T_mn T_mn> (Feynman gauge), written in the five invariants
        A = K^2, B = (P-K)^2, C = L^2, H = (P-L)^2, E = (K-L)^2,  P^2 = 1,
      an entry (a1,a2,a3,a4,a5,c0,c1,c2,c3) meaning (c0 + c1 D + c2 D^2 + c3 D^3) A^-a1 B^-a2 C^-a3 H^-a4 E^-a5,
    * the closed formulas for massless one-loop integrals with a tensor numerator (Gamma functions),
      the reduction of product-type and nested two-loop integrals to them, and one triangle step,
  to the Laurent coefficients of the integrated result in eps, D = 4 - 2 eps.

  Normalisation: per loop d^Dk / pi^(D/2), divided by g1 = Gamma(1+eps) Gamma(1-eps)^2 / Gamma(1-2eps).
  In this normalisation every product-type value has rational Laurent coefficients, and every nested
  value is tau(eps) times a series with rational coefficients, tau = 1 - 6 zeta(3) eps^3 + O(eps^4).
  The file computes with tau replaced by 1 and certifies that the nested total starts at eps^-3 or later,
  so that all coefficients below eps^0 are unaffected.

  NOT certified here: that the Gamma-function formulas are the integrals (written mathematics, tested in
  check-2541/ibp_test.py), and that `lit1`, `lit2` are the Wick-contracted integrands (part A, Wick2541.lean).

  Series: `Ser v c` stands for eps^v * (c_0 + c_1 eps + ... + c_{NT-1} eps^{NT-1} + O(eps^NT)), NT = 6.
  All operations keep exactly NT coefficients and are exact through that relative order.
-/
namespace Pole2541

def ieq : Int → Int → Bool
  | .ofNat m, .ofNat n => Nat.beq m n
  | .negSucc m, .negSucc n => Nat.beq m n
  | _, _ => false

/-- force a natural number to a literal before continuing (keeps kernel terms small) -/
def forceNat {α : Type} (n : Nat) (k : Nat → α) : α :=
  match n with
  | 0 => k 0
  | m+1 => k (m+1)

def forceInt {α : Type} (z : Int) (k : Int → α) : α :=
  match z with
  | .ofNat a => forceNat a fun a => k (.ofNat a)
  | .negSucc a => forceNat a fun a => k (.negSucc a)

/-- exact fraction n/d, d > 0, in lowest terms; d = 0 marks a division by zero and propagates -/
structure Q where
  n : Int
  d : Nat

namespace Q
def norm (n : Int) (d : Nat) : Q :=
  match n with
  | .ofNat a =>
      forceNat a fun a => forceNat d fun d =>
      forceNat (Nat.gcd a d) fun g =>
      forceNat (a / g) fun x => forceNat (d / g) fun y => ⟨Int.ofNat x, y⟩
  | .negSucc a1 =>
      forceNat (a1 + 1) fun a => forceNat d fun d =>
      forceNat (Nat.gcd a d) fun g =>
      forceNat (a / g) fun x => forceNat (d / g) fun y => ⟨Int.negOfNat x, y⟩
def ofInt (z : Int) : Q := ⟨z, 1⟩
def add (x y : Q) : Q := norm (x.n * Int.ofNat y.d + y.n * Int.ofNat x.d) (x.d * y.d)
def mul (x y : Q) : Q := norm (x.n * y.n) (x.d * y.d)
def neg (x : Q) : Q := ⟨-x.n, x.d⟩
def sub (x y : Q) : Q := add x (neg y)
def inv (x : Q) : Q :=
  match x.n with
  | .ofNat 0 => ⟨0, 0⟩
  | .ofNat (m+1) => ⟨Int.ofNat x.d, m+1⟩
  | .negSucc m => ⟨Int.negOfNat x.d, m+1⟩
def is (x : Q) (n : Int) (d : Nat) : Bool := ieq x.n n && Nat.beq x.d d
end Q

def q0 : Q := ⟨0, 1⟩
def q1 : Q := ⟨1, 1⟩

def NT : Nat := 6

structure Ser where
  v : Int
  c : List Q

def forceQ {α : Type} (x : Q) (k : Q → α) : α :=
  match x with
  | ⟨n, d⟩ => forceInt n fun n => forceNat d fun d => k ⟨n, d⟩

def forceList {α : Type} : List Q → (List Q → α) → α
  | [], k => k []
  | x :: xs, k => forceQ x fun x => forceList xs fun xs => k (x :: xs)

def forceSer {α : Type} (s : Ser) (k : Ser → α) : α :=
  match s with
  | ⟨v, c⟩ => forceInt v fun v => forceList c fun c => k ⟨v, c⟩

def serOne : Ser := ⟨0, [q1, q0, q0, q0, q0, q0]⟩

/-- multiply by (j + c eps), j ≠ 0 -/
def mulLin (s : Ser) (j c : Int) : Ser :=
  ⟨s.v, List.zipWith (fun x y => Q.add (Q.mul (Q.ofInt j) x) (Q.mul (Q.ofInt c) y)) s.c (q0 :: s.c)⟩

def divLinAux (jinv c : Q) : List Q → Q → List Q
  | [], _ => []
  | x :: xs, prev =>
      forceQ (Q.mul (Q.sub x (Q.mul c prev)) jinv) fun q => q :: divLinAux jinv c xs q

/-- divide by (j + c eps), j ≠ 0 -/
def divLin (s : Ser) (j c : Int) : Ser :=
  ⟨s.v, divLinAux (Q.inv (Q.ofInt j)) (Q.ofInt c) s.c q0⟩

def scale (s : Ser) (dv : Int) (q : Q) : Ser := ⟨s.v + dv, s.c.map (Q.mul q)⟩

def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1) * fact n

/-- Π_{j=1}^{m} (j + c eps) applied to s (inv: its inverse) -/
def mulRange (c : Int) (inv : Bool) : Nat → Ser → Ser
  | 0, s => s
  | m+1, s =>
      forceSer (mulRange c inv m s) fun s' =>
      if inv then divLin s' (Int.ofNat (m+1)) c else mulLin s' (Int.ofNat (m+1)) c

/-- Π_{i=1}^{m} 1/(-i + c eps) applied to s (inv: its inverse) -/
def negRange (c : Int) (inv : Bool) : Nat → Ser → Ser
  | 0, s => s
  | m+1, s =>
      forceSer (negRange c inv m s) fun s' =>
      if inv then mulLin s' (Int.negOfNat (m+1)) c else divLin s' (Int.negOfNat (m+1)) c

/-- result of an integral: an error (formula not applicable), an exact zero, or a series -/
inductive R where
  | err : R
  | zero : R
  | val : Ser → R

def forceR {α : Type} (r : R) (k : R → α) : α :=
  match r with
  | .err => k .err
  | .zero => k .zero
  | .val s => forceSer s fun s => k (.val s)

/-- multiply s by Gamma(n + c eps)/Gamma(1 + c eps) if c ≠ 0, by Gamma(n) if c = 0; inv: divide instead.
    Gamma(n), n ≤ 0, in a denominator gives an exact zero; in a numerator it is an error. -/
def gam (n c : Int) (inv : Bool) (s : Ser) : R :=
  if ieq c 0 then
    match n with
    | .ofNat 0 => if inv then .zero else .err
    | .ofNat (m+1) =>
        .val (scale s 0 (if inv then Q.inv (Q.ofInt (Int.ofNat (fact m))) else Q.ofInt (Int.ofNat (fact m))))
    | .negSucc _ => if inv then .zero else .err
  else
    match n with
    | .ofNat 0 => .val (if inv then scale s 1 (Q.ofInt c) else scale s (-1) (Q.inv (Q.ofInt c)))
    | .ofNat (m+1) => .val (mulRange c inv m s)
    | .negSucc m =>
        forceSer (negRange c inv (m+1) s) fun s' =>
        .val (if inv then scale s' 1 (Q.ofInt c) else scale s' (-1) (Q.inv (Q.ofInt c)))

def R.bind (r : R) (f : Ser → R) : R :=
  forceR r fun r =>
  match r with
  | .err => .err
  | .zero => .zero
  | .val s => f s

/-- One-loop coefficient.  With alpha = a, beta = b + w eps (w = 0 or 1), D = 4 - 2 eps:
      int d^Dk/pi^(D/2) (2 k.v)^n / ((k^2)^alpha ((k-p)^2)^beta)
        = (p^2)^(D/2-alpha-beta) * sum_r  n!/((n-2r)! r!) (v^2 p^2)^r (2 p.v)^(n-2r) * g1 * [tau if w = 1] * G a b w n r,
    G = Gamma(alpha+beta-r-D/2) Gamma(D/2-alpha+n-r) Gamma(D/2-beta+r) / (Gamma(alpha) Gamma(beta) Gamma(D-alpha-beta+n)),
    each Gamma(m + c eps) written as (rational function of eps) * Gamma(1 + c eps). -/
def G (a b w : Int) (n r : Nat) : R :=
  let nn : Int := Int.ofNat n
  let rr : Int := Int.ofNat r
  (((((gam (a + b - rr - 2) (1 + w) false serOne).bind
      (gam (2 - a + nn - rr) (-1) false)).bind
      (gam (2 - b + rr) (-1 - w) false)).bind
      (gam a 0 true)).bind
      (gam b w true)).bind
      (gam (4 - a - b + nn) (-2 - w) true)

def coefMul (a b : List Q) (k : Nat) : Q :=
  (List.range (k+1)).foldl (fun acc i => Q.add acc (Q.mul (a.getD i q0) (b.getD (k - i) q0))) q0

def serMul (x y : Ser) : Ser := ⟨x.v + y.v, (List.range NT).map (coefMul x.c y.c)⟩

def shiftTo (s : Ser) (v : Int) : List Q := (List.replicate (s.v - v).toNat q0 ++ s.c).take NT

def serAdd (x y : Ser) : Ser :=
  let v := if x.v ≤ y.v then x.v else y.v
  ⟨v, List.zipWith Q.add (shiftTo x v) (shiftTo y v)⟩

def R.mul (x y : R) : R :=
  match x, y with
  | .err, _ => .err
  | _, .err => .err
  | .zero, _ => .zero
  | _, .zero => .zero
  | .val s, .val t => .val (serMul s t)

def R.add (x y : R) : R :=
  match x, y with
  | .err, _ => .err
  | _, .err => .err
  | .zero, y => y
  | x, .zero => x
  | .val s, .val t => .val (serAdd s t)

def R.smul (q : Q) (x : R) : R :=
  match x with
  | .err => .err
  | .zero => .zero
  | .val s => .val (scale s 0 q)

/-- strict left fold over a list -/
def foldS {α : Type} (f : R → α → R) : R → List α → R
  | acc, [] => acc
  | acc, x :: xs => forceR (f acc x) fun acc' => foldS f acc' xs

def sgn (n : Nat) : Int := if n % 2 == 0 then 1 else -1
def multi3 (n i j k : Nat) : Int := Int.ofNat (fact n / (fact i * fact j * fact k))
def comb2 (n r : Nat) : Int := Int.ofNat (fact n / (fact (n - 2*r) * fact r))

/-- int int E^m / (A^a1 B^a2 C^a3 H^a4),  E = A + C - 2 K.L ; K loop first with v = L, then the L loop. -/
def Fprod (a1 a2 a3 a4 : Int) (m : Nat) : R :=
  if a1 ≤ 0 ∨ a2 ≤ 0 ∨ a3 ≤ 0 ∨ a4 ≤ 0 then .zero else
  foldS (fun acc i =>
    foldS (fun acc j =>
      let n := m - i - j
      let cm : Int := multi3 m i j n * sgn n
      foldS (fun acc r =>
        forceR (G (a1 - Int.ofNat i) a2 0 n r) fun g1 =>
        let q := n - 2*r
        foldS (fun acc s =>
          foldS (fun acc t =>
            let cq : Int := multi3 q s t (q - s - t) * sgn t
            let g2 := G (a3 - Int.ofNat j - Int.ofNat r - Int.ofNat s) (a4 - Int.ofNat t) 0 0 0
            R.add acc (R.smul (Q.ofInt (cm * comb2 n r * cq)) (R.mul g1 g2)))
          acc (List.range (q+1-s)))
        acc (List.range (q+1)))
      acc (List.range (n/2+1)))
    acc (List.range (m+1-i)))
  .zero (List.range (m+1))

/-- a1 ≤ 0, a5 ≥ 1.  K = L + k:  A = k^2 + 2 k.L + C,  B = (k-N)^2, N = P - L,  E = k^2;
    k loop first (external momentum N, v = L, 2 N.L = 1 - C - H), then the L loop with H to the power (.. + eps). -/
def Fnest (a1 a2 a3 a4 a5 : Int) : R :=
  let n1 := (-a1).toNat
  foldS (fun acc i =>
    foldS (fun acc j =>
      let m := n1 - i - j
      let cm : Int := multi3 n1 i j m
      foldS (fun acc r =>
        forceR (G (a5 - Int.ofNat i) a2 0 j r) fun g1 =>
        let q := j - 2*r
        foldS (fun acc s =>
          foldS (fun acc t =>
            let cq : Int := multi3 q s t (q - s - t) * sgn (s + t)
            let al : Int := a3 - Int.ofNat m - Int.ofNat r - Int.ofNat s
            let be : Int := a4 - Int.ofNat r - Int.ofNat t + (a5 - Int.ofNat i) + a2 - 2
            let g2 := G al be 1 0 0
            R.add acc (R.smul (Q.ofInt (cm * comb2 j r * cq)) (R.mul g1 g2)))
          acc (List.range (q+1-s)))
        acc (List.range (q+1)))
      acc (List.range (j/2+1)))
    acc (List.range (n1+1-i)))
  .zero (List.range (n1+1))

/-- (product-type part, nested-type part) for every case with a non-positive index -/
def Fbase (a1 a2 a3 a4 a5 : Int) : R × R :=
  if a5 ≤ 0 then (Fprod a1 a2 a3 a4 (-a5).toNat, .zero)
  else if a1 ≤ 0 then (.zero, Fnest a1 a2 a3 a4 a5)
  else if a2 ≤ 0 then (.zero, Fnest a2 a1 a4 a3 a5)
  else if a3 ≤ 0 then (.zero, Fnest a3 a4 a1 a2 a5)
  else if a4 ≤ 0 then (.zero, Fnest a4 a3 a2 a1 a5)
  else (.err, .err)

/-- divide by (D - 2 a5 - a1 - a2) = j0 - 2 eps -/
def triPref (j0 : Int) (x : R) : R :=
  match x with
  | .err => .err
  | .zero => .zero
  | .val s => if ieq j0 0 then .val (scale s (-1) ⟨-1, 2⟩) else .val (divLin s j0 (-2))

def R.sub (x y : R) : R := R.add x (R.smul ⟨-1, 1⟩ y)

/-- all indices positive: one step of the triangle rule on the K loop,
    (D - 2 a5 - a1 - a2) F = a1 [F(a1+1,..,a5-1) - F(a1+1,..,a3-1,..)] + a2 [F(..,a2+1,..,a5-1) - F(..,a2+1,..,a4-1,..)] -/
def F (a1 a2 a3 a4 a5 : Int) : R × R :=
  if a1 ≤ 0 ∨ a2 ≤ 0 ∨ a3 ≤ 0 ∨ a4 ≤ 0 ∨ a5 ≤ 0 then Fbase a1 a2 a3 a4 a5 else
  let t1 := Fbase (a1+1) a2 a3 a4 (a5-1)
  let t2 := Fbase (a1+1) a2 (a3-1) a4 a5
  let t3 := Fbase a1 (a2+1) a3 a4 (a5-1)
  let t4 := Fbase a1 (a2+1) a3 (a4-1) a5
  let j0 := 4 - 2*a5 - a1 - a2
  (triPref j0 (R.add (R.smul (Q.ofInt a1) (R.sub t1.1 t2.1)) (R.smul (Q.ofInt a2) (R.sub t3.1 t4.1))),
   triPref j0 (R.add (R.smul (Q.ofInt a1) (R.sub t1.2 t2.2)) (R.smul (Q.ofInt a2) (R.sub t3.2 t4.2))))

/-- c0 + c1 D + c2 D^2 + c3 D^3 with D = 4 - 2 eps, as an exact series -/
def dPoly (c0 c1 c2 c3 : Int) : Ser :=
  let k (z : Int) : Ser := ⟨0, [Q.ofInt z, q0, q0, q0, q0, q0]⟩
  serAdd (k c0) (mulLin (serAdd (k c1) (mulLin (serAdd (k c2) (mulLin (k c3) 4 (-2))) 4 (-2))) 4 (-2))

abbrev Entry := Int × Int × Int × Int × Int × Int × Int × Int × Int

def total2 (l : List Entry) : R × R :=
  (foldS (fun acc (e : Entry) =>
      match e with
      | (a1, a2, a3, a4, a5, c0, c1, c2, c3) =>
        R.add acc (R.mul (.val (dPoly c0 c1 c2 c3)) (F a1 a2 a3 a4 a5).1)) .zero l,
   foldS (fun acc (e : Entry) =>
      match e with
      | (a1, a2, a3, a4, a5, c0, c1, c2, c3) =>
        R.add acc (R.mul (.val (dPoly c0 c1 c2 c3)) (F a1 a2 a3 a4 a5).2)) .zero l)

def total1 (l : List Entry) : R :=
  foldS (fun acc (e : Entry) =>
      match e with
      | (a1, a2, a3, a4, a5, c0, c1, c2, c3) =>
        if ieq a3 0 && ieq a4 0 && ieq a5 0 then
          R.add acc (R.mul (.val (dPoly c0 c1 c2 c3)) (G a1 a2 0 0 0))
        else .err) .zero l

/-- coefficient of eps^k if it is known: exactly zero below the valuation, unknown beyond the kept terms -/
def coefAt (s : Ser) (k : Int) : Option Q :=
  if k < s.v then some q0
  else
    let i := (k - s.v).toNat
    if i < NT then some (s.c.getD i q0) else none

def coefIs (s : Ser) (k : Int) (n : Int) (d : Nat) : Bool :=
  match coefAt s k with
  | some q => Q.is q n d
  | none => false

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


/-! ### self-tests of the table (known values in this normalisation) -/

/-- G(1,1) = 1/(eps (1 - 2 eps)) = 1/eps + 2 + 4 eps + 8 eps^2 + ... -/
theorem bubble :
    (match G 1 1 0 0 0 with
     | .val s => coefIs s (-1) 1 1 && coefIs s 0 2 1 && coefIs s 1 4 1 && coefIs s 2 8 1
     | _ => false) = true := by decide +kernel
#print axioms bubble

/-- the kite F(1,1,1,1,1) is finite: with tau -> 1 its eps^-3, eps^-2, eps^-1 coefficients vanish and the
    nested part starts at eps^-3 with coefficient c; the true value is then -6 zeta(3) c. -/
theorem kite :
    (match F 1 1 1 1 1 with
     | (.val sp, .val sn) =>
        coefIs (serAdd sp sn) (-3) 0 1 && coefIs (serAdd sp sn) (-2) 0 1 && coefIs (serAdd sp sn) (-1) 0 1
          && coefIs sn (-3) (-1) 1 && decide (sn.v = -3)
     | _ => false) = true := by decide +kernel
#print axioms kite

/-! ### the two pole statements -/

/-- one loop: 256 * <T_mn T_mn> = 256/eps - 128 + O(eps) -/
theorem oneLoop :
    (match total1 lit1 with
     | .val s => coefIs s (-2) 0 1 && coefIs s (-1) 256 1 && coefIs s 0 (-128) 1
     | _ => false) = true := by decide +kernel
#print axioms oneLoop

/-- two loops: 256 * <T_mn T_mn> has no eps^-4, eps^-3, eps^-2 term and simple pole -2560/9;
    the nested part starts at eps^-3 or later, so tau does not enter below eps^0. -/
theorem twoLoop :
    (match total2 lit2 with
     | (.val sp, .val sn) =>
        decide (-3 ≤ sn.v) && decide (-4 ≤ sp.v)
          && coefIs (serAdd sp sn) (-4) 0 1 && coefIs (serAdd sp sn) (-3) 0 1
          && coefIs (serAdd sp sn) (-2) 0 1 && coefIs (serAdd sp sn) (-1) (-2560) 9
     | _ => false) = true := by decide +kernel
#print axioms twoLoop

/-! ### arithmetic from the pole pair to the plan's numbers (units: C_A/pi^2 for eta, b_0; D_g C_A/pi^6 for the raw rows) -/

/-- ratio of logarithm coefficients 2 * (-2560/9) / 256 = -20/9; eta = (-20/9)/16 = -5/36;
    a = -eta/(2 b_0) with b_0 = 11/48 is 10/33; 144 p eta = -20; and PLAN (9): -(1/66)(-20) = 10/33. -/
theorem numbers :
    (Q.is (Q.mul (Q.mul ⟨2, 1⟩ ⟨-2560, 9⟩) (Q.inv ⟨256, 1⟩)) (-20) 9
      && Q.is (Q.mul ⟨-20, 9⟩ ⟨1, 16⟩) (-5) 36
      && Q.is (Q.mul (Q.neg ⟨-5, 36⟩) (Q.inv (Q.mul ⟨2, 1⟩ ⟨11, 48⟩))) 10 33
      && Q.is (Q.mul ⟨144, 1⟩ ⟨-5, 36⟩) (-20) 1
      && Q.is (Q.mul (Q.neg ⟨1, 66⟩) ⟨-20, 1⟩) 10 33) = true := by decide +kernel
#print axioms numbers

/-- with s_* = (7/3)/16 = 7/48 (checker's own number, section 2 of check.md):
    U_2 = (eta + 2 s_*) * 72 = 11,  V_2 - F_2 = -s_* * 96 = -14,  2*11 + 3*(-14) = -20. -/
theorem split :
    (Q.is (Q.mul (Q.add ⟨-5, 36⟩ (Q.mul ⟨2, 1⟩ ⟨7, 48⟩)) ⟨72, 1⟩) 11 1
      && Q.is (Q.mul (Q.neg ⟨7, 48⟩) ⟨96, 1⟩) (-14) 1
      && Q.is (Q.add (Q.mul ⟨2, 1⟩ ⟨11, 1⟩) (Q.mul ⟨3, 1⟩ ⟨-14, 1⟩)) (-20) 1) = true := by decide +kernel
#print axioms split

end Pole2541
