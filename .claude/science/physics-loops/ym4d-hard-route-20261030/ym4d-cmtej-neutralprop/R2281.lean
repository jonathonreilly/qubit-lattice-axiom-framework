/-
Row 2281 (cmtej-neutralprop). Finite facts only; core Lean 4.36.0, plain `decide`.
A twist n in F_2^6 is a 6-bit mask: bit 0 = plane 12, 1 = 13, 2 = 14, 3 = 23, 4 = 24, 5 = 34.
K-masks of the planes containing axis mu: mu=1 -> 7, mu=2 -> 25, mu=3 -> 42, mu=4 -> 52.
-/
namespace R2281

def bit (n i : Nat) : Nat := (n >>> i) &&& 1
def pf (n : Nat) : Nat := (bit n 0 * bit n 5 + bit n 1 * bit n 4 + bit n 2 * bit n 3) % 2
def pc (x : Nat) : Nat := bit x 0 + bit x 1 + bit x 2 + bit x 3 + bit x 4 + bit x 5
def subsetsOf (mask : Nat) : List Nat := (List.range 64).filter (fun x => (x &&& mask) == x)
/-- complementary plane: 12 <-> 34, 13 <-> 24, 14 <-> 23 -/
def dual (m : Nat) : Nat :=
  (bit m 0 <<< 5) ||| (bit m 5 <<< 0) ||| (bit m 1 <<< 4) ||| (bit m 4 <<< 1) |||
  (bit m 2 <<< 3) ||| (bit m 3 <<< 2)
def frames : List Nat := [7, 25, 42, 52]

/-- sign exponent of (-1)^{e.k + Pf(k+m)} -/
def oddK (e k m : Nat) : Bool := (pc (e &&& k) + pf (k ||| m)) % 2 == 1
def evenCnt (K e m : Nat) : Nat := (subsetsOf K).countP (fun k => !(oddK e k m))
def oddCnt (K e m : Nat) : Nat := (subsetsOf K).countP (fun k => oddK e k m)

/-- Pfaffian ensemble: in every frame and every magnetic part m, the eight-fold Fourier
coefficient 8 q(mu,m,e) = evenCnt - oddCnt is 8 for e = dual m and 0 otherwise. -/
theorem kappa_unit :
    frames.all (fun K => (subsetsOf (63 - K)).all (fun m => (subsetsOf K).all (fun e =>
      if e == dual m then evenCnt K e m == 8 && oddCnt K e m == 0
      else evenCnt K e m == 4 && oddCnt K e m == 4))) = true := by decide

/-- neutral weight (1/8) 1_{K_4}: counts of k in K_mu with k|m inside K_4, by sign -/
def nEven (K e m : Nat) : Nat :=
  (subsetsOf K).countP (fun k => ((k ||| m) &&& 52) == (k ||| m) && pc (e &&& k) % 2 == 0)
def nOdd (K e m : Nat) : Nat :=
  (subsetsOf K).countP (fun k => ((k ||| m) &&& 52) == (k ||| m) && pc (e &&& k) % 2 == 1)

/-- In frames 1-3 the neutral ensemble has eight-fold coefficients in {0, 2}
(so coefficients 0 and 1/4, not integers), and the value 2 occurs. -/
theorem neutral_quarter :
    [7, 25, 42].all (fun K => (subsetsOf (63 - K)).all (fun m => (subsetsOf K).all (fun e =>
      (nEven K e m == 2 && nOdd K e m == 0) || (nEven K e m == 1 && nOdd K e m == 1) ||
      (nEven K e m == 0 && nOdd K e m == 0)))) = true := by decide

theorem neutral_quarter_occurs :
    [7, 25, 42].all (fun K => (subsetsOf (63 - K)).any (fun m => (subsetsOf K).any (fun e =>
      nEven K e m == 2 && nOdd K e m == 0))) = true := by decide

theorem pf_counts :
    (List.range 64).countP (fun n => pf n == 0) = 36 ∧
    (List.range 64).countP (fun n => pf n == 1) = 28 := by decide

theorem union_K :
    (List.range 64).countP (fun n => frames.any (fun K => (n &&& K) == n)) = 23 := by decide

/-- 2^36 (7/10)^64 / 1050 <= 511 * 3/20, denominators cleared -/
theorem phi512_six : 2 ^ 36 * 7 ^ 64 * 20 ≤ 511 * 3 * 1050 * 10 ^ 64 := by decide
/-- 20/17 < 3/2 -/
theorem e_bound : 20 * 2 < 3 * 17 := by decide
/-- 5041 / 2^18 < 1/52 and 2^-18 < 1/5041 -/
theorem q_bound : 5041 * 52 < 2 ^ 18 ∧ 5041 < 2 ^ 18 := by decide

end R2281

#print axioms R2281.kappa_unit
#print axioms R2281.neutral_quarter
#print axioms R2281.neutral_quarter_occurs
#print axioms R2281.pf_counts
#print axioms R2281.union_K
#print axioms R2281.phi512_six
#print axioms R2281.e_bound
#print axioms R2281.q_bound
