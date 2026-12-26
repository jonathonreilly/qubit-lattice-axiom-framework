namespace R2456.LengthBounds
theorem gain (h w L : Int) (hl : L = max 0 (h+1-w)) :
    0≤L ∧ w-h-1+L≥0 ∧ -L≤w-h-1 ∧ (L=0 ∨ w-h-1+L=0) := by omega
#print axioms gain
theorem moments (h w d : Int) (hm : d ≤ h-w) :
    w-h-1+d≤ -1 ∧ w-h-1+d-d=w-h-1 := by omega
#print axioms moments
theorem scale (w h : Int) : w-(w-h-1)=h+1 := by omega
#print axioms scale
theorem tail (w D L a q : Int) (hl : L=max 0 (D+1-w)) (ha : 0<a)
    (hq : a<q) :
    q*(w-D+L)-a ≥ q-a ∧ q-a>0 := by
  have he : q*1 ≤ q*(w-D+L) := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
  omega
#print axioms tail
theorem shortMoments (w D d a q : Int) (hd : d≤D-w) (ha : 0<a) (hq : a<q) :
   q*(w-D+d)-a ≤ -a := by
  have he := Int.mul_le_mul_of_nonneg_left (show w-D+d ≤ 0 by omega) (show 0≤q by omega)
  omega
#print axioms shortMoments
theorem trees (w v : Int) (hp : w+v=2 ∨ w+v=3) : 4-w-v≥1 := by omega
#print axioms trees
theorem shortNorm (d w h : Int) (hh : h≥max 0 (d-w+1)) :
   w-d+h≥1 := by omega
#print axioms shortNorm
theorem shifts (w h : Int) : w-(h+1)-1=w-h-2 ∧
     w-(h-1)-1=w-h ∧ (w-1)-(h-1)-1=w-h-1 ∧
     (w-3)-(h+1)-1=w-h-1-4 := by omega
#print axioms shifts
theorem regular (u M b : Int) (hu : u>0) (hm : M≥2*b) :
    M+u-2*b>0 ∧ M+u-2*b-b=M+u-3*b := by omega
#print axioms regular
end R2456.LengthBounds
