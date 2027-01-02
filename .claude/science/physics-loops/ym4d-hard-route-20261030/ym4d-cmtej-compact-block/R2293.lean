/- Row 2293. Core-only arithmetic for the block in the companion note.
   Coordinates below are the transverse (2,3,4) coordinates of direction-1 links. -/
import Init

namespace R2293

abbrev Site := Int × Int × Int

def neighbours (p : Site) : List Site :=
  let (x, y, z) := p
  [(x+1,y,z), (x-1,y,z), (x,y+1,z), (x,y-1,z), (x,y,z+1), (x,y,z-1)]

def spins : List Site := [(0,0,-1), (0,0,0), (0,0,1)]

def sameSite (a b : Site) : Bool :=
  decide (a.1 = b.1) && decide (a.2.1 = b.2.1) && decide (a.2.2 = b.2.2)

def inside (p : Site) : Bool := spins.any (sameSite p)

def leaves (p : Site) : List Site :=
  (neighbours p).filter (fun q => !(inside q))

theorem leafDegrees : spins.map (fun p => (leaves p).length) = [5,4,5] := rfl
#print axioms leafDegrees

theorem distinctLeaves : ((spins.flatMap leaves).eraseDupsBy sameSite).length = 14 := rfl
#print axioms distinctLeaves

theorem internalIncidences :
    (spins.flatMap (fun p => (neighbours p).filter inside)).length = 4 := rfl
#print axioms internalIncidences

theorem carrierCounts : 14 + 2 = 16 ∧ 14 + 2 * 16 = 46 ∧ 3^4 - 1 = 80 := by decide
#print axioms carrierCounts

def stiffness (a b c : Int) : Int × Int × Int :=
  (6*a-b, -a+6*b-c, -b+6*c)

theorem inverseColumns :
    stiffness 35 6 1 = (204,0,0) ∧
    stiffness 6 36 6 = (0,204,0) ∧
    stiffness 1 6 35 = (0,0,204) := by decide
#print axioms inverseColumns

theorem adjacentEntry : 6 * 34 = 204 ∧ 4 * 34 > 81 := by decide
#print axioms adjacentEntry

theorem leafPairs :
    2 * (5*4/2) + 4*3/2 = 26 ∧
    2*5*4 = 40 ∧ 5*5 = 25 ∧ 26+40+25 = 14*13/2 := by decide
#print axioms leafPairs

theorem budgetAndTail :
    2*8 = 2^4 ∧ 8 < 200*(80+1) ∧ 9*11 < 4*3*9 := by decide
#print axioms budgetAndTail

theorem faceBudget : 4*6^4 < 100*(80+1) ∧ 2^4 < 3^3 := by decide
#print axioms faceBudget

theorem footprint : 4*(8+24) = 128 ∧ 128^2 = 16384 ∧ 1+6 = 7 := by decide
#print axioms footprint

theorem scalarPowers :
    4*3 = 2*6 ∧ 3*3 = 9 ∧ 2*24-9 = 39 ∧ 16-2 = 14 ∧ 9-6 = 3 ∧
    3^4 = 81 ∧ 6*(6*6-1)-6 = 204 ∧ 6^2-2 = 34 := by decide
#print axioms scalarPowers

end R2293
