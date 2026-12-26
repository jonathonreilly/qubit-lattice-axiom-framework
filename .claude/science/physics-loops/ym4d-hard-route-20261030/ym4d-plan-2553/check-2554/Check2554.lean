/- Check 0 of PLAN 2553.1: small exact facts behind the split geometry, (7)-(8), (10), (19)-(21), (24).
   Core Lean only. No sorry, no native_decide. Hand proofs of the analytic statements are not in this file. -/
namespace Check2554

/-- `l(n)=⌈n/2⌉+k` with `k=⌈√n⌉`, given by `(k-1)^2 < n ≤ k^2`. -/
theorem sqrt_ge_nine {n k : Nat} (hn : 64 < n) (hu : n ≤ k * k) : 9 ≤ k := by
  apply Nat.le_of_not_lt; intro hk
  have h8 : k ≤ 8 := by omega
  have : k * k ≤ 8 * 8 := Nat.mul_le_mul h8 h8
  omega

/-- contraction `l(n) ≤ 3n/4` and properness `l(n) < n` for every `n > 64`. -/
theorem len_contract {n k : Nat} (hn : 64 < n) (hl : (k - 1) * (k - 1) < n) (hu : n ≤ k * k) :
    4 * ((n + 1) / 2 + k) ≤ 3 * n ∧ (n + 1) / 2 + k < n := by
  have hk := sqrt_ge_nine hn hu
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  simp only [Nat.add_sub_cancel] at hl
  have hj : 8 * j ≤ j * j := Nat.mul_le_mul_right j (by omega)
  omega

/-- the guard between the private parts has at least `2k ≥ 2√n` cells for a proper parent. -/
theorem guard_width (n k : Nat) : 2 * k ≤ 2 * ((n + 1) / 2 + k) - n := by omega

/-- first split of a full circle of even length `m`: each seam has exactly `k` cells of overlap. -/
theorem seam_overlap {m k : Nat} (hm : m % 2 = 0) : (m + 1) / 2 + k - m / 2 = k := by omega

/-- the numerator of the split-direction bound used in (10): `2l-n ≤ 2k+1`. -/
theorem excess (n k : Nat) : 2 * ((n + 1) / 2 + k) - n ≤ 2 * k + 1 := by omega

/-- a side `t ≥ 2R` leaves at least `t/2` offsets containing a fixed arc of `R` cells: used in (11). -/
theorem cover_half {t R : Nat} (h : 2 * R ≤ t) (hR : 0 < R) : t ≤ 2 * (t - R + 1) := by omega

/-- last common length above `2R` lies below `4R`: used before (19). -/
theorem stop_length {n l R : Nat} (h1 : l < 2 * R) (h2 : n ≤ 2 * l) : n < 4 * R := by omega

/-- windows in (21) overlap: `2(n+1) ≤ 3n` for `n ≥ 2`. -/
theorem windows {n : Nat} (h : 2 ≤ n) : 2 * (n + 1) ≤ 3 * n := by omega

theorem degree_value : (2 * 64 + 3) ^ 4 = 294499921 := by decide

/-! exhaustive finite geometry on small circles -/
def inArc (m o l x : Nat) : Bool := decide ((x + m - o % m) % m < l)
def meets (m o l R : Nat) : Bool := (List.range R).any fun x => inArc m o l x
def childB (m n l o : Nat) : Nat := if n = m then (o + m / 2) % m else (o + n - l) % m
def both (m n l R : Nat) : Nat :=
  ((List.range m).filter fun o => meets m o l R && meets m (childB m n l o) l R).length
def covers (m n l o : Nat) : Bool :=
  (List.range m).all fun x => inArc m o n x == (inArc m o l x || inArc m (childB m n l o) l x)
def geomOK (m n l R : Nat) : Bool :=
  decide (both m n l R + n ≤ 2 * l + 2 * R) && (List.range m).all (covers m n l)
/-- all circles `m ≤ 10` (even), all parents `n ≤ m`, all children `n/2 ≤ l < n`, all supports `R ≤ l`. -/
theorem exceptional_offsets :
    ((List.range 11).all fun m => m % 2 != 0 || m < 4 ||
      (List.range (m + 1)).all fun n => n < 3 ||
        (List.range n).all fun l => decide (2 * l < n) ||
          (List.range (l + 1)).all fun R => R == 0 || geomOK m n l R) = true := by decide +kernel

/-- arcs of `w` cells conflict (share a cell or have neighbouring cells) only if the starts differ by at most `w`. -/
def conflict (m w x y : Nat) : Bool :=
  (List.range m).any fun c => inArc m x w c && (inArc m y w c || inArc m y w ((c + 1) % m) || inArc m y w ((c + m - 1) % m))
