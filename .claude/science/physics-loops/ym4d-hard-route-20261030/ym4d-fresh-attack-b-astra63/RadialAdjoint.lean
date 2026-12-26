-- Row 2467. Coefficients of the three-generator actions in JY.
-- The basis is (i P, D or B, i K), with h = 1 on time, -1 on space.
-- Four times exp((i/2) ad K0), and exp(-2 i ad P0), respectively.
namespace RadialAdjoint

abbrev Col := Int × Int × Int

def left (h : Int) (v : Col) : Col :=
  let (x,y,z) := v
  (4*x, 4*(y-x), 4*z+h*(2*y-x))

def middle (h : Int) (v : Col) : Col :=
  let (x,y,z) := v
  (x+2*y-4*h*z, y-4*h*z, z)

def conjugate (h : Int) (v : Col) : Col :=
  left h (middle h (left h v))

def columns (h : Int) : Col × Col × Col :=
  (conjugate h (1,0,0), conjugate h (0,1,0), conjugate h (0,0,1))

theorem time : columns 1 = ((0,0,-4),(0,-16,0),(-64,0,0)) := by decide
#print axioms time

theorem space : columns (-1) = ((0,0,4),(0,-16,0),(64,0,0)) := by decide
#print axioms space

end RadialAdjoint

