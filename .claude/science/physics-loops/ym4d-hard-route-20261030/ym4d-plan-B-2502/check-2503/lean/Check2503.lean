import Lean

/-
  Check 2503 (checker's own file). Independent statements of the finite algebra and arithmetic
  that INPUT (plan-B-astra63.md) uses. Written from INPUT's text, not from INPUT's Lean files.
  Quaternions over an arbitrary commutative ring, Hamilton convention i j = k.
  Every theorem is followed by #print axioms. No native_decide, no sorry.
-/

namespace Check2503

structure Q (R : Type) where
  r : R
  i : R
  j : R
  k : R

variable {R : Type} [Lean.Grind.CommRing R]

def Q.mul (a b : Q R) : Q R :=
  ⟨a.r*b.r - a.i*b.i - a.j*b.j - a.k*b.k,
   a.r*b.i + a.i*b.r + a.j*b.k - a.k*b.j,
   a.r*b.j - a.i*b.k + a.j*b.r + a.k*b.i,
   a.r*b.k + a.i*b.j - a.j*b.i + a.k*b.r⟩

def Q.conj (a : Q R) : Q R := ⟨a.r, -a.i, -a.j, -a.k⟩
def Q.nsq (a : Q R) : R := a.r*a.r + a.i*a.i + a.j*a.j + a.k*a.k

/-- components of Im a × Im b -/
def cx (a b : Q R) : R := a.j*b.k - a.k*b.j
def cy (a b : Q R) : R := a.k*b.i - a.i*b.k
def cz (a b : Q R) : R := a.i*b.j - a.j*b.i
/-- |Im a × Im b|^2 -/
def crossSq (a b : Q R) : R := cx a b * cx a b + cy a b * cy a b + cz a b * cz a b
/-- (Im a × Im b) · Im w -/
def triple (a b w : Q R) : R := cx a b * w.i + cy a b * w.j + cz a b * w.k
/-- Im a · Im b -/
def idot (a b : Q R) : R := a.i*b.i + a.j*b.j + a.k*b.k

/-- INPUT (8), homogeneous form: |A|²|B|² − φ(A B Ā B̄) = 2 |a × b|². -/
theorem eq8_commutator (a b : Q R) :
    a.nsq * b.nsq - (((a.mul b).mul a.conj).mul b.conj).r = 2 * crossSq a b := by
  simp only [Q.mul, Q.conj, Q.nsq, crossSq, cx, cy, cz]
  grind
#print axioms eq8_commutator

/-- AB − BA has zero scalar part and vector part 2 a × b. -/
theorem commutator_vector (a b : Q R) :
    (a.mul b).r - (b.mul a).r = 0 ∧ (a.mul b).i - (b.mul a).i = 2 * cx a b ∧
    (a.mul b).j - (b.mul a).j = 2 * cy a b ∧ (a.mul b).k - (b.mul a).k = 2 * cz a b := by
  simp only [Q.mul, cx, cy, cz]
  refine ⟨?_, ?_, ?_, ?_⟩ <;> grind
#print axioms commutator_vector

/-- INPUT (13), first identity, without the factor 1/2: φ(AWB) − φ(ABW) = 2 (a × b)·Im W. -/
theorem eq13_alternating (a b w : Q R) :
    ((a.mul w).mul b).r - ((a.mul b).mul w).r = 2 * triple a b w := by
  simp only [Q.mul, triple, cx, cy, cz]
  grind
#print axioms eq13_alternating

/-- INPUT (13), second identity: (a × b)·Im(AB) = |a × b|². -/
theorem eq13_anchor (a b : Q R) : triple a b (a.mul b) = crossSq a b := by
  simp only [Q.mul, triple, crossSq, cx, cy, cz]
  grind
#print axioms eq13_anchor

/-- INPUT (13), third identity: (a×b)·Im(ABV) + (a×b)·Im(AB V̄) = 2 φ(V) |a×b|². -/
theorem eq13_trace (a b v : Q R) :
    triple a b ((a.mul b).mul v) + triple a b ((a.mul b).mul v.conj) = 2 * v.r * crossSq a b := by
  simp only [Q.mul, Q.conj, triple, crossSq, cx, cy, cz]
  grind
#print axioms eq13_trace

/-- §7.5: Im(W²) = 2 φ(W) Im W. -/
theorem square_im (w : Q R) :
    (w.mul w).i = 2 * w.r * w.i ∧ (w.mul w).j = 2 * w.r * w.j ∧ (w.mul w).k = 2 * w.r * w.k := by
  simp only [Q.mul]
  refine ⟨?_, ?_, ?_⟩ <;> grind
#print axioms square_im

/-- §7.5 subroutine: |Im(W²) × v|² = 4 φ(W)² |Im W × v|². -/
theorem square_probe (w v : Q R) : crossSq (w.mul w) v = 4 * (w.r * w.r) * crossSq w v := by
  simp only [Q.mul, crossSq, cx, cy, cz]
  grind
#print axioms square_probe

/-- INPUT (29) cleared of the denominator: φ(D̄E)² − φ(DE)² = 4 φ(D) φ(E) (Im D · Im E). -/
theorem eq29_dot (d e : Q R) :
    (d.conj.mul e).r * (d.conj.mul e).r - (d.mul e).r * (d.mul e).r = 4 * d.r * e.r * idot d e := by
  simp only [Q.mul, Q.conj, idot]
  grind
#print axioms eq29_dot

/-- Im(AB) = a₀ b + b₀ a + a × b (used in §5.2, §7.5 and §8.1). -/
theorem product_im (a b : Q R) :
    (a.mul b).i = a.r*b.i + b.r*a.i + cx a b ∧ (a.mul b).j = a.r*b.j + b.r*a.j + cy a b ∧
    (a.mul b).k = a.r*b.k + b.r*a.k + cz a b := by
  simp only [Q.mul, cx, cy, cz]
  refine ⟨?_, ?_, ?_⟩ <;> grind
#print axioms product_im

/- Three-vectors for (32). -/
structure V3 (R : Type) where
  x : R
  y : R
  z : R

def V3.add (a b : V3 R) : V3 R := ⟨a.x+b.x, a.y+b.y, a.z+b.z⟩
def V3.sub (a b : V3 R) : V3 R := ⟨a.x-b.x, a.y-b.y, a.z-b.z⟩
def V3.cross (a b : V3 R) : V3 R := ⟨a.y*b.z-a.z*b.y, a.z*b.x-a.x*b.z, a.x*b.y-a.y*b.x⟩
def V3.dot (a b : V3 R) : R := a.x*b.x + a.y*b.y + a.z*b.z
/-- q(a,b) = |a × b|² -/
def qq (a b : V3 R) : R := (a.cross b).dot (a.cross b)
/-- S(a,c;b,d) = Σ_{σ,τ=±1} στ q(a+σc, b+τd) -/
def SS (a c b d : V3 R) : R :=
  qq (a.add c) (b.add d) - qq (a.add c) (b.sub d) - qq (a.sub c) (b.add d) + qq (a.sub c) (b.sub d)

set_option maxHeartbeats 4000000 in
/-- INPUT (32), first line: S(a,c;b,d) = 8[(a×b)·(c×d) − (a×d)·(b×c)]. -/
theorem eq32_first (a b c d : V3 R) :
    SS a c b d = 8 * ((a.cross b).dot (c.cross d) - (a.cross d).dot (b.cross c)) := by
  simp only [SS, qq, V3.add, V3.sub, V3.cross, V3.dot]
  grind
#print axioms eq32_first

set_option maxHeartbeats 4000000 in
/-- INPUT (32), second line, with its constant: S(a,c;b,d) − S(a,d;b,c) = 24 (a×b)·(c×d). -/
theorem eq32_polarization (a b c d : V3 R) :
    SS a c b d - SS a d b c = 24 * (a.cross b).dot (c.cross d) := by
  simp only [SS, qq, V3.add, V3.sub, V3.cross, V3.dot]
  grind
#print axioms eq32_polarization

/-- The constant in (32) pinned at one integer point by plain evaluation (not a proof of the identity). -/
theorem eq32_constant_at_point :
    let a : V3 Int := ⟨1,2,3⟩; let b : V3 Int := ⟨-2,5,1⟩; let c : V3 Int := ⟨4,-1,2⟩; let d : V3 Int := ⟨3,3,-7⟩
    SS a c b d - SS a d b c = 24 * (a.cross b).dot (c.cross d) ∧ (a.cross b).dot (c.cross d) = -116 := by
  decide
#print axioms eq32_constant_at_point

set_option maxHeartbeats 4000000 in
/-- §8.1: det(a₁×a₂, a₂×a₃, a₃×a₁) = det(a₁,a₂,a₃)², written as a triple product. -/
theorem cofactor_det (a b c : V3 R) :
    (a.cross b).dot ((b.cross c).cross (c.cross a)) = (a.dot (b.cross c)) * (a.dot (b.cross c)) := by
  simp only [V3.cross, V3.dot]
  grind
#print axioms cofactor_det

set_option maxHeartbeats 4000000 in
/-- §8.1, cancellation of odd errors: Σ_{σ,τ} q(a+σb, c+τd) = 4[q(a,c)+q(b,c)+q(a,d)+q(b,d)]. -/
theorem even_average (a b c d : V3 R) :
    qq (a.add b) (c.add d) + qq (a.sub b) (c.add d) + qq (a.add b) (c.sub d) + qq (a.sub b) (c.sub d)
      = 4 * (qq a c + qq b c + qq a d + qq b d) := by
  simp only [qq, V3.add, V3.sub, V3.cross, V3.dot]
  grind
#print axioms even_average

/-! Arithmetic. Rational exponents are cleared to integers first, so plain `decide` or `omega` applies. -/

/-- (27): three winding signs per side give 2³ labels per side; the affinity factor is (2³·2³)⁴ = 2²⁴. -/
theorem labels_27 : (2:Nat)^3 = 8 ∧ ((2:Nat)^3 * 2^3)^4 = 2^24 ∧ (2:Nat)^24 = 16777216 := by decide
#print axioms labels_27

/-- (2), (15): in units of P/8: 2P − P/8 = 15P/8; 2P − 4P/8 = 3P/2; 2·4³ = 128; and 128·(2/3)·3 = 256. -/
theorem pressure_factors : (2*8 - 1 = (15:Int)) ∧ (2*8 - 4 = (12:Int)) ∧ ((12:Int)*2 = 3*8) ∧
    ((2:Nat) * 4^3 = 128) ∧ ((128:Nat) * 2 = 256) ∧ ((2:Nat)^3 = 8) := by decide
#print axioms pressure_factors

/-- (23): for even b and 4w ≤ b the gap g = b/2 − 2w satisfies g + b/2 + 2w = b and 2g = b − 4w. -/
theorem times_23 (b w : Nat) (h : 4*w ≤ b) (he : b % 2 = 0) :
    (b/2 - 2*w) + b/2 + 2*w = b ∧ 2*(b/2 - 2*w) = b - 4*w := by omega
#print axioms times_23

/-- (38)–(39): exponents of β in units of 1/6400. R = β^{1/200}; R^{-1/8} = β^{-4/6400};
    e^{-2z₊} carries β^{2/6400}; the product is β^{-2/6400} = β^{-1/3200}. -/
theorem exponents_39 : (200*8 = (1600:Nat)) ∧ ((6400:Nat) / 1600 = 4) ∧ ((6400:Nat) / 3200 = 2) ∧
    ((2:Int) - 4 = -2) ∧ ((6400:Nat) = 2 * 3200) ∧ ((6400:Nat) % 1600 = 0) ∧ ((6400:Nat) % 3200 = 0) := by decide
#print axioms exponents_39

/-- (45): m ≤ R^{1/6} = β^{1/1200}; m^{3/2} R^{-1/4} has exponent (3/2)(1/6) − 1/4 = 0 in R (written 3·4 = 2·6·1);
    m R^{-2} has exponent 1/6 − 2 < 0 (written 1 < 12). -/
theorem exponents_45 : (200*6 = (1200:Nat)) ∧ ((3:Nat)*4 = 2*6) ∧ ((1:Nat) < 2*6) := by decide
#print axioms exponents_45

/-- §10.1 margins with R = β^{1/200}: R^{67+2} ≤ β^{1/2} needs 69·2 ≤ 200; R^{46+2} ≤ β needs 48 ≤ 200;
    R^{18}·R^{1/4} ≤ β^{1/2} needs (4·18+1)·2 ≤ 4·200; R^{36}·R^{1/2} ≤ β needs 2·36+1 ≤ 2·200;
    tree-loop bounds 8+11 = 19 < 21; 4+3·21 = 67; 4+2·21 = 46. -/
theorem margins_10 : ((67+2)*2 ≤ (200:Nat)) ∧ ((46+2:Nat) ≤ 200) ∧ ((4*18+1)*2 ≤ (4*200:Nat)) ∧
    ((2*36+1:Nat) ≤ 2*200) ∧ ((8+11:Nat) = 19) ∧ ((19:Nat) < 21) ∧ ((4+3*21:Nat) = 67) ∧ ((4+2*21:Nat) = 46) := by decide
#print axioms margins_10

/-- (24): a set of m faces has an orientation class with at least m/6 faces: 4·3/2 = 6 orientations;
    an edge lies in 2·(4−1) = 6 faces; three causes times six faces gives 18 (§7.3). -/
theorem counts_24 : ((4*3/2:Nat) = 6) ∧ ((2*(4-1):Nat) = 6) ∧ ((3*6:Nat) = 18) := by decide
#print axioms counts_24

/-- (47): r = D + log 4 gives Pr(|h| > r) ≤ 2e^{D−r} = 2/4 = 1/2; (1/2)·(1/2)²/k·(1/e)... the rational part:
    2·1 = 4·(1/2) i.e. 2·2 = 4, and (1/2)·(1/4) = 1/8 i.e. 2·4 = 8. -/
theorem constants_47 : ((2:Nat)*2 = 4) ∧ ((2:Nat)*4 = 8) := by decide
#print axioms constants_47

end Check2503
