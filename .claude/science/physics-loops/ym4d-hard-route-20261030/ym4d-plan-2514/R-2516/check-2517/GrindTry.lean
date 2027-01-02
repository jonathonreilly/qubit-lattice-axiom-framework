theorem t1 (d x p q : Int) : q*(2*d - 3*x) + 18*p*d = (2*q + 18*p)*d - 3*q*x := by grind
#print axioms t1
theorem t2 (a b c : Int) : 3*(a*a + b*b + c*c) - (a+b+c)*(a+b+c) = (a-b)*(a-b) + (a-c)*(a-c) + (b-c)*(b-c) := by grind
#print axioms t2
theorem t3 (a b c d : Int) :
    2 * (a*a - b*b - c*c - d*d) = (2*a)*(2*a) - 2*(a*a + b*b + c*c + d*d) := by grind
#print axioms t3
