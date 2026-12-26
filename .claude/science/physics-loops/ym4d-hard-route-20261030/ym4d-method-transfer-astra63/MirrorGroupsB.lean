namespace R2456.MirrorGroups

theorem balance (k a : Int) :
  (2*a)^2 + (2*(k-a))^2 - 2*k^2 = 2*(2*a-k)^2 := by grind
#print axioms balance

theorem gain (k a : Int) (h : 2*a ≠ k) :
    2*k^2 < (2*a)^2 + (2*(k-a))^2 := by
  have h1 : 0 < (2*a-k)^2 := by
    rw [show (2*a-k)^2 = (2*a-k)*(2*a-k) by grind]
    rcases lt_or_gt_of_ne h with h2|h2
    · exact mul_pos_of_neg_of_neg (by omega) (by omega)
    · exact mul_pos (by omega) (by omega)
  have hb := balance k a
  omega
#print axioms gain

theorem counts (n k L R a : Int) (h : L+R+k=2*n) (h1 : L+a=n)
    (h2 : 2*a=k) : L=R ∧ L=n-a ∧ R=n-a := by omega
#print axioms counts

theorem twice (k r : Int) (h : k>0) :
    4*r+2*k>4*r ∧ 4*r-2*k<4*r := by omega
#print axioms twice

theorem gapPrices (a b l h : Int) (h1 : h≤a) (h2 : h≤b) (h3 : l≤h) :
  2*l≤a+b ∧ a-b≤a+b-2*l ∧ b-a≤a+b-2*l := by omega
#print axioms gapPrices

end R2456.MirrorGroups
