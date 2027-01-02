namespace R2456.AllModesB
theorem emptyCap (j t : Int) (h : j+t < 0) : -(j+t) ≥ 1 := by omega
#print axioms emptyCap
theorem poles (p q a k : Int) (h : p+q=2*k) (hp : 0≤a) (hq : a≤p+q) :
    let d := k+3;
    -k ≤ k-a ∧ k-a ≤ k ∧ d-4+1=k ∧ d-3-a=k-a := by omega
#print axioms poles
theorem counts (k m i j : Int) :
    k+m-i-j=k+m-(i+j) ∧ (k-i)+(m-j)=(k-j)+(m-i) := by omega
#print axioms counts
theorem triple (a b c n k : Int) (h : a+b+c=n+1) (hc : c≥2)
    (hk : k<a+b-1) : a+b<n ∧ a+b-1+c=n ∧ k+c<n := by omega
#print axioms triple
theorem specialTriple (n k : Int) (h : k=n-2) :
    2+2+(k-1)=n+1 ∧ 2+(k-1)-1=k ∧ k+2=n := by omega
#print axioms specialTriple
theorem contraction (i j d k : Int) (h : i+j=d) (hi : 0≤i) (hj : 0≤j)
    (hi' : i≤2) (hj' : j≤2) (hd : 2≤d) (hk : k≥6) :
    d≤4 ∧ k-2-i≥0 ∧ k-1-j≥0 ∧ 2+(k-1)-1+2-d=k+2-d ∧
    2-1+2=3 ∧ d+1>2 ∧ d-1≤3 ∧ 2*(k-2-1)≥k := by omega
#print axioms contraction
theorem harmonic (l k : Int) :
    l*(4+2*(k-l)+l-1)=l*(2*k+3-l) := by grind
#print axioms harmonic
theorem denominator (k l : Int) (hl : 1≤l) (hl' : l≤3) (hk : k≥6) :
    k≤2*k+3-l ∧ 0<2*k+3-l := by omega
#print axioms denominator
theorem induction (n a b : Int) (h : a+b=n) (ha : a≥3) (hb : b≥3) :
    2+(a-1)+b=n+1 ∧ a-1≥2 ∧ b≥2 ∧ 2+(a-1)-1=a ∧ (a-1)+b-1=n-2 ∧
    2+b-1=b+1 ∧ a-1+(b+1)=n := by omega
#print axioms induction
end R2456.AllModesB
