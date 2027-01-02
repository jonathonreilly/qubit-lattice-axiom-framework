/-
Check 2531, file 2 of 2.  The finite bookkeeping that sections 3 and 5 of
LANE/library/plan-2524-U-astra63.md (row 2530) use: the species table, the
lists of low words, and the exponent sums.

WHAT THE KERNEL CHECKS HERE.  Statements about a four-letter alphabet with a
dimension and a ghost number per letter, and linear integer identities.
Nothing about kernels, limits or integrals is decided in this file.

Letters: 0 = A, 1 = c, 2 = K, 3 = c*.
Dimensions 1, 1, 2, 2.  Ghost numbers 0, 1, -1, -2 (stored shifted by +2).
A word is a nondecreasing list of letters (a multiset of slots).
-/
set_option maxRecDepth 100000

namespace W2531

def dim : Nat → Nat
  | 0 => 1
  | 1 => 1
  | _ => 2
/-- Ghost number plus two. -/
def gh2 : Nat → Nat
  | 0 => 2
  | 1 => 3
  | 2 => 1
  | _ => 0
def wdim (w : List Nat) : Nat := w.foldl (fun s a => s + dim a) 0
def wgh2 (w : List Nat) : Nat := w.foldl (fun s a => s + gh2 a) 0
/-- `hasGh g w`: the word w has ghost number g (for g >= 0).  Each letter stores its
ghost number plus two, so the test is  wgh2 w = 2 * rank + g. -/
def hasGh (gplus : Nat) (w : List Nat) : Bool := Nat.beq (wgh2 w) (2 * w.length + gplus)

def letters : List Nat := [0, 1, 2, 3]
/-- All nondecreasing words of rank 2, 3, 4. -/
def words2 : List (List Nat) :=
  letters.flatMap fun a => (letters.filter fun b => Nat.ble a b).map fun b => [a, b]
def words3 : List (List Nat) :=
  letters.flatMap fun a => (words2.filter fun w => Nat.ble a (w.headD 0)).map fun w => a :: w
def words4 : List (List Nat) :=
  letters.flatMap fun a => (words3.filter fun w => Nat.ble a (w.headD 0)).map fun w => a :: w

/-- Counts: 10, 20 and 35 multisets of size 2, 3, 4 on four letters. -/
theorem word_counts : words2.length = 10 ∧ words3.length = 20 ∧ words4.length = 35 := by decide
#print axioms word_counts

/-- Every word of rank k has dimension at least k.  (Checked for ranks 2 to 4;
for higher rank the dimension exceeds 3 because each letter has dimension >= 1.) -/
theorem dim_ge_rank :
    (words2.all fun w => Nat.ble 2 (wdim w)) = true ∧
    (words3.all fun w => Nat.ble 3 (wdim w)) = true ∧
    (words4.all fun w => Nat.ble 4 (wdim w)) = true := by decide
#print axioms dim_ge_rank

/-- Ghost number zero, rank at least two, dimension at most three:
exactly AA (dimension 2), cK (dimension 3) and AAA (dimension 3). -/
theorem low_ghost_zero :
    (words2.filter fun w => hasGh 0 w && Nat.ble (wdim w) 3) = [[0, 0], [1, 2]] ∧
    (words3.filter fun w => hasGh 0 w && Nat.ble (wdim w) 3) = [[0, 0, 0]] ∧
    (words4.filter fun w => hasGh 0 w && Nat.ble (wdim w) 3) = [] := by decide
#print axioms low_ghost_zero

/-- Ghost number zero and dimension exactly two (rank at least two): only AA. -/
theorem dimension_two :
    (words2.filter fun w => hasGh 0 w && Nat.beq (wdim w) 2) = [[0, 0]] ∧
    (words3.filter fun w => hasGh 0 w && Nat.beq (wdim w) 2) = [] := by decide
#print axioms dimension_two

/-- Ghost number one, rank at least two, dimension at most three:
exactly Ac (dimension 2) and AAc (dimension 3).  These are the words on which
the identity D F = 0 is read against the three low outputs. -/
theorem reading_words :
    (words2.filter fun w => hasGh 1 w && Nat.ble (wdim w) 3) = [[0, 1]] ∧
    (words3.filter fun w => hasGh 1 w && Nat.ble (wdim w) 3) = [[0, 0, 1]] ∧
    (words4.filter fun w => hasGh 1 w && Nat.ble (wdim w) 3) = [] := by decide
#print axioms reading_words

