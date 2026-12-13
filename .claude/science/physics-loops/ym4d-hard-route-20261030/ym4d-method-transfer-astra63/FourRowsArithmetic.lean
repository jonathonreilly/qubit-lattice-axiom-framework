namespace R2456

theorem fourRowsPrices :
   2+4=6 ∧ 2*2=4 ∧ 2*2*2=8 ∧ 2*8=16 ∧
   4*(2*1+1) ≤ 100/2 := by decide
#print axioms fourRowsPrices

theorem fourRowsSpacing (a b : Int) (ha : 4≤a ∧ a≤5)
     (hb : 8≤b ∧ b≤9) :
      3 ≤ a ∧ 3 ≤ b-a ∧ 3 ≤ (a+b)-b ∧ 3 ≤ 20-(a+b) := by omega
#print axioms fourRowsSpacing

theorem fourRowsMargins :
  20/5=4 ∧ 20/4=5 ∧ 2*(20/5)=8 ∧
  20/10=2 ∧ 2<3 ∧ 6*3≤20 ∧ 3*5≤20 ∧ 100/10>2*1+1 := by decide
#print axioms fourRowsMargins

theorem fourRowsBlank (m : Nat) (hm : 1≤m) :
      4*m*3≤50*m ∧ (4*m)*2=8*m := by omega
#print axioms fourRowsBlank
end R2456
