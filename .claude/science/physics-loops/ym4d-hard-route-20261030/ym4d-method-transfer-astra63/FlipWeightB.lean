namespace R2456.FlipWeightB
set_option maxHeartbeats 0
set_option maxRecDepth 20000
def evenPart : Nat → Rat
  | 0 => 1
  | k+1 => 2*(k+1)*evenPart k
def oddPart : Nat → Rat
  | 0 => 1
  | k+1 => (2*k+1)*oddPart k
-- E t^(2p) rho^(2q) on S^3.
def m (p q : Nat) : Rat := 2*oddPart p * oddPart (q+1) / evenPart (p+q+1)
def Q (a b c d e : Rat) : Rat :=
  (a*m 2 2+b*m 1 3+c*m 1 2+d*m 0 3+e*m 0 4) / 60
theorem list :
  Q (512*21) (512*21) (512*7) (512*4) 0 = 112/3 ∧
  Q (-1536*7) (-1536*7) 0 1536 0 = 0 ∧
  Q (3584*3) (3584*6) (3584*2) (3584*2) (3584*3) = 560/3 ∧
  Q 0 (512*21) (512*14) (512*17) (512*21) = 560/3 := by decide +kernel
#print axioms list
theorem charges : ((112:Rat)/3)*(1/3+1/6)=56/3 ∧
       9*(-112/9:Rat)+3*(56/3+56/3)=0 ∧
       9*(56/3:Rat)+3*(-112/9+56/3)=560/3 := by decide +kernel
#print axioms charges
def fact : Nat → Rat
  | 0 => 1
  | n+1 => (n+1)*fact n
def be (p q : Nat) : Rat := fact (p-1)*fact (q-1)/fact (p+q-1)
def ch (p k : Nat) : Rat := fact p/fact k/fact (p-k)
def term (a b r i j : Nat) : Rat :=
  if (i+j)%2 == 1 then 0 else
    let h := (i+j)/2
    let k := h+r
    (-180 : Rat)*(-1)^(b-j)*ch a i*ch b j*m h r * be (2+k) (5-k) *
         be (a+k-i-1) (b+k-j-2)
def vs (a b r : Nat) : Rat :=
 ((List.range (a+1)).map fun i =>
   ((List.range (b+1)).map (fun j => term a b r i j)).sum).sum
def A : Rat := 16*(-2*vs 1 2 2-4*vs 1 0 3+vs 0 3 2+3*vs 0 1 3)/75
def B : Rat := 16*(-vs 2 1 2+2*vs 1 2 2+2*vs 1 0 3-vs 0 1 3)/15
theorem volumes : A=8/5 ∧ B = -4 ∧ 4*A=32/5 ∧ -B/2=2 := by decide +kernel
#print axioms volumes
theorem ratios : -(56/3:Rat)/(4*A)= -35/12 ∧ -(7/6:Rat)/(-B/2)= -7/12 := by decide +kernel
#print axioms ratios
end R2456.FlipWeightB
