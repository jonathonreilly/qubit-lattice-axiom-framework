namespace R2456.WardShell
theorem margins (j s l : Int) (hs : 3 ≤ s) (h : l ≤ 1) :
  let d := s+2
  let m := j+s-1-l
  3+l-d-j+(m+1) = 1 ∧ 4+l-(d+1)-j+(m+1) = 1 ∧
  3+l-d-4 ≤ -5 ∧ 4+l-(d-1)-4 ≤ -3 ∧
  4+l-(d+1) = l-(s-1) ∧ 3+l-d = l-(s-1) ∧ d-1=s+1 := by omega
#print axioms margins
theorem edge (j s l : Int) (hs : 2 ≤ s) (h : l ≤ 1) (hz : 0 ≤ l) :
  j ≤ j+s-1-l ∧ s+2-3-l=s-1-l ∧ 4+l-4-4 ≤ -3 ∧
  4+1-(2+2)-4 = -3 ∧ 0 ≤ s-1-l := by omega
#print axioms edge
theorem signs (b c f v : Int) : (b-(c-f)=v) → c = b-(v-f) := by omega
#print axioms signs
theorem logarithm (j d k : Int) : 4*j+3 ≤ 4*(j+1) ∧ 2*d < 2*d+1 ∧
    1-4*k+4*k = 1 := by omega
#print axioms logarithm
end R2456.WardShell
