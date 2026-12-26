/- Row 2456. Finite-dimensional constants for XXI-XXIII.
   Apply imaginary quaternion generators directly to coordinates. -/
namespace R2456
abbrev QVec := Int × Int × Int × Int
def leftQ (i : Nat) : QVec → QVec
  | (a,b,c,d) =>
    if i = 1 then (-b,a,-d,c)
    else if i = 2 then (-c,d,a,-b)
    else (-d,-c,b,a)
def rightQ (i : Nat) : QVec → QVec
  | (a,b,c,d) =>
    if i = 1 then (-b,a,d,-c)
    else if i = 2 then (-c,-d,a,b)
    else (-d,c,-b,a)
def traceQ (f : QVec → QVec) : Int :=
  (f (1,0,0,0)).1 + (f (0,1,0,0)).2.1 +
    (f (0,0,1,0)).2.2.1 + (f (0,0,0,1)).2.2.2
theorem mixedTraces :
    traceQ (leftQ 1 ∘ rightQ 1) = 0 ∧ traceQ (leftQ 1 ∘ rightQ 2) = 0 ∧
    traceQ (leftQ 1 ∘ rightQ 3) = 0 ∧ traceQ (leftQ 2 ∘ rightQ 1) = 0 ∧
    traceQ (leftQ 2 ∘ rightQ 2) = 0 ∧ traceQ (leftQ 2 ∘ rightQ 3) = 0 ∧
    traceQ (leftQ 3 ∘ rightQ 1) = 0 ∧ traceQ (leftQ 3 ∘ rightQ 2) = 0 ∧
    traceQ (leftQ 3 ∘ rightQ 3) = 0 := by decide
#print axioms mixedTraces
theorem diagonalTraces :
    traceQ (leftQ 1 ∘ leftQ 1) = -4 ∧
    traceQ (leftQ 2 ∘ leftQ 2) = -4 ∧
    traceQ (leftQ 3 ∘ leftQ 3) = -4 ∧
    traceQ (rightQ 1 ∘ rightQ 1) = -4 ∧
    traceQ (rightQ 2 ∘ rightQ 2) = -4 ∧
    traceQ (rightQ 3 ∘ rightQ 3) = -4 := by decide
#print axioms diagonalTraces
theorem wallWeights :
    (1:Nat)+1=2 ∧ 2*1+2=4 ∧ 2*2=4 ∧ 4*2=8 ∧
    4*3=2*6 ∧ 2*3=6 ∧ 2*2≤2*3 ∧ 128=2^7 := by decide
#print axioms wallWeights
theorem logarithmCoefficient :
    (2:Nat)*4*(12-1)*3=11*2*12 ∧ 12=3*4 ∧ 2*4=8 := by decide
#print axioms logarithmCoefficient
end R2456
