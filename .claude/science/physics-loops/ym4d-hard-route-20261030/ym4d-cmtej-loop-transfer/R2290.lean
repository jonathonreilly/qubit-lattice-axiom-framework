/-
R2290.lean (FINISH row 2290). Exact finite computations only; Lean 4.36.0 core, no Mathlib.
Part A: real-space projection test potentials for the 2x2 flux variance v2 (one colour).
  For a link field a, da on plaquette (z,lo,hi) = a(z,lo)+a(z+e_lo,hi)-a(z+e_hi,lo)-a(z,hi).
  I = sum of da over the four (0,1)-plaquettes of the 2x2 square at the origin = <da, v>.
  T = sum over support entries of a(e) * (d^* d a)(e) = ||da||^2 (adjoint identity; linear in the
      entry list, so repeated keys are harmless).
  The hand proof uses v2 = ||P v||^2 >= I^2/T (Cauchy-Schwarz in im d).
Part B: margin arithmetic with cleared denominators.
Part C: explicit threshold majorant for the (7W) loss at l0 = log beta, with stated stand-ins
  for transcendental constants (justified in prose in cmtej-loop-transfer.md).
-/
namespace R2290

abbrev V4 := Int × Int × Int × Int

def ev : Nat → V4
  | 0 => (1,0,0,0) | 1 => (0,1,0,0) | 2 => (0,0,1,0) | _ => (0,0,0,1)

def vadd (x y : V4) : V4 := (x.1+y.1, x.2.1+y.2.1, x.2.2.1+y.2.2.1, x.2.2.2+y.2.2.2)
def vsub (x y : V4) : V4 := (x.1-y.1, x.2.1-y.2.1, x.2.2.1-y.2.2.1, x.2.2.2-y.2.2.2)

def enc (x : V4) (m : Nat) : Nat :=
  ((((x.1+8).toNat*32 + (x.2.1+8).toNat)*32 + (x.2.2.1+8).toNat)*32 + (x.2.2.2+8).toNat)*4 + m

abbrev Pot := List (V4 × Nat × Int)

def code (p : Pot) : List (Nat × Int) := p.map (fun e => (enc e.1 e.2.1, e.2.2))

def look (c : List (Nat × Int)) (k : Nat) : Int :=
  c.foldl (fun s e => if e.1 == k then s + e.2 else s) 0

def da (c : List (Nat × Int)) (z : V4) (lo hi : Nat) : Int :=
  look c (enc z lo) + look c (enc (vadd z (ev lo)) hi) - look c (enc (vadd z (ev hi)) lo) - look c (enc z hi)

def dstar (c : List (Nat × Int)) (z : V4) (m : Nat) : Int :=
  [0,1,2,3].foldl (fun s n =>
    if n == m then s else
      let lo := min m n; let hi := max m n
      s + (if m < n then 1 else -1) * da c z lo hi
        + (if n < m then 1 else -1) * da c (vsub z (ev n)) lo hi) 0

def normSq (p : Pot) : Int :=
  let c := code p
  p.foldl (fun s e => s + e.2.2 * dstar c e.1 e.2.1) 0

def inner (p : Pot) : Int :=
  let c := code p
  da c (0,0,0,0) 0 1 + da c (1,0,0,0) 0 1 + da c (0,1,0,0) 0 1 + da c (1,1,0,0) 0 1

def potB : List ((Int×Int×Int×Int)×Nat×Int) :=
  [(((0:Int),(0:Int),(0:Int),(0:Int)),0,(1:Int)), (((0:Int),(0:Int),(0:Int),(0:Int)),1,(-1:Int)), (((0:Int),(1:Int),(0:Int),(0:Int)),1,(-1:Int)), (((0:Int),(2:Int),(0:Int),(0:Int)),0,(-1:Int)), (((1:Int),(0:Int),(0:Int),(0:Int)),0,(1:Int)), (((1:Int),(2:Int),(0:Int),(0:Int)),0,(-1:Int)), (((2:Int),(0:Int),(0:Int),(0:Int)),1,(1:Int)), (((2:Int),(1:Int),(0:Int),(0:Int)),1,(1:Int))]
