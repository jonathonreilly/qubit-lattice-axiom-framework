namespace R2456.SignedWalk
set_option maxHeartbeats 0
set_option maxRecDepth 50000
def cyc (n : Nat) (a : Int) : Int :=
   let x := (List.range (n-1)).foldl (fun v _ => (v.2,a*v.2-5*v.1)) ((2:Int),a)
   x.2
def trace (t n : Nat) : Int :=
   let w : Int := 54*(1+(-1)^n)
   if t=0 then w+cyc n 6+6*cyc n 3+12*cyc n 0+8*cyc n (-3)
   else w+2*cyc n 5+9*cyc n 2+12*cyc n (-1)+4*cyc n (-4)
def coeff (t : Nat) : List Int :=
   (List.range 20).foldl (fun s i =>
      let r := s.zipIdx.foldl (fun a u => a+u.1*2*trace t (u.2+1)) (0:Int)
      (r / (Int.ofNat (i+1)))::s) [1]
def total (n : Nat) := (coeff 0)[20-n]!+3*(coeff 1)[20-n]!
theorem spectrum : 2*2=4 ∧ 2*4+1=9 ∧ 2*4+4=12 ∧
   2+9+12+4=27 ∧ 3*3*3=27 ∧
   (4-2:Int)=2 ∧ (4+1:Int)=5 ∧ (1-2:Int)=(-1) ∧
   (1+1:Int)=2 ∧ ((-2)-2:Int)=(-4) ∧ ((-2)+1:Int)=(-1) := by decide +kernel
#print axioms spectrum
theorem counts : (coeff 0).length=21 ∧ (coeff 1).length=21 ∧
    total 12=4*78234957 ∧ total 14=4*2037721860 ∧
    total 16=4*52705291005 ∧ total 18=4*1395215107416 ∧
    total 20=4*36979926365934 := by decide +kernel
#print axioms counts
end R2456.SignedWalk
