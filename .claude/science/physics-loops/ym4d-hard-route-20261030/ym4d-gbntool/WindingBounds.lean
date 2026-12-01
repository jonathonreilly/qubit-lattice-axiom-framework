import Init

/- Optional exact arithmetic replay for row 2015, Lean 4.36.0.
   The derivations of the walk bounds and the conditional link law are
   in the accompanying note. No enumerated walk counts occur as inputs. -/
namespace GBNTool

def lowerWeight : Rat := 8 / 33
def upperWeight : Rat := 49 / 200
def coupling : Rat := 51 / 50

def lowerLayer (t : Rat) : Rat :=
  let line := (1 + t) / (1 - t)
  let directed := line / (1 - t * line)
  let missing := 4 * directed - 2 * line - 4 / (1 - 2*t) + 4 / (1 - t) - 1
  let tail := 4*t * (3*t)^32 / (1 - 3*t)
  t * (missing + 8*t^5 - tail)

def threeLevel (t : Rat) : Rat :=
  t / (4 + t^2 / (6 + t^2 / 8))

def fiveLevel (t : Rat) : Rat :=
  t / (4 + t^2 / (6 + t^2 / (8 + t^2 / (10 + t^2 / 12))))

def upperLayer (t : Rat) : Rat :=
  let turns := (1 + t + t^2) / (1 - 2*t - 2*t^2 - t^3)
  t + 4*t^2 * turns

def wrapTail (t : Rat) : Rat :=
  4*t^2 * (3*t)^15 / (1 - 3*t)

theorem cap32_growth : (1001/1000 : Rat) < lowerLayer lowerWeight := by decide +kernel

theorem spin_bounds :
    threeLevel coupling / upperWeight < (999/1000 : Rat) ∧ fiveLevel (6*coupling) < (7/9 : Rat) := by
  decide +kernel

theorem planar_bounds :
    upperLayer upperWeight < (13/12 : Rat) ∧
    upperWeight + wrapTail upperWeight < (1/3 : Rat) ∧
    (upperLayer upperWeight - upperWeight)/4 + wrapTail upperWeight < (1/3 : Rat) := by
  decide +kernel

theorem pair_cost :
    (7/9 : Rat)*(13/12)^2 + (2/9 : Rat)*(13/12)*(1/3) = (143/144 : Rat) := by
  decide +kernel

theorem first_corrector_cost : (3/2 : Rat)^2 < (8/3 : Rat)*coupling^4 := by
  decide +kernel

theorem tube_margin :
    (2001/2000 : Rat) < (1 - 128 / (2 : Rat)^20) * (1001/1000) := by decide +kernel

theorem rescaled_corrector_floor :
    (8/3 : Rat) + 32/9 = 56/9 ∧ (3/2 : Rat)^2 < 18/5 := by decide +kernel

#print axioms tube_margin
#print axioms rescaled_corrector_floor
#print axioms cap32_growth
#print axioms spin_bounds
#print axioms planar_bounds
#print axioms pair_cost
#print axioms first_corrector_cost

end GBNTool
