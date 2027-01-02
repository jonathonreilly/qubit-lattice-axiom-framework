namespace R2456.ExpansionMargins
theorem strata (j l : Int) (h : l<j+1) : j+1-l≥1 := by omega
#print axioms strata
theorem powers (t m j h l : Int) :
    (4+t+l)-4-l=t ∧ (3+t+l)-3-l=t ∧
    m-t-(m-t+1)=-1 ∧ j+h+1-(j+h)=1 ∧
    4+(l-1)+(t)=3+l+t := by omega
#print axioms powers
theorem near (l k : Int) (h : k≥max (l+1) 0) :
    k-l≥1 ∧ k≥0 := by omega
#print axioms near
theorem far (k b m t : Int) (h : b≤m) (hk : k≥max (m-t+1) 0) :
   k+t-b≥1 ∧ b-t-max (m-t+1) 0≤ -1 := by omega
#print axioms far
theorem sampleLoss (p i B L R J c : Int) (hp : i<p) (hb : B≥0)
    (hl : 3*B≥4*(L+R)) (hj : J≥c+B*p+R) :
   J-c-B*i≥R ∧ B*(4*p-1-4*i)-4*L ≥ 4*R := by
  have h : B*i≤B*(p-1) := Int.mul_le_mul_of_nonneg_left (by omega) hb
  have h' : B*(4*p-1-4*i)≥B*3 := Int.mul_le_mul_of_nonneg_left (by omega) hb
  grind
#print axioms sampleLoss
theorem entries (p i : Int) (hi : i≤p) (hp : p≥1) :
   p+1-i≥1 ∧ 2*p≥p+1 ∧ p-1+1=p ∧ p+2-1=p+1 := by omega
#print axioms entries
theorem clearedReflection (d b a x y : Int) (h : d=1-2*b+a*y) :
    -2*x*d + 2*(1-2*b)*x= -2*a*y*x := by grind
#print axioms clearedReflection
theorem inversion (s b t x : Int) :
    (s+2*b+t)-s=2*b+t ∧
    s*x-2*b+(s+2*b+t-s)=s*x+t := by omega
#print axioms inversion
theorem eliminate (p m H e a L : Int) (he : e+a*(L+m)<1)
    (hh : a*(H+1-e-m)>p+1) :
    p+1-e-a*L-a*m>p ∧ a*(H+1-e)-a*m>p+1 := by grind
#print axioms eliminate
theorem clearedEliminate (p m H e a L R u : Int)
    (he : e*R+a*(L+m)*R < u)
    (hh : a*((H+1)*R-e-m*R)>(p+1)*R*R) :
   (p+1)*R*R-e*R-a*L*R-a*m*R>(p+1)*R*R-u ∧
   a*((H+1)*R-e)-a*m*R>(p+1)*R*R := by grind
#print axioms clearedEliminate
end R2456.ExpansionMargins
