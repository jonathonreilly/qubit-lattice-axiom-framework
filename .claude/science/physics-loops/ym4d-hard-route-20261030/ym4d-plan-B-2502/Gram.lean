import Lean

namespace GramCheck
variable {R : Type} [Lean.Grind.CommRing R]

structure Vec (R : Type) where
  x : R
  y : R
  z : R

def cross (a b : Vec R) : Vec R :=
  ⟨a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x⟩

def dot (a b : Vec R) : R := a.x*b.x + a.y*b.y + a.z*b.z
def pair (a b c d : Vec R) : R := dot (cross a b) (cross c d)
def add (a b : Vec R) : Vec R := ⟨a.x+b.x,a.y+b.y,a.z+b.z⟩
def sub (a b : Vec R) : Vec R := ⟨a.x-b.x,a.y-b.y,a.z-b.z⟩
def Q (a b : Vec R) : R := pair a b a b
def pol (a c b d : Vec R) : R :=
  Q (add a c) (add b d) - Q (add a c) (sub b d) -
    Q (sub a c) (add b d) + Q (sub a c) (sub b d)

set_option maxHeartbeats 4000000

theorem polarize (a b c d : Vec R) :
    pol a c b d - pol a d b c = 24 * pair a b c d := by
  simp only [pol, Q, pair, dot, cross, add, sub]
  grind
#print axioms polarize

theorem oriented (a b c : Vec R) :
    dot (cross a b) (cross (cross b c) (cross c a)) =
       (dot a (cross b c))^2 := by
  simp only [dot, cross]
  grind
#print axioms oriented

theorem evenAverage (a b c d : Vec R) :
    Q (add a b) (add c d) + Q (sub a b) (add c d) +
      Q (add a b) (sub c d) + Q (sub a b) (sub c d) =
        4 * (Q a c + Q b c + Q a d + Q b d) := by
  simp only [Q, pair, dot, cross, add, sub]
  grind
#print axioms evenAverage

end GramCheck
