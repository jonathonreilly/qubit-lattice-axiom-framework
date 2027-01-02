namespace R2456.NestedWard
theorem outer (q n t : Int) (ht : 0 ≤ t) (hq : q=n+t) :
    q-t-max (n+1) 0≤ -1 ∧
    (n≥0 → max (q+1) 0-t-max (n+1) 0=0) ∧
    (n<0 → min (max (q+1) 0-t) 0 ≥ n+1) ∧
    (q<0 → -t≥n+1) := by omega
#print axioms outer
theorem inner (q n t : Int) (hq : q=n+t) :
    q+1-t-n=1 ∧ n+1=q+1-t ∧
    max (q+1) 0-t≥n+1 := by omega
#print axioms inner
theorem localShell (h j t l n q : Int) (h1 : h=j+l) (h2 : q=n+t) :
    (l-t)+j-h= -t ∧ (h+1)-h=1 ∧
    -t+q+1=n+1 ∧ -t + h=(l-t)+j ∧ (l-t)-(j+l)+j= -t := by omega
#print axioms localShell
theorem envelopes (n p : Int) :
   p + (n-p+1)=n+1 ∧ p+max (n-p+1) 0≥n+1 ∧
   (n<p → p≥n+1) := by omega
#print axioms envelopes
theorem euler (n j : Int) (hn : n≥0) :
   n+1≥1 ∧ (j+1)-1=j ∧ (0:Int)<2*(n+1) := by omega
#print axioms euler
theorem interpolation (u v s l : Int) (h : s>0) (h1 : u≥0) (h2 : v≥0)
    (h3 : u≤s) (h4 : l=s*v) :
   (s-1)*u≥s*u-s ∧ l≥s*v := by grind
#print axioms interpolation
theorem colorChange (x y : Int) :
    (x-y)+(y-x)=0 ∧ 2*(x+y)-2*y=2*x ∧ 2-1=1 := by omega
#print axioms colorChange
end R2456.NestedWard
