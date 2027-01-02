namespace R2456

theorem rowCounts :
   4*2^3=32 ∧ (4-2)+(4-2)=4 ∧ (4-2)+(4-1)=5 ∧
   (4-1)+(4-2)=5 ∧ (4-1)+(4-1)=6 ∧
   2*2=4 ∧ 4*2=8 ∧ 1+2=3 := by decide
#print axioms rowCounts

theorem rowReserve (R w : Nat) (hw : 4*w≤R) :
   2*(w+2*(R/8))≤R := by omega
#print axioms rowReserve

theorem rowShort (h l g : Nat) (hl : l≤h) (hg : 2*h≤g) :
   l+h≤2*(2*h-h) ∧ l+h≤2*(g-h) ∧ l+h≤2*h := by omega
#print axioms rowShort

theorem rowExchange (S T : Bool) :
   (if S then 1 else 0)+(if T then 1 else 0) =
      (if S != T then 1 else 0) + 2 * (if S && T then 1 else 0) := by
  cases S <;> cases T <;> decide
#print axioms rowExchange

end R2456
