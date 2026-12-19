import Init

set_option autoImplicit false

namespace OneVertex

inductive Colour where
  | i | j | k

inductive Plane where
  | first | second

structure QuaternionZ where
  scalar : Int
  i : Int
  j : Int
  k : Int

def basis (a : Colour) : QuaternionZ :=
  match a with
  | .i => ⟨0, 1, 0, 0⟩
  | .j => ⟨0, 0, 1, 0⟩
  | .k => ⟨0, 0, 0, 1⟩

def negQ (a : QuaternionZ) : QuaternionZ :=
  ⟨-a.scalar, -a.i, -a.j, -a.k⟩

def mulQ (a b : QuaternionZ) : QuaternionZ :=
  ⟨a.scalar * b.scalar - a.i * b.i - a.j * b.j - a.k * b.k,
   a.scalar * b.i + a.i * b.scalar + a.j * b.k - a.k * b.j,
   a.scalar * b.j + a.j * b.scalar + a.k * b.i - a.i * b.k,
   a.scalar * b.k + a.k * b.scalar + a.i * b.j - a.j * b.i⟩

def scalarWord (a b c : QuaternionZ) : Int :=
  (mulQ (mulQ a b) c).scalar

def epsilon (a b c : Colour) : Int :=
  match a, b, c with
  | .i, .j, .k | .j, .k, .i | .k, .i, .j => 1
  | .i, .k, .j | .k, .j, .i | .j, .i, .k => -1
  | _, _, _ => 0

-- Each differentiated link supplies one letter of the oriented Wilson word.
-- The mixed coefficient is zero when the two transverse links are in
-- different plaquettes. No boundary colour is traced against another one.
def mixedEntry (p q : Plane) (a b c : Colour) : Int :=
  match p, q with
  | .first, .first | .second, .second =>
      scalarWord (basis a) (basis b) (negQ (basis c))
  | _, _ => 0

def planeDelta (p q : Plane) : Int :=
  match p, q with
  | .first, .first | .second, .second => 1
  | _, _ => 0

theorem openColours (p q : Plane) (a b c : Colour) :
    mixedEntry p q a b c = planeDelta p q * epsilon a b c := by
  cases p <;> cases q <;> cases a <;> cases b <;> cases c <;> rfl

theorem sharedLinkWitness :
    mixedEntry .first .first .i .j .k + mixedEntry .second .second .i .j .k = 2 :=
  rfl

def dotImag (a b : QuaternionZ) : Int :=
  a.i * b.i + a.j * b.j + a.k * b.k

-- For the sewn test with S1 = exp(gA)exp(gB), S2 = exp(gC), the
-- log derivative is <[A,B],C>/4. Check its numerator in all colours.
theorem sewnNumerator (a b c : Colour) :
    dotImag (mulQ (basis a) (basis b)) (basis c) -
      dotImag (mulQ (basis b) (basis a)) (basis c) = 2 * epsilon a b c := by
  cases a <;> cases b <;> cases c <;> rfl

-- In exp(X)exp(-Y) two insertions on one exponential are symmetrized.
-- The factors cleared here are the two-letter factorials.
theorem recodedMixedColours (a b c : Colour) :
    scalarWord (basis a) (basis b) (negQ (basis c)) +
      scalarWord (basis b) (basis a) (negQ (basis c)) = 0 ∧
    scalarWord (basis a) (negQ (basis b)) (negQ (basis c)) +
      scalarWord (basis a) (negQ (basis c)) (negQ (basis b)) = 0 := by
  cases a <;> cases b <;> cases c <;> constructor <;> rfl

-- The two inverse laws below apply to each transverse edge with the
-- identical first endpoint a. They do not require that the frame be fixed.
universe u v

structure GroupLaws (G : Type u) where
  op : G → G → G
  idElem : G
  inv : G → G
  assoc : ∀ (a b c : G), op (op a b) c = op a (op b c)
  idLeft : ∀ (a : G), op idElem a = a
  idRight : ∀ (a : G), op a idElem = a
  invLeft : ∀ (a : G), op (inv a) a = idElem
  invRight : ∀ (a : G), op a (inv a) = idElem

def dress {G : Type u} (s : GroupLaws G) (a edge tip : G) : G :=
  s.op (s.op a edge) (s.inv tip)

def undress {G : Type u} (s : GroupLaws G) (a edge tip : G) : G :=
  s.op (s.op (s.inv a) edge) tip

theorem undressDress {G : Type u} (s : GroupLaws G) (a edge tip : G) :
    undress s a (dress s a edge tip) tip = edge := by
  unfold undress dress
  rw [← s.assoc (s.inv a) (s.op a edge) (s.inv tip),
      ← s.assoc (s.inv a) a edge, s.invLeft, s.idLeft,
      s.assoc edge (s.inv tip) tip, s.invLeft, s.idRight]

theorem dressUndress {G : Type u} (s : GroupLaws G) (a edge tip : G) :
    dress s a (undress s a edge tip) tip = edge := by
  unfold undress dress
  rw [← s.assoc a (s.op (s.inv a) edge) tip,
      ← s.assoc a (s.inv a) edge, s.invRight, s.idLeft,
      s.assoc edge tip (s.inv tip), s.invRight, s.idRight]

-- Abstract form of simultaneous sign reversal at two independent log
-- arguments. The hypotheses follow from inversion and cyclic real trace.
theorem relativeInversion {G : Type u} {S : Type v}
    (op : G → G → G) (inv : G → G) (weight : G → S)
    (reverse : ∀ (x y : G), inv (op x y) = op (inv y) (inv x))
    (twice : ∀ (x : G), inv (inv x) = x)
    (realPart : ∀ (x : G), weight (inv x) = weight x)
    (cyclic : ∀ (x y : G), weight (op x y) = weight (op y x))
    (x y : G) :
    weight (op (inv x) y) = weight (op x (inv y)) := by
  calc
    weight (op (inv x) y) = weight (inv (op (inv x) y)) := (realPart _).symm
    _ = weight (op (inv y) x) := by rw [reverse, twice]
    _ = weight (op x (inv y)) := cyclic _ _

#print axioms openColours
#print axioms sharedLinkWitness
#print axioms sewnNumerator
#print axioms recodedMixedColours
#print axioms undressDress
#print axioms dressUndress
#print axioms relativeInversion

end OneVertex
