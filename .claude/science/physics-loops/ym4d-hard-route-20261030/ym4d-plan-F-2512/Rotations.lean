namespace Rotation2512
abbrev H := Int × Int × Int × Int
def mul (x y : H) : H :=
  let (a,b,c,d) := x
  let (e,f,g,h) := y
  (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
def ii : H := (0,1,0,0)
def rj (c s : Int) : H := (c,0,s,0)
def rk (c s : Int) : H := (c,0,0,s)
-- Formal polynomial with c = cos(theta), s = sin(theta) in the application.
theorem scalarDerivative (c s : Int) :
    (mul (mul ii (rj c s)) (rk c s)).1 -
    (mul (mul (rj c s) ii) (rk c s)).1 = -2*s^2 := by
  simp [mul,ii,rj,rk]
  <;> grind
#print axioms scalarDerivative

-- Order of quantifiers. L, refinements and the time threshold may depend
-- on the displayed time. The fixed noise is the same for all of them.
def AtScale (f : Nat → Nat → Nat → Nat → Nat → Prop) (a t : Nat) : Prop :=
  ∀ tol, ∃ L₀, ∀ L ≥ L₀, ∃ N₀, ∀ n ≥ N₀, f a t tol L n

def Goal (f : Nat → Nat → Nat → Nat → Nat → Prop) : Prop :=
  ∃ a, ∃ t₀, ∀ t ≥ t₀, AtScale f a t

theorem commonNoise (f g : Nat → Nat → Nat → Nat → Nat → Prop)
    (h : ∀ a t, AtScale f a t ↔ AtScale g a t) : Goal f ↔ Goal g := by
  constructor
  · rintro ⟨a, t₀, p⟩
    exact ⟨a,t₀,fun t ht => (h a t).mp (p t ht)⟩
  · rintro ⟨a, t₀, p⟩
    exact ⟨a,t₀,fun t ht => (h a t).mpr (p t ht)⟩
#print axioms commonNoise

end Rotation2512