/-- The four pairs.  J pairs AA and cK: ghost number 0, dimensions 2 and 3.
Δ pairs AK and cc*: ghost number -1 (shifted sum 3 = 4 - 1), dimension 3. -/
theorem pair_table :
    wgh2 [0, 0] = 4 ∧ wdim [0, 0] = 2 ∧ wgh2 [1, 2] = 4 ∧ wdim [1, 2] = 3 ∧
    wgh2 [0, 2] = 3 ∧ wdim [0, 2] = 3 ∧ wgh2 [1, 3] = 3 ∧ wdim [1, 3] = 3 := by decide
#print axioms pair_table

/-- The Δ close read on (A, c) uses the kernel on (A, c, A, K) and on (A, c, c, c*):
both have ghost number zero, rank four and dimension five. -/
theorem close_words :
    hasGh 0 [0, 0, 1, 2] = true ∧ wdim [0, 0, 1, 2] = 5 ∧
    hasGh 0 [0, 1, 1, 3] = true ∧ wdim [0, 1, 1, 3] = 5 := by decide
#print axioms close_words

/-- Q replaces A by c, K by A, c* by K.  Each step raises the ghost number by one,
and the momentum degree of its coefficient is dim(source) + 1 - dim(target): 1, 2, 1. -/
theorem charge_table :
    gh2 1 = gh2 0 + 1 ∧ gh2 0 = gh2 2 + 1 ∧ gh2 2 = gh2 3 + 1 ∧
    dim 0 + 1 - dim 1 = 1 ∧ dim 2 + 1 - dim 0 = 2 ∧ dim 3 + 1 - dim 2 = 1 := by decide
#print axioms charge_table

/-- Exponent sums.  d, a, b: word dimensions.  i, j: endpoint dimensions of the pair.
First pass (saving 3): a J close and a J bridge give d - 3.
Second pass (saving 4): they give d - 4.
A Δ pair has i + j = 3 and a multiplier of degree zero: close and bridge lose one more. -/
theorem exponent_sums (d a b i j : Int) :
    (d + i + j - 3) + (4 - i - j) - 4 = d - 3 ∧
    (a + i - 4) + (b + j - 3) + (4 - i - j) = a + b - 3 ∧
    (d + i + j - 4) + (4 - i - j) - 4 = d - 4 ∧
    (a + i - 4) + (b + j - 4) + (4 - i - j) = a + b - 4 ∧
    (i + j = 3 → (d + i + j - 3) - 4 = d - 4 ∧ (a + i - 4) + (b + j - 3) = a + b - 4) ∧
    (i + j = 3 → (d + i + j - 4) - 4 = d - 5 ∧ (a + i - 4) + (b + j - 4) = a + b - 5) := by
  omega
#print axioms exponent_sums

/-- At d = 2 the two Δ terms of the first pass have exponent -2, one below the
exponent -1 of the term i q F(A(0), A(q)) with F of exponent 0. -/
theorem ward_at_two (a b i j : Int) (hab : a + b = 2) (hij : i + j = 3) :
    ((2 : Int) + 3 - 3) - 4 = -2 ∧ (a + i - 4) + (b + j - 3) = -2 := by
  omega
#print axioms ward_at_two

/-- Taylor cut of the second pass.  For d < 4 and |alpha| <= 3 - d the differentiated
force has exponent d - 4 + |alpha| <= -1; at |alpha| = 4 - d it is 0. -/
theorem taylor_cut (d k : Int) : k ≤ 3 - d → d - 4 + k ≤ -1 := by omega
#print axioms taylor_cut

/-- The splits of order three into a bulk order nB >= 1 and a marked order nF >= 0. -/
theorem splits_at_three :
    ((List.range 4).flatMap fun nB => ((List.range 4).filter fun nF =>
        Nat.ble 1 nB && Nat.beq (nB + nF) 3).map fun nF => (nB, nF)) = [(1, 2), (2, 1), (3, 0)] := by
  decide
#print axioms splits_at_three

/-- Slot parity.  A connected bulk kernel with n1 vertices of order one (three slots),
n2 of order two (four slots) and E lines has rank 3 n1 + 4 n2 - 2 E.  Its parity is the
parity of the order n1 + 2 n2.  So a rank-two bulk kernel has even order. -/
theorem slot_parity (n1 n2 E r : Nat) (h : r + 2 * E = 3 * n1 + 4 * n2) :
    r % 2 = (n1 + 2 * n2) % 2 := by omega
#print axioms slot_parity

end W2531
