namespace R2456.WardZDetect
set_option maxHeartbeats 0
set_option maxRecDepth 50000
def X (i : Nat) : Int := 2^(48*i)
def ff (u : Nat) : Nat → Int
 | 0 => 1
 | k+1 => ff u k * Int.ofNat (u-k)
def foldI (f : Nat → Int) : Nat → Int
 | 0 => f 0
 | k+1 => foldI f k+f (k+1)
def bin (n k : Nat) : Int := ff n k / ff k k
def con (a i b j u : Nat) : Int :=
 if i > a || j > b then 0 else
 foldI (fun k => (-1)^k*bin u k*ff (a-i) (u-k)*ff i k*ff (b-j) k*ff j (u-k)) u
def delta (a b : Nat) : Int := if a == b then 1 else 0
def test (i j n x y f p q : Nat) : Int :=
 foldI (fun t =>
    let w := i+t
    let z := j+1-t
    (-1)^t * foldI (fun k =>
      let U := k+f
      let V := 1-k+1-f
      let B : Int := if n == 0 && k == 1 then -1 else 1
      B * con 3 w (1+2*f) U p * con 3 z (3-2*f) V q *
        delta (x+p) (w+U) * delta (y+q) (z+V)
    ) 1
 ) 1
def M (i j n x y a b c d : Nat) : Int :=
  test i j n x y 0 a b + X 1 * test i j n x y 1 c d
theorem s20 : test 0 1 0 0 0 0 1 3 = -48 := by decide +kernel
#print axioms s20
theorem s22 : M 0 0 0 0 0 1 2 2 1 = 36+36*X 1 ∧ M 0 0 3 0 0 1 2 2 1 = -12+12*X 1 ∧
  (36:Int)*12+36*12 ≠ 0 := by decide +kernel
#print axioms s22
theorem s42 : M 0 0 0 0 1 0 2 1 1 = -4+6*X 1 ∧ M 0 0 3 1 0 0 2 1 1 = -20-6*X 1 ∧
  (-4:Int)*(-6)+6*20 ≠ 0 := by decide +kernel
#print axioms s42
theorem dims : [15*3+8*9/2,2*15*3+8^2,10*9+4*16,154-16-9,154-5*5,81-7*3,10*6] =
  [81,154,154,129,129,60,60] := by decide +kernel
#print axioms dims
end R2456.WardZDetect