theorem conflict_starts :
    ((List.range 13).all fun m => m < 3 || (List.range 5).all fun w => w == 0 ||
      (List.range m).all fun y => !conflict m w 0 y || decide (y ≤ w) || decide (m - y ≤ w)) = true := by decide +kernel

/-! algebra, over the integers after clearing denominators (hence for all rationals) -/

/-- (7), a square-root-free route: with `v>0`, `0≤c≤v`, `S²≤v(S+2c)` one has `(v-c)² ≤ v(2v-S)`,
    i.e. (child sum)/v ≥ (1-r)². -/
theorem split_margin {v S c : Int} (hv : 0 < v) (hc : 0 ≤ c) (hcv : c ≤ v)
    (h : S * S ≤ v * (S + 2 * c)) : (v - c) * (v - c) ≤ v * (2 * v - S) := by
  apply Int.not_lt.mp; intro hlt
  have h1 : 0 < (v - c) * (v - c) - v * (2 * v - S) := by omega
  have hy : 0 ≤ c * (2 * v - c) := Int.mul_nonneg hc (by omega)
  have hvv : 0 < v * v := Int.mul_pos hv hv
  -- X = v² - v(2v-S) , Y = v² - (v-c)²; X > Y ≥ 0 and X(X+v²) ≤ 2c v³
  have hX : c * (2 * v - c) < v * S - v * v := by grind
  have hstep : (c * (2 * v - c)) * (c * (2 * v - c) + v * v) < (v * S - v * v) * (v * S - v * v + v * v) := by
    have a : (c * (2 * v - c)) * (c * (2 * v - c) + v * v) ≤ (v * S - v * v) * (c * (2 * v - c) + v * v) :=
      Int.mul_le_mul_of_nonneg_right (Int.le_of_lt hX) (by omega)
    have b : (v * S - v * v) * (c * (2 * v - c) + v * v) < (v * S - v * v) * (v * S - v * v + v * v) :=
      Int.mul_lt_mul_of_pos_left (by omega) (by omega)
    omega
  have hup : (v * S - v * v) * (v * S - v * v + v * v) ≤ v * v * (2 * c * v) := by
    have e1 : (v * S - v * v) * (v * S - v * v + v * v) = v * v * (S * S - v * S) := by grind
    rw [e1]
    apply Int.mul_le_mul_of_nonneg_left _ (Int.le_of_lt hvv)
    have : v * (S + 2 * c) = v * S + 2 * c * v := by grind
    omega
  have hlow : v * v * (2 * c * v) ≤ (c * (2 * v - c)) * (c * (2 * v - c) + v * v) := by
    have e2 : (c * (2 * v - c)) * (c * (2 * v - c) + v * v) - v * v * (2 * c * v) = (c * c) * ((v - c) * (3 * v - c)) := by grind
    have : 0 ≤ (c * c) * ((v - c) * (3 * v - c)) :=
      Int.mul_nonneg (Int.mul_nonneg hc hc) (Int.mul_nonneg (by omega) (by omega))
    omega
  omega

/-- the identity below (7) and the margin `c ≤ v - (child mean)` from `2c ≤ S`. -/
theorem split_identity (v S c zz : Int) (h : zz = v - 2 * S + (S + 2 * c)) : v = (2 * v - S) + 2 * c - zz := by omega
theorem margin {v S c w : Int} (h : 2 * c ≤ S) (hw : 2 * w = 2 * v - S) : c ≤ v - w := by omega

/-- (24) for two-point traces, weights absorbed in `K`: the alternating double sum is `4(Z·Σuv K - Σu K·Σv K)`. -/
theorem trace_identity (u0 u1 v0 v1 a b c d : Int) :
    2 * ((u0 - u1) * (v0 - v1) * (a * d - b * c)) + 2 * ((u1 - u0) * (v1 - v0) * (d * a - c * b)) =
    4 * ((a + b + c + d) * (u0 * v0 * a + u0 * v1 * b + u1 * v0 * c + u1 * v1 * d)
      - (u0 * (a + b) + u1 * (c + d)) * (v0 * (a + c) + v1 * (b + d))) := by grind

end Check2554

#print axioms Check2554.sqrt_ge_nine
#print axioms Check2554.len_contract
#print axioms Check2554.guard_width
#print axioms Check2554.seam_overlap
#print axioms Check2554.excess
#print axioms Check2554.cover_half
#print axioms Check2554.stop_length
#print axioms Check2554.windows
#print axioms Check2554.degree_value
#print axioms Check2554.exceptional_offsets
#print axioms Check2554.conflict_starts
#print axioms Check2554.split_margin
#print axioms Check2554.split_identity
#print axioms Check2554.margin
#print axioms Check2554.trace_identity