def potI : List ((Int×Int×Int×Int)×Nat×Int) :=
  [(((-1:Int),(0:Int),(0:Int),(0:Int)),1,(-1:Int)), (((-1:Int),(1:Int),(0:Int),(0:Int)),1,(-1:Int)), (((0:Int),(-1:Int),(0:Int),(0:Int)),0,(1:Int)), (((0:Int),(0:Int),(-1:Int),(0:Int)),0,(1:Int)), (((0:Int),(0:Int),(-1:Int),(0:Int)),1,(-1:Int)), (((0:Int),(0:Int),(0:Int),(-1:Int)),0,(1:Int)), (((0:Int),(0:Int),(0:Int),(-1:Int)),1,(-1:Int)), (((0:Int),(0:Int),(0:Int),(0:Int)),0,(7:Int)), (((0:Int),(0:Int),(0:Int),(0:Int)),1,(-7:Int)), (((0:Int),(0:Int),(0:Int),(1:Int)),0,(1:Int)), (((0:Int),(0:Int),(0:Int),(1:Int)),1,(-1:Int)), (((0:Int),(0:Int),(1:Int),(0:Int)),0,(1:Int)), (((0:Int),(0:Int),(1:Int),(0:Int)),1,(-1:Int)), (((0:Int),(1:Int),(-1:Int),(0:Int)),1,(-1:Int)), (((0:Int),(1:Int),(0:Int),(-1:Int)),1,(-1:Int)), (((0:Int),(1:Int),(0:Int),(0:Int)),1,(-7:Int)), (((0:Int),(1:Int),(0:Int),(1:Int)),1,(-1:Int)), (((0:Int),(1:Int),(1:Int),(0:Int)),1,(-1:Int)), (((0:Int),(2:Int),(-1:Int),(0:Int)),0,(-1:Int)), (((0:Int),(2:Int),(0:Int),(-1:Int)),0,(-1:Int)), (((0:Int),(2:Int),(0:Int),(0:Int)),0,(-7:Int)), (((0:Int),(2:Int),(0:Int),(1:Int)),0,(-1:Int)), (((0:Int),(2:Int),(1:Int),(0:Int)),0,(-1:Int)), (((0:Int),(3:Int),(0:Int),(0:Int)),0,(-1:Int)), (((1:Int),(-1:Int),(0:Int),(0:Int)),0,(1:Int)), (((1:Int),(0:Int),(-1:Int),(0:Int)),0,(1:Int)), (((1:Int),(0:Int),(0:Int),(-1:Int)),0,(1:Int)), (((1:Int),(0:Int),(0:Int),(0:Int)),0,(7:Int)), (((1:Int),(0:Int),(0:Int),(1:Int)),0,(1:Int)), (((1:Int),(0:Int),(1:Int),(0:Int)),0,(1:Int)), (((1:Int),(2:Int),(-1:Int),(0:Int)),0,(-1:Int)), (((1:Int),(2:Int),(0:Int),(-1:Int)),0,(-1:Int)), (((1:Int),(2:Int),(0:Int),(0:Int)),0,(-7:Int)), (((1:Int),(2:Int),(0:Int),(1:Int)),0,(-1:Int)), (((1:Int),(2:Int),(1:Int),(0:Int)),0,(-1:Int)), (((1:Int),(3:Int),(0:Int),(0:Int)),0,(-1:Int)), (((2:Int),(0:Int),(-1:Int),(0:Int)),1,(1:Int)), (((2:Int),(0:Int),(0:Int),(-1:Int)),1,(1:Int)), (((2:Int),(0:Int),(0:Int),(0:Int)),1,(7:Int)), (((2:Int),(0:Int),(0:Int),(1:Int)),1,(1:Int)), (((2:Int),(0:Int),(1:Int),(0:Int)),1,(1:Int)), (((2:Int),(1:Int),(-1:Int),(0:Int)),1,(1:Int)), (((2:Int),(1:Int),(0:Int),(-1:Int)),1,(1:Int)), (((2:Int),(1:Int),(0:Int),(0:Int)),1,(7:Int)), (((2:Int),(1:Int),(0:Int),(1:Int)),1,(1:Int)), (((2:Int),(1:Int),(1:Int),(0:Int)),1,(1:Int)), (((3:Int),(0:Int),(0:Int),(0:Int)),1,(1:Int)), (((3:Int),(1:Int),(0:Int),(0:Int)),1,(1:Int))]


