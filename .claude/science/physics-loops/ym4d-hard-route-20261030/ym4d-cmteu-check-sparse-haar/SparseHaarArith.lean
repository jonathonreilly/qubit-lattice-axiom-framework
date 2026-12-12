-- Row 2347 check of row 2346: integer and counting facts only (core Lean 4, no Mathlib).
set_option maxRecDepth 200000
set_option maxHeartbeats 0
namespace SparseHaar

-- volume ratio of the two tori
theorem volume_ratio (n : Nat) : (2 * n) ^ 4 = 16 * n ^ 4 := by
  rw [Nat.mul_pow]

-- marks on the explicit example n = 8 b L: (8L)^4 small, 16 (8L)^4 = (16L)^4 large
theorem marks_small (b L : Nat) (hb : 0 < b) : (8 * b * L) / b = 8 * L := by
  have : 8 * b * L = b * (8 * L) := by
    rw [Nat.mul_comm 8 b, Nat.mul_assoc]
  rw [this, Nat.mul_div_cancel_left _ hb]

theorem marks_large (b L : Nat) (hb : 0 < b) : (2 * (8 * b * L)) / b = 16 * L := by
  have : 2 * (8 * b * L) = b * (16 * L) := by
    rw [Nat.mul_comm 8 b, Nat.mul_assoc, ← Nat.mul_assoc 2 b, Nat.mul_comm 2 b, Nat.mul_assoc,
      ← Nat.mul_assoc 2 8]
  rw [this, Nat.mul_div_cancel_left _ hb]

theorem marks_sixteen (L : Nat) : (16 * L) ^ 4 = 16 * (8 * L) ^ 4 := by
  rw [Nat.mul_pow, Nat.mul_pow]
  show 65536 * L ^ 4 = 16 * (4096 * L ^ 4)
  rw [← Nat.mul_assoc]

-- tile faces in (4): radius b/8 boxes crossing a face stay b/2 - (2 b/8 + 1) > 0 away from marks
theorem tile_margin (b : Nat) (h8 : 8 ∣ b) (hb : 8 ≤ b) : 2 * (b / 8) + 1 < b / 2 := by
  omega

-- box condition 2R+2 < n for R = b/8 at n >= b, and for R = n/16
theorem box_b (b n : Nat) (hb : 8 ≤ b) (hn : b ≤ n) : 2 * (b / 8) + 2 < n := by omega
theorem box_n16 (n : Nat) (hn : 16 ≤ n) : 2 * (n / 16) + 2 < n := by omega
-- (8)/(15): R_y = floor(s_y/2) with s_y <= n/2 and n >= 8
theorem box_split (n s : Nat) (hn : 8 ≤ n) (hs : s ≤ n / 2) : 2 * (s / 2) + 2 < n := by omega
theorem box_split_lt (s : Nat) (hs : 1 ≤ s) : s / 2 < s := by omega
-- (7): marks within n/8 of the centre, radius n/16 boxes, tile half-width n/2
theorem cluster_margin (n : Nat) (hn : 16 ≤ n) : n / 8 + 2 * (n / 16) + 1 < n / 2 := by omega

-- binomials, Catalan numbers
def choose : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => choose n k + choose n (k + 1)
def catalan (j : Nat) : Nat := choose (2 * j) j / (j + 1)

-- independent-vs-repeated test at eps = 1/2: 2^31 * int (1 + c/2)^16 dHaar, c semicircle,
-- E c^(2j) = Cat_j / 4^j; numerator sum_j C(16,2j) Cat_j 2^(31-4j)
def repeatedNum : Nat :=
  (List.range 8).foldl (fun s j => s + choose 16 (2 * j) * catalan j * 2 ^ (31 - 4 * j)) 0
    + choose 16 16 * catalan 8 * 2 ^ 0 / 2
theorem catalan_values :
    [catalan 0, catalan 1, catalan 2, catalan 3, catalan 4, catalan 5, catalan 6, catalan 7, catalan 8]
      = [1, 1, 2, 5, 14, 42, 132, 429, 1430] := by decide
theorem repeated_value : repeatedNum = 76404753291 := by decide
theorem repeated_gt_independent : 2 ^ 31 < repeatedNum := by decide

-- Lebesgue sum identity sum_i 1/(i!(d-i)!) = 2^d/d!, i.e. sum_i C(d,i) = 2^d, for d <= 24
def rowSum (d : Nat) : Nat := (List.range (d + 1)).foldl (fun s i => s + choose d i) 0
theorem row_sums : (List.range 25).all (fun d => rowSum d == 2 ^ d) = true := by decide

-- Moebius cancellation in (9): sum_k (-1)^k C(m,k) = 0 for 1 <= m <= 24
def altSum (m : Nat) : Int :=
  (List.range (m + 1)).foldl (fun s k => s + (if k % 2 = 0 then 1 else -1) * (choose m k : Int)) 0
theorem alt_sums : (List.range 24).all (fun m => altSum (m + 1) == 0) = true := by decide

end SparseHaar

#print axioms SparseHaar.volume_ratio
#print axioms SparseHaar.marks_small
#print axioms SparseHaar.marks_large
#print axioms SparseHaar.marks_sixteen
#print axioms SparseHaar.tile_margin
#print axioms SparseHaar.box_b
#print axioms SparseHaar.box_n16
#print axioms SparseHaar.box_split
#print axioms SparseHaar.box_split_lt
#print axioms SparseHaar.cluster_margin
#print axioms SparseHaar.catalan_values
#print axioms SparseHaar.repeated_value
#print axioms SparseHaar.repeated_gt_independent
#print axioms SparseHaar.row_sums
#print axioms SparseHaar.alt_sums
