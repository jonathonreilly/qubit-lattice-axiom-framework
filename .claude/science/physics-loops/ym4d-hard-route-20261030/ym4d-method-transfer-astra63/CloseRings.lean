namespace R2456.CloseRings
theorem der (x n : Int) :
    (1+x)-(n+1)*(x-1) = n+2-n*x ∧
    (1+x)^2-4*x=(x-1)^2 ∧
    (1-2*n)-1+2*n=0 ∧ (2*n+1)-(2*n-1)=2 := by grind
#print axioms der
theorem upper (x n : Int) (hx : x≥1) (hn : 1≤n) (hm : n≤2) :
    -(2*x) ≤ -n*x+n+2 ∧ -n*x+n+2 ≤ 2*x ∧
       (2*n-2) ≤ 2 := by
   have a : 0 ≤ (2-n)*(x-1) := Int.mul_nonneg (by omega) (by omega)
   have b : 0 ≤ n*(x-1) := Int.mul_nonneg (by omega) (by omega)
   grind
#print axioms upper
theorem integration :
   2*12=3*2^3 ∧ (2:Int)*6=12 ∧ (6:Int)*3>2 ∧ (2:Int)^2=2*2 := by decide +kernel
#print axioms integration
theorem reduce (a t u k : Int) :
    (1+k)*(a-t)-(a-t+k*(u-t))=k*(a-u) := by grind
#print axioms reduce
end R2456.CloseRings
