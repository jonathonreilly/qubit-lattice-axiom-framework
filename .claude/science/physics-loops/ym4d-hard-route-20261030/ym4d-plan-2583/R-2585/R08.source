import Std

namespace R2585Costs

-- The change-of-metric block completion, with its diagonal eigenvalue
-- encoded by ||p||^2 = n/(6+l) and <p,q> = n/(6+l).
theorem projection (l p y v : Int) :
    6*(p+y)-(6+l)*p+l*(p+v) = 6*y+l*v := by
  grind
#print axioms projection

theorem absorption (l y v : Int) :
    24*(6*y^2+l*y*v)+(l*v)^2=(12*y+l*v)^2 := by
  grind
#print axioms absorption

-- Subtraction of the product conditional mean at a second independent value.
theorem radial (b x y : Int) :
    (b*(0-(6-x)^2)-3*(6-x))-(b*(0-(6-y)^2)-3*(6-y)) =
    12*b*(x-y)+3*(x-y)-b*(x^2-y^2) := by
  grind
#print axioms radial

-- Cauchy-Schwarz factor for the four terms in (BA).
theorem four (x y z w : Int) :
    4*(x^2+y^2+z^2+w^2)-(x+y+z+w)^2 =
    (x-y)^2+(x-z)^2+(x-w)^2+(y-z)^2+(y-w)^2+(z-w)^2 := by
  grind
#print axioms four

-- Densities on a single real fiber, common constant c, no symmetry of A.
theorem fiber (x y c : Int) :
    2*x*y-(x^2+y^2)=2*(x-c)*(y-c)-((x-c)^2+(y-c)^2) := by
  grind
#print axioms fiber

-- n=||A Omega||^2, a=||A* Omega||^2, b=<A* Omega,A Omega>.
theorem skew (a b n : Int) :
    (a+n-2*b)+2*(b-n)=a-n := by
  grind
#print axioms skew

theorem spherical (j : Nat) :
    1+j*(j+2)=(j+1)^2 := by
  grind
#print axioms spherical

-- Exponents in (Z1)-(Z6), (AC)-(AH), and (BA)-(BE).
theorem receipts :
    7*16 < 8*15 ∧ 10 ≥ 2+4*2 ∧
    16+32=48 ∧ 32-4-2=26 ∧ 48-16=32 ∧
    2*(1+6)=14 ∧ 2*32=64 ∧ 2*6=12 ∧
    4+6=10 ∧ 2*4=8 ∧ 4+3=7 ∧ 4+9=13 ∧ 10+12=22 ∧
    3*3=9 ∧ 2*13=26 ∧ 2*11=22 ∧
    3*5>2*7 ∧ 2*5>7 ∧ 3*3>2*4 ∧
    24+1=25 ∧ 12*8=96 ∧ 3*2=6 ∧
    3*5-2*4>3 := by
  decide +kernel
#print axioms receipts

-- Support fits for sufficiently large D with 16 R <= D.
theorem radius (D R : Nat) (h : 128 ≤ D) (hr : 32*R ≤ D) :
    D/8 + 2*(D/16 + 2*(D/32-1)) + 2*R+4 < D/2 := by
  omega
#print axioms radius

-- Adjacent dyadic ratio times powers in (Z3) and (BE).
theorem dyad (x : Nat) :
    (2*x)^2 = 4*x^2 ∧ (2*x)^3=8*x^3 := by
  constructor <;> grind
#print axioms dyad

end R2585Costs
