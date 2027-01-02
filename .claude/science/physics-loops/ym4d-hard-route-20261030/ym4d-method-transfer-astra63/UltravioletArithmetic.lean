namespace R2456

theorem wickWeight (j l : Nat) :
    2+2+j+l = (j+2)+(l+2) := by omega
#print axioms wickWeight

theorem degreeMargin (d : Int) : (d-1)-d = -1 := by omega
#print axioms degreeMargin

theorem stripCounts (l : Nat) (h : l ≥ 1) :
  2 * (l-1) = 2*l-2 ∧ 2*l = 2*l ∧ 2*(2*l-(l+1)) = 2*l-2 ∧
     2*((2*l+1)-(l+1)) = (2*l+1)-1 := by omega
#print axioms stripCounts

theorem stripGain (c t : Int) (h : c < t) :
   4*c < 4*c+(t-c) ∧ (4*c+3*(t-c)) < 4*t ∧
   2*(4*c+(t-c)) < (4*c+3*(t-c))+4*c ∧
   4*t-(4*c+(t-c))=3*(t-c) := by omega
#print axioms stripGain

end R2456
