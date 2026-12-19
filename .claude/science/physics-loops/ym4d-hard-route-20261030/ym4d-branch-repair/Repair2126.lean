-- Row 2126 arithmetic checks.  Lean 4.36.0, Init only, kernel `decide` (no native_decide).
-- Fractions are unreduced pairs (numerator, denominator) of natural numbers.
-- What the kernel checks: only the finite rational inequalities stated below.
-- The Haar, walk, lifting and parity arguments are written proofs in the note.

def qadd (a b : Nat × Nat) : Nat × Nat := (a.1 * b.2 + b.1 * a.2, a.2 * b.2)
def qsub (a b : Nat × Nat) : Nat × Nat := (a.1 * b.2 - b.1 * a.2, a.2 * b.2)
def qmul (a b : Nat × Nat) : Nat × Nat := (a.1 * b.1, a.2 * b.2)
def qdiv (a b : Nat × Nat) : Nat × Nat := (a.1 * b.2, a.2 * b.1)
def qpow (a : Nat × Nat) (k : Nat) : Nat × Nat := (a.1 ^ k, a.2 ^ k)
def qlt (a b : Nat × Nat) : Bool := Nat.blt (a.1 * b.2) (b.1 * a.2)
def qnat (n : Nat) : Nat × Nat := (n, 1)
def one : Nat × Nat := (1, 1)

-- Haar normalisation: E[x^10] on S^3 by the recurrence (2j-1)/(2j+2), j = 1..5.
theorem haar_tenth : (1 * 3 * 5 * 7 * 9) * 512 = 21 * (4 * 6 * 8 * 10 * 12) := by decide
theorem haar_second : 1 * 4 = 1 * (2 * 1 + 2 : Nat) := by decide

-- Row-2118 walk masses at x = 87/500 (formulas cited from row 2118).
def xw : Nat × Nat := (87, 500)
def dw : Nat × Nat := qsub one (qmul (qnat 25) (qpow xw 2))
def Sw : Nat × Nat := qmul (qnat 2) (qadd (qadd (qmul (qnat 4) (qpow xw 4)) (qmul (qnat 170) (qpow xw 6)))
  (qadd (qmul (qnat 1430) (qpow xw 8)) (qdiv (qmul (qnat 73630) (qpow xw 10)) dw)))
def Zs : Nat × Nat := qadd (qadd (qmul (qnat 48) (qpow xw 6)) (qmul (qnat 8) (qpow xw 8)))
  (qadd (qmul (qnat 2000) (qpow xw 10)) (qdiv (qmul (qnat 324000) (qpow xw 12)) dw))
def Zu : Nat × Nat := qadd (qadd (qmul (qnat 48) (qpow xw 6)) (qmul (qnat 16) (qpow xw 8)))
  (qadd (qmul (qnat 24000) (qpow xw 10)) (qdiv (qmul (qnat 648000) (qpow xw 12)) dw))
def Hw : Nat × Nat := qadd (qmul (qnat 4) (qadd (qadd (qmul (qnat 4) (qpow xw 4)) (qmul (qnat 170) (qpow xw 6)))
  (qadd (qmul (qnat 1430) (qpow xw 8)) (qmul (qnat 73630) (qpow xw 10)))))
  (qdiv (qmul (qnat 648000) (qpow xw 12)) dw)
def Dw : Nat × Nat := qdiv (qmul Sw Hw) (qsub one (qmul (qnat 2) Sw))

theorem d_pos : qlt (qmul (qnat 25) (qpow xw 2)) one = true := by decide
theorem twoS_lt_one : qlt (qmul (qnat 2) Sw) one = true := by decide
theorem selected_mass : qlt (qadd Zs Dw) (43, 10000) = true := by decide
theorem unselected_mass : qlt (qadd Zu (qmul (qnat 2) Dw)) (77, 10000) = true := by decide

-- Bessel upper bound for r_1 at beta = 13/20, tau = beta^2/4 = 169/1600.
def tau : Nat × Nat := (169, 1600)
def A1lo : Nat × Nat := qadd one (qdiv tau (qnat 2))
def A2up : Nat × Nat := qadd one (qdiv (qdiv tau (qnat 3)) (qsub one (qdiv tau (qnat 8))))
def r1up : Nat × Nat := qmul (13, 80) (qdiv A2up A1lo)
-- z = 2a + s + u + l with a = s = 43/10000, u = 77/10000, l = 101/1800.
def zc : Nat × Nat := qadd (qadd (qmul (qnat 3) (43, 10000)) (77, 10000)) (101, 1800)
theorem z_lt_one : qlt zc one = true := by decide
theorem final_comparison : qlt (qdiv r1up (qsub one zc)) xw = true := by decide
theorem y_le_x : 13 * 500 ≤ 87 * 80 := by decide

-- Necessary test of the row-1892 recursion with the exact one-face adjoint cap price 3 r_2:
-- q * exp(16 * 3 * s) > 231/1000, using lower bounds for t, r_2 and e^w >= sum_{k<=6} w^k/k!.
def expLo (w : Nat × Nat) : Nat × Nat :=
  qadd (qadd (qadd one w) (qadd (qdiv (qpow w 2) (qnat 2)) (qdiv (qpow w 3) (qnat 6))))
    (qadd (qadd (qdiv (qpow w 4) (qnat 24)) (qdiv (qpow w 5) (qnat 120))) (qdiv (qpow w 6) (qnat 720)))
def necTest (bn bd : Nat) : Bool :=
  let beta : Nat × Nat := (bn, bd)
  let ta : Nat × Nat := qdiv (qmul beta beta) (qnat 4)
  let a2lo : Nat × Nat := qadd one (qdiv ta (qnat 3))
  let a1up : Nat × Nat := qadd one (qdiv (qdiv ta (qnat 2)) (qsub one (qdiv ta (qnat 6))))
  let tlo : Nat × Nat := qmul (qdiv beta (qnat 4)) (qdiv a2lo a1up)
  let r2lo : Nat × Nat := qmul tlo (qdiv beta (qadd (qnat 6) (qdiv (qmul beta beta) (qnat 8))))
  let el : Nat × Nat := qadd one (101, 1800)
  qlt (231, 1000) (qmul (qmul tlo el) (expLo (qmul (qnat 48) (qmul r2lo el))))
theorem nec_fails_13_20 : necTest 13 20 = true := by decide
theorem nec_fails_13_25 : necTest 13 25 = true := by decide

#print axioms haar_tenth
#print axioms haar_second
#print axioms d_pos
#print axioms twoS_lt_one
#print axioms selected_mass
#print axioms unselected_mass
#print axioms z_lt_one
#print axioms final_comparison
#print axioms y_le_x
#print axioms nec_fails_13_20
#print axioms nec_fails_13_25