theorem boundary_potential : inner potB = 8 ∧ normSq potB = 56 := by decide
set_option maxRecDepth 100000 in
theorem improved_potential : inner potI = 56 ∧ normSq potI = 2456 := by decide

/- 56^2/2456 = 392/307 ; kappa^2 = v2/(16 v1) >= (392/307)/8 = 49/307 using v1 <= 1/2 -/
theorem improved_ratio : 56*56*307 = 392*2456 ∧ 392*1 = 49*8 := by decide

/-! Part B. Nonnegative rationals as (num, den). -/
structure Q where
  n : Nat
  d : Nat
deriving Repr

def Q.add (a b : Q) : Q := ⟨a.n*b.d + b.n*a.d, a.d*b.d⟩
def Q.mul (a b : Q) : Q := ⟨a.n*b.n, a.d*b.d⟩
def Q.le (a b : Q) : Prop := a.n*b.d ≤ b.n*a.d
def Q.lt (a b : Q) : Prop := a.n*b.d < b.n*a.d
instance (a b : Q) : Decidable (Q.le a b) := Nat.decLe _ _
instance (a b : Q) : Decidable (Q.lt a b) := Nat.decLt _ _
/-- a - b, meaningful when b <= a -/
def Q.sub (a b : Q) : Q := ⟨a.n*b.d - b.n*a.d, a.d*b.d⟩
def Q.pow (a : Q) (k : Nat) : Q := ⟨a.n^k, a.d^k⟩
def qn (n : Nat) : Q := ⟨n,1⟩

/-- 9 s/(4-s)^5 for s = sn/sd, as a Q -/
def Msq (sn sd : Nat) : Q := ⟨9*sn*sd^4, (4*sd-sn)^5⟩

/-- Gaussian nested mean M(kappa)=3k(4-k^2)^(-5/2) is increasing; M^2 = 9s/(4-s)^5, s = kappa^2. -/
theorem margin_two_sources : Q.le (Q.pow ⟨388,10000⟩ 2) (Msq 1 7) := by decide
theorem margin_projection  : Q.le (Q.pow ⟨414,10000⟩ 2) (Msq 49 307) := by decide
/-- ball side: 6.28/[100(Delta+1)] at Delta = 32 is 628/330000; both margins exceed it -/
theorem margins_exceed_ball : Q.lt ⟨628,330000⟩ ⟨388,10000⟩ ∧ Q.lt ⟨628,330000⟩ ⟨414,10000⟩ := by decide
/-- Lipschitz constant of the nested read: K^2 <= e^{-1}(1/v1+1/v2) <= 0.3679 (2.0001 + 307/392) <= 1.0404 -/
theorem lipschitz_sq : Q.le (Q.mul ⟨3679,10000⟩ (Q.add ⟨20001,10000⟩ ⟨307,392⟩)) ⟨10404,10000⟩ := by decide

/-! Part C. Threshold majorant. Inputs: l0 (= log beta), K, K2 >= K^2, B, lost-mark constant,
  margin lower bound Mlow, factorial order k. Stand-ins: ln 2 <= 7/10, |ln c_H| <= 28/10, pi^2 <= 10,
  sqrt 2448 <= 4948/100, e^{-l0/5} <= k! 5^k / l0^k. -/
def fact : Nat → Nat | 0 => 1 | (n+1) => (n+1) * fact n

def Xb (l0 k : Nat) : Q := ⟨fact k * 5^k, l0^k⟩

def jbits (q : Nat) : Nat := Nat.log2 (1 + 24*q^12) + 1   -- 1+24 q^12 < 2^jbits

