import Std
/-! Row 2546, check 0.  Joint information at two boundaries.
Periodic nearest-neighbour chain of five rows  X0 - M - F - R - N - (X0),  each row two bits s = 2*sig + tau.
All weights are strictly positive.  Mark Q = (-1)^(sig+tau) at row M.
N plays X_n, F plays row L-n (diametric to X_n), R plays row L (diametric to X0). -/
namespace CheckE
def sig (s : Nat) : Nat := s / 2
def tau (s : Nat) : Nat := s % 2
def wt (a b : Nat) : Nat := bif a == b then 9 else 1
/-- weight of a full configuration -/
def W (x m f r n : Nat) : Nat :=
  (wt (sig x) (sig m) * wt (tau x) (tau m)) * (wt (tau m) (tau f)) * 1 * 1 * (wt (sig n) (sig x)) + 0*(f+r)
def sgn (m : Nat) : Int := bif (sig m + tau m) % 2 == 0 then 1 else -1
def sumI (h : Nat → Int) (n : Nat) : Int := Nat.rec 0 (fun k r => h k + r) n
def sumQ (h : Nat → Rat) (n : Nat) : Rat := Nat.rec 0 (fun k r => h k + r) n
/-- sum over all configurations of W * Q^e restricted by a test on the configuration -/
def tot (e : Bool) (P : Nat → Nat → Nat → Nat → Nat → Bool) : Int :=
  sumI (fun x => sumI (fun m => sumI (fun f => sumI (fun r => sumI (fun n =>
    bif P x m f r n then (W x m f r n : Int) * (bif e then sgn m else 1) else 0) 4) 4) 4) 4) 4
def Z : Int := tot false (fun _ _ _ _ _ => true)
/-- squared norm of the prediction of Q from two rows; the test picks the two observed rows -/
def norm2 (P : Nat → Nat → Nat → Nat → Nat → Nat → Nat → Bool) : Rat :=
  sumQ (fun a => sumQ (fun b =>
    let u : Rat := tot true (P a b); let v : Rat := tot false (P a b); u*u/v/(Z : Rat)) 4) 4
def S0 : Rat := norm2 (fun a b x _ _ r _ => x == a && r == b)   -- E[Q | X0, R], also Y0
def Sn : Rat := norm2 (fun a b _ _ _ r n => n == a && r == b)   -- E[Q | Xn, R]
def Yn : Rat := norm2 (fun a b _ _ f _ n => n == a && f == b)   -- E[Q | Xn, row L-n]
def PN : Rat := norm2 (fun a b _ _ _ _ n => n == a && b == 0)   -- E[Q | Xn] alone
def PF : Rat := norm2 (fun a b _ _ f _ _ => f == a && b == 0)   -- E[Q | row L-n] alone
theorem s0 : S0 = 256/625 := by decide +kernel
#print axioms s0
theorem yn : Yn = 4096/15625 := by decide +kernel
#print axioms yn
theorem sn : Sn = 0 := by decide +kernel
#print axioms sn
theorem singles : PN = 0 ∧ PF = 0 := by decide +kernel
#print axioms singles
end CheckE
