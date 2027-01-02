#eval Lean.versionString

abbrev Vec := Int × Int × Int
abbrev Mat := Vec × Vec × Vec

def inner (v w : Vec) : Int :=
  v.1*w.1 + v.2.1*w.2.1 + v.2.2*w.2.2

def act (a : Mat) (x : Vec) : Vec :=
  (inner a.1 x, inner a.2.1 x, inner a.2.2 x)

def transpose (a : Mat) : Mat :=
  ((a.1.1, a.2.1.1, a.2.2.1),
   (a.1.2.1, a.2.1.2.1, a.2.2.2.1),
   (a.1.2.2, a.2.1.2.2, a.2.2.2.2))

def mul (a b : Mat) : Mat :=
  let bt := transpose b
  transpose (act a bt.1, act a bt.2.1, act a bt.2.2)

def r₁ : Vec := (1,-1,0)
def p₁ : Vec := (1,1,-2)
def r₂ : Vec := (1,0,-1)
def p₂ : Vec := (-1,2,-1)
def n₀ : Vec := (1,1,1)

theorem junction :
    inner n₀ n₀ = 3 ∧
    inner r₁ n₀ = 0 ∧ inner p₁ n₀ = 0 ∧
    inner r₂ n₀ = 0 ∧ inner p₂ n₀ = 0 ∧
    inner r₁ p₁ = 0 ∧ inner r₂ p₂ = 0 ∧
    inner r₁ r₁ = 2 ∧ inner r₂ r₂ = 2 ∧
    inner p₁ p₁ = 6 ∧ inner p₂ p₂ = 6 ∧
    inner r₁ r₂ = 1 ∧ inner r₁ p₂ = -3 ∧
    inner p₁ r₂ = 3 ∧ inner p₁ p₂ = 3 := by decide
#print axioms junction

def A : Mat := ((2,0,0),(0,1,-3),(0,1,1))
def B : Mat := ((1,0,3),(0,2,0),(-1,0,1))
def C : Mat := ((4,6,6),(6,-1,-9),(-2,3,-5))
theorem rotationProduct : mul (mul A B) A = C := by decide
#print axioms rotationProduct

def n : Vec := (3,2,0)
def l : Vec := (-2,3,0)
def z : Vec := (0,0,1)
def comb (i : Int) (x : Vec) (j : Int) (y : Vec) : Vec :=
  (i*x.1+j*y.1, i*x.2.1+j*y.2.1, i*x.2.2+j*y.2.2)

theorem fixedDirection :
    inner n n = 13 ∧ inner l l = 13 ∧ inner l n = 0 ∧
    act C n = comb 8 n 0 z ∧
    act C l = comb (-5) l 13 z ∧ act C z = comb (-3) l (-5) z ∧
    (5 : Int)^2 + 13*3 = 8^2 ∧
    (2 * (-5) : Int) % 8 ≠ 0 := by decide
#print axioms fixedDirection