def emaj (l0 k : Nat) (K : Q) : Q :=
  let q := l0+1
  Q.mul (Q.add (qn (768000*q^6 + 128*q^4)) (Q.mul ⟨6400*q^4,1⟩ K)) (Xb l0 k)

def Emaj (l0 k : Nat) (K : Q) : Q :=
  let q := l0+1
  Q.add (Q.add (Q.mul (qn 2) (emaj l0 k K)) ⟨32*7, 10*q^8⟩)
    (Q.add ⟨192*7*jbits q, 10*q^2⟩ (Q.mul ⟨8, q^2⟩ (Q.add ⟨12*10 + 28, 10⟩ ⟨3*l0, 2⟩)))

def conds (l0 k : Nat) (_K2 B : Q) : Prop :=
  let q := l0+1; let X := Xb l0 k
  Q.le (Q.mul (qn (4*q^2)) (Q.mul X X)) ⟨1,32⟩ ∧
  Q.le (Q.mul (Q.mul ⟨10,2⟩ (qn (q^8))) (Q.mul (Q.add (Q.add ⟨48*10+4*28,10⟩ (qn (6*l0))) (Q.mul (qn 2) B)) X)) ⟨1,2⟩ ∧
  Q.le (Q.mul (qn (48*q^16)) X) ⟨1,2⟩

instance (l0 k : Nat) (K2 B : Q) : Decidable (conds l0 k K2 B) := by unfold conds; exact inferInstance

/-- loss <= a + b + K sqrt(34 E) < Mlow - 628/330000, checked by squaring -/
def lossOK (l0 k lost : Nat) (K K2 B Mlow : Q) : Prop :=
  let q := l0+1
  let a := Q.mul (qn (4*lost)) (Q.mul B ⟨1, q^2⟩)
  let b := Q.mul K ⟨4948, 100*q⟩
  let S := Q.add ⟨628,330000⟩ (Q.add a b)
  Q.lt S Mlow ∧ Q.lt (Q.mul (Q.mul K2 (qn 34)) (Emaj l0 k K)) (Q.pow (Q.sub Mlow S) 2) ∧
  Q.le (Q.mul (qn 2) (Emaj l0 k K)) (Q.mul (qn 17) K2)

instance (l0 k lost : Nat) (K K2 B Mlow : Q) : Decidable (lossOK l0 k lost K K2 B Mlow) := by
  unfold lossOK; exact inferInstance

theorem jbits_ok_sharp : 1 + 24*(2^19+1)^12 < 2^(jbits (2^19+1)) := by decide
theorem jbits_ok_2273  : 1 + 24*(2^22+1)^12 < 2^(jbits (2^22+1)) := by decide

/-- sharp constants: K=1.02 (K^2<=1.0404), B=0.3679, 4m^3 lost marks, kappa^2>=49/307, l0=2^19 -/
theorem threshold_sharp :
    conds (2^19) 30 ⟨10404,10000⟩ ⟨3679,10000⟩ ∧
    lossOK (2^19) 30 4 ⟨102,100⟩ ⟨10404,10000⟩ ⟨3679,10000⟩ ⟨414,10000⟩ := by decide
/-- row-2273 constants: K=3, B=1, 16m^3 lost marks, kappa>=1/sqrt7, l0=2^22 -/
theorem threshold_2273 :
    conds (2^22) 30 ⟨9,1⟩ ⟨1,1⟩ ∧
    lossOK (2^22) 30 16 ⟨3,1⟩ ⟨9,1⟩ ⟨1,1⟩ ⟨388,10000⟩ := by decide

end R2290

#print axioms R2290.boundary_potential
#print axioms R2290.improved_potential
#print axioms R2290.improved_ratio
#print axioms R2290.margin_two_sources
#print axioms R2290.margin_projection
#print axioms R2290.margins_exceed_ball
#print axioms R2290.lipschitz_sq
#print axioms R2290.jbits_ok_sharp
#print axioms R2290.jbits_ok_2273
#print axioms R2290.threshold_sharp
#print axioms R2290.threshold_2273
