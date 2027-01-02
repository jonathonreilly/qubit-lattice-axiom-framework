/-! Row 2279: finite facts used by the neutral-phase argument.
Characters of the flip group (Z/2)^3, encoded by 3-bit numbers 0..7.
chi e z = (-1)^(e . z). Core Lean only; plain decide. -/

def bit (n i : Nat) : Nat := (n / 2 ^ i) % 2
def dot (e z : Nat) : Nat := bit e 0 * bit z 0 + bit e 1 * bit z 1 + bit e 2 * bit z 2
def chi (e z : Nat) : Int := if dot e z % 2 = 0 then 1 else -1
def r8 : List Nat := [0, 1, 2, 3, 4, 5, 6, 7]
def total (l : List Int) : Int := l.foldl (· + ·) 0

/-- Orthogonality in z: sum_z chi_e(z) = 8 [e = 0]. This is P_e P_0 = 0 for e ≠ 0
and Tr P_0 (.) = (1/8) sum_z Tr C_z (.). -/
theorem orth_z : r8.all (fun e => total (r8.map (chi e)) == (if e = 0 then 8 else 0)) = true := by
  decide

/-- Completeness in e: sum_e chi_e(z) = 8 [z = 0]. This is sum_e P_e = 1 and
sum_e Z_e = Z^0 = Z. -/
theorem orth_e : r8.all (fun z => total (r8.map (fun e => chi e z)) == (if z = 0 then 8 else 0)) = true := by
  decide

/-- chi_e is a character: chi_e(z xor w) = chi_e(z) chi_e(w). With orth_z this makes
P_e = (1/8) sum_z chi_e(z) C_z a family of orthogonal projections. -/
theorem mult : r8.all (fun e => r8.all (fun z => r8.all (fun w =>
    chi e (z ^^^ w) == chi e z * chi e w))) = true := by
  decide

/-- Values are +-1, so Z_e = (1/8) sum_z chi_e(z) Z^z <= (1/8) sum_z Z^z = Z_0 once Z^z >= 0.
Integer form: for nonnegative twisted weights given as a list, 8 Z_e <= 8 Z_0. Checked
on the sign pattern: chi_e(z) <= 1 = chi_0(z). -/
theorem dominated : r8.all (fun e => r8.all (fun z => decide (chi e z ≤ chi 0 z))) = true := by
  decide

#print axioms orth_z
#print axioms orth_e
#print axioms mult
#print axioms dominated
