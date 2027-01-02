import Std

/- Derive the ordered charge-pair signs using the transformed slot,
   the multiplier at the FIRST momentum and the odd product rule.
   The heat scalars b,l have been removed. -/
namespace Contract
inductive F | A | c | K | src deriving DecidableEq
open F
def sign : F → Int
  | c | K => -1
  | A | src => 1

-- Unit tensors i*q, M, i*P*q, identity, and zero.
inductive T | iq | m | ipq | unit | z deriving DecidableEq
open T
def Q (direction : Int) : F → F × Int × T
  | A => (c,direction,iq)
  | c => (c,0,z)
  | K => (A,-1,m)
  | src => (K,-direction,iq)

def J (ghostSign : Int) : F → F → Int × T
  | A,A => (1,m)
  | c,K | K,c => (ghostSign,ipq)
  | _,_ => (0,z)
def D : F → F → Int × T
  | A,K | K,A => (1,unit)
  | c,src | src,c => (-1,unit)
  | _,_ => (0,z)

-- Result columns: P²δ, P q_i q_j, P² scalar, i q, M.
-- A sixth column flags any unhandled nonzero product.
abbrev C := Int × Int × Int × Int × Int × Nat
def mult (scalarResult : Bool) (k : Int) : T → T → C
  | z,_ | _,z => (0,0,0,0,0,0)
  | iq,ipq => if scalarResult then (0,0,-k,0,0,0) else (0,-k,0,0,0,0)
  | m,m => (k,-k,0,0,0,0)  -- M*M = P M
  | m,unit => (0,0,0,0,k,0)
  | iq,unit => (0,0,0,k,0,0)
  | _,_ => (0,0,0,0,0,1)

def plus : C → C → C
  | (a,b,c',d,e,u), (f,g,h,i,j,v) => (a+f,b+g,c'+h,d+i,e+j,u+v)
def scalar : F → Bool
  | c | src => true
  | _ => false

def changed (L : F → F → Int × T) (a b : F) : C :=
  let (i,k,v) := Q 1 a
  let (j,l,w) := Q (-1) b
  let (coeff,s) := L i b
  let (n,t) := L a j
  let sc := scalar a && scalar b
  plus (mult sc (k*coeff) v s) (mult sc (sign a*l*n) w t)

def dotD (a b : F) : C :=
  let (k,_) := D a b
  if scalar a then (0,0,-k,0,0,0) else (-k,0,0,0,0,0)

theorem derive (a b : F) :
    changed (J 1) a b = dotD a b ∧ changed D a b = (0,0,0,0,0,0) := by
  cases a <;> cases b <;> decide +kernel
#print axioms derive

theorem wrong_ghost (flip : Int) (hf : flip = -1) :
    changed (J flip) A K ≠ dotD A K ∧
    changed (J flip) c src ≠ dotD c src := by
  subst flip
  decide +kernel
#print axioms wrong_ghost

-- Degree separations in the two inductions.
theorem q_shift (a b d w : Int) :
    (d + a - w) - (a + 1 - b) = d + b - w - 1 := by omega
#print axioms q_shift

theorem odd_force (d h w : Int) (hw : w ≤ h) :
    d + 3 - h - 1 - 4 = d - h - 2 ∧ d - h - 2 < d - w - 1 := by omega
#print axioms odd_force

theorem taylor_cut (d h j : Int) :
    (j ≤ h-d → d-h-1+j ≤ -1) ∧ (h-d < j → 0 ≤ d-h-1+j) := by omega
#print axioms taylor_cut

theorem homotopy_decay (d w k : Int) :
    (k ≤ w-d → w-d-k-(w-d+1-k) = -1) ∧
    (w-d < k → w-d-k ≤ -1) := by omega
#print axioms homotopy_decay

theorem rank_step (r n i : Nat) (h : i ≤ n) :
    (r + 2*(n-i)) + (2+2*i) - 2 = r + 2*n := by omega
#print axioms rank_step

theorem short_and_long (w d : Int) (hw : 1 ≤ w) (hd : 1 ≤ d) :
    d-w ≤ d-1 ∧ 0 ≤ d-1 ∧ 3-1-4 = (-2 : Int) := by omega
#print axioms short_and_long
end Contract

