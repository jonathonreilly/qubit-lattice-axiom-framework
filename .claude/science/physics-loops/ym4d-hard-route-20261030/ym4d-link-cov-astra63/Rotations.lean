-- Integer margin for the trace of the product of two rotations in FINISH 2474.
-- For c=1/2 the numerator of 2c+c^2 with denominator 4 lies strictly between 4 and 8.
theorem adjacentTraceMultiples :
    2^2 < (2 : Nat)*1*2+1^2 ∧ (2 : Nat)*1*2+1^2 < 2*(2^2) := by decide
#print axioms adjacentTraceMultiples
