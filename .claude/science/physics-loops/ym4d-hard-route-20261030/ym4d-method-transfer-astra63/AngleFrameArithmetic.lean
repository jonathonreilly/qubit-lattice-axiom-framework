namespace R2456

theorem normalPeriodsA (t b : Int) :
    (t+b)*(t-b)=t*t-b*b ∧
    -(t-b)*(t-b)=2*b*t-(t*t+b*b) ∧
    (t+b)*(t+b)=2*b*t+(t*t+b*b) := by
  grind
#print axioms normalPeriodsA

theorem normalPeriodsB (t b : Int) :
    2*b*b= -(t*t-b*b)+(t*t+b*b) ∧
    -(2*t*t)= -(t*t-b*b)-(t*t+b*b) := by
  grind
#print axioms normalPeriodsB

theorem diagonalPeriodChange (t b : Int) :
    (t+b)-(t-b)=2*b ∧ (t+b)+(t-b)=2*t := by
  grind
#print axioms diagonalPeriodChange

theorem pairedRemoval (c s u v x y k : Int) :
    c*(c*u*x+s*v*y-k*c*v)+s*(s*u*x-c*v*y-k*s*v) =
      (c*c+s*s)*(u*x-k*v) := by
  grind
#print axioms pairedRemoval

end R2456
