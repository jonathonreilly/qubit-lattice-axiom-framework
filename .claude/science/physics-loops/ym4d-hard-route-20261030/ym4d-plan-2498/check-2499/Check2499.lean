/-
  Check2499.lean -- independent kernel derivation for FINISH row 2499,
  the check of PLAN = LANE/library/next-plan-astra63.md (row 2498).
  Checker: Claude Opus 5.5. Core Lean 4 only: no Mathlib, no imports.
  No native_decide, no sorry. `#print axioms` follows every theorem.
  Written without reusing ym4d-plan-2498/Arithmetic.lean: the counting step is
  stated with a concrete counting function, a general deficit delta = k/m and
  tolerance lambda = 1/d, and ends in the existence of a surviving low index.
  Rational inequalities are cleared to integer ones by hand; each comment
  states the clearing.
-/
namespace Check2499

/-! ## A. Counting step of PLAN lines 66-70 -/

/-- `cnt b k` is the number of indices `i < k` with `b i = true`. -/
def cnt (b : Nat → Bool) : Nat → Nat
  | 0 => 0
  | k + 1 => cnt b k + (if b k then 1 else 0)

theorem cnt_zero (b : Nat → Bool) : cnt b 0 = 0 := rfl
#print axioms cnt_zero

theorem cnt_succ (b : Nat → Bool) (k : Nat) :
    cnt b (k + 1) = cnt b k + (if b k then 1 else 0) := rfl
#print axioms cnt_succ

theorem cnt_step (b : Nat → Bool) (k : Nat) :
    cnt b k ≤ cnt b (k + 1) ∧ cnt b (k + 1) ≤ cnt b k + 1 := by
  rw [cnt_succ b k]
  split <;> omega
#print axioms cnt_step

theorem cnt_range (b : Nat → Bool) (k : Nat) :
    ∀ r, cnt b k ≤ cnt b (k + r) ∧ cnt b (k + r) ≤ cnt b k + r := by
  intro r
  induction r with
  | zero => simp
  | succ r ih =>
    have h := cnt_step b (k + r)
    rw [← Nat.add_assoc k r 1]
    omega
#print axioms cnt_range

/-- Amortized cover (PLAN line 70). Each discarded endpoint `j` has a witness
block `[j-r, j)`, `1 ≤ r ≤ j`, holding at least `(p/q) r` bad indices
(cleared: `p*r ≤ q*(#bad in the block)`). Then
`p * #(discarded endpoints in [0,n]) ≤ q * #(bad indices in [0,n))`. -/
theorem cover (bad dis : Nat → Bool) (p q : Nat)
    (hw : ∀ j, dis j = true →
      ∃ r, 1 ≤ r ∧ r ≤ j ∧ p * r ≤ q * (cnt bad j - cnt bad (j - r))) :
    ∀ n, p * cnt dis (n + 1) ≤ q * cnt bad n := by
  have key : ∀ N, ∀ n, n ≤ N → p * cnt dis (n + 1) ≤ q * cnt bad n := by
    intro N
    induction N with
    | zero =>
      intro n hn
      have h0 : n = 0 := by omega
      subst h0
      rw [cnt_succ dis 0, cnt_zero dis]
      cases hd0 : dis 0 with
      | false => simp
      | true =>
        obtain ⟨r, hr1, hr2, _⟩ := hw 0 hd0
        omega
    | succ N ih =>
      intro n hn
      rcases Nat.lt_or_ge n (N + 1) with hlt | hge
      · exact ih n (by omega)
      · have hn' : n = N + 1 := by omega
        subst hn'
        cases hdN : dis (N + 1) with
        | false =>
          have e : cnt dis (N + 1 + 1) = cnt dis (N + 1) := by
            rw [cnt_succ dis (N + 1), hdN]
            simp
          rw [e]
          have h1 := ih N (Nat.le_refl N)
          have h2 := (cnt_step bad N).1
          exact Nat.le_trans h1 (Nat.mul_le_mul (Nat.le_refl q) h2)
        | true =>
          obtain ⟨r, hr1, hr2, hr3⟩ := hw (N + 1) hdN
          have h1 := ih (N + 1 - r) (by omega)
          have hs := cnt_range dis (N + 1 - r + 1) r
          have e2 : N + 1 - r + 1 + r = N + 1 + 1 := by omega
          rw [e2] at hs
          have hm := cnt_range bad (N + 1 - r) r
          have e3 : N + 1 - r + r = N + 1 := by omega
          rw [e3] at hm
          have h4 : p * cnt dis (N + 1 + 1) ≤ p * cnt dis (N + 1 - r + 1) + p * r := by
            have h := Nat.mul_le_mul (Nat.le_refl p) hs.2
            rw [Nat.mul_add] at h
            exact h
          have h5 : q * cnt bad (N + 1 - r) + q * (cnt bad (N + 1) - cnt bad (N + 1 - r))
              = q * cnt bad (N + 1) := by
            rw [← Nat.mul_add, Nat.add_sub_of_le hm.1]
          omega
  intro n
  exact key n n (Nat.le_refl n)
#print axioms cover

/-- Density slack (PLAN lines 66-70) for a general deficit `delta = k/m` and
tolerance `lambda = 1/d`. Cleared hypotheses:
`b ≤ (1 - delta/2) J`  is  `2*(m*b) + k*J ≤ 2*(m*J)`;
`a < lambda*delta*J/4` is  `4*(m*(d*a)) < k*J`;
`e ≤ a/lambda`         is  `e ≤ d*a`.
(PLAN's own Lean lemma `densitySlack` is the case `delta = 1`.) -/
theorem slack (a b e d k m J : Nat) (hd : 1 ≤ d)
    (hB : 2 * (m * b) + k * J ≤ 2 * (m * J))
    (hA : 4 * (m * (d * a)) < k * J) (he : e ≤ d * a) :
    b + a + e < J := by
  have h1 : a ≤ d * a := by
    have h := Nat.mul_le_mul hd (Nat.le_refl a)
    rw [Nat.one_mul] at h
    exact h
  have h2 : m * a ≤ m * (d * a) := Nat.mul_le_mul (Nat.le_refl m) h1
  have h3 : m * e ≤ m * (d * a) := Nat.mul_le_mul (Nat.le_refl m) he
  rcases Nat.lt_or_ge (b + a + e) J with h | h
  · exact h
  · exfalso
    have h4 : m * J ≤ m * (b + a + e) := Nat.mul_le_mul (Nat.le_refl m) h
    rw [Nat.mul_add, Nat.mul_add] at h4
    omega
#print axioms slack

theorem step_cover3 (a b c : Bool) (h : a = true ∨ b = true ∨ c = true) :
    1 ≤ (if a then 1 else 0) + (if b then 1 else 0) + (if c then 1 else 0) := by
  revert h
  cases a <;> cases b <;> cases c <;> decide
#print axioms step_cover3

def andNot (x w : Nat → Bool) (j : Nat) : Bool := x j && !w j

theorem step_split (x w : Nat → Bool) (n : Nat) :
    (if x n then 1 else 0) ≤ (if andNot x w n then 1 else 0) + (if w n then 1 else 0) := by
  unfold andNot
  generalize x n = a
  generalize w n = c
  cases a <;> cases c <;> decide
#print axioms step_split

theorem cnt_cover3 (x y z : Nat → Bool) (h : ∀ j, x j = true ∨ y j = true ∨ z j = true) :
    ∀ n, n ≤ cnt x n + cnt y n + cnt z n := by
  intro n
  induction n with
  | zero => exact Nat.zero_le _
  | succ n ih =>
    have hs := step_cover3 (x n) (y n) (z n) (h n)
    rw [cnt_succ x n, cnt_succ y n, cnt_succ z n]
    omega
#print axioms cnt_cover3

theorem cnt_split (x w : Nat → Bool) :
    ∀ n, cnt x n ≤ cnt (andNot x w) n + cnt w n := by
  intro n
  induction n with
  | zero => rw [cnt_zero x]; exact Nat.zero_le _
  | succ n ih =>
    have hs := step_split x w n
    rw [cnt_succ x n, cnt_succ (andNot x w) n, cnt_succ w n]
    omega
#print axioms cnt_split

theorem cnt_exists (x : Nat → Bool) : ∀ n, 0 < cnt x n → ∃ j, j < n ∧ x j = true := by
  intro n
  induction n with
  | zero => intro h; rw [cnt_zero x] at h; exact absurd h (Nat.lt_irrefl 0)
  | succ n ih =>
    intro h
    rw [cnt_succ x n] at h
    cases hx : x n with
    | true => exact ⟨n, Nat.lt_succ_self n, hx⟩
    | false =>
      rw [hx] at h
      have h' : 0 < cnt x n := by simpa using h
      obtain ⟨j, hj, hxj⟩ := ih h'
      exact ⟨j, Nat.lt_succ_of_lt hj, hxj⟩
#print axioms cnt_exists

/-- PLAN lines 66-70 end to end: indices `j < J` are low, middle or bad; B gives
`#middle ≤ (1 - delta/2) J`, A gives `#bad < lambda*delta*J/4`; endpoints with a
witness block of density at least `lambda` are discarded. Then some low index
survives. -/
theorem survivor (low mid bad dis : Nat → Bool) (J d k m : Nat) (hd : 1 ≤ d)
    (hpart : ∀ j, low j = true ∨ mid j = true ∨ bad j = true)
    (hw : ∀ j, dis j = true →
      ∃ r, 1 ≤ r ∧ r ≤ j ∧ r ≤ d * (cnt bad j - cnt bad (j - r)))
    (hB : 2 * (m * cnt mid J) + k * J ≤ 2 * (m * J))
    (hA : 4 * (m * (d * cnt bad J)) < k * J) :
    ∃ j, j < J ∧ low j = true ∧ dis j = false := by
  have he : cnt dis J ≤ d * cnt bad J := by
    cases J with
    | zero => rw [cnt_zero dis]; exact Nat.zero_le _
    | succ J' =>
      have hw1 : ∀ j, dis j = true →
          ∃ r, 1 ≤ r ∧ r ≤ j ∧ 1 * r ≤ d * (cnt bad j - cnt bad (j - r)) := by
        intro j hj
        obtain ⟨r, h1, h2, h3⟩ := hw j hj
        exact ⟨r, h1, h2, by rw [Nat.one_mul]; exact h3⟩
      have h1 := cover bad dis 1 d hw1 J'
      rw [Nat.one_mul] at h1
      have h2 := (cnt_step bad J').1
      exact Nat.le_trans h1 (Nat.mul_le_mul (Nat.le_refl d) h2)
  have hsl := slack (cnt bad J) (cnt mid J) (cnt dis J) d k m J hd hB hA he
  have hc := cnt_cover3 low mid bad hpart J
  have hs := cnt_split low dis J
  have hpos : 0 < cnt (andNot low dis) J := by omega
  obtain ⟨j, hj, hk⟩ := cnt_exists (andNot low dis) J hpos
  have hk' : low j = true ∧ dis j = false := by
    unfold andNot at hk
    revert hk
    generalize low j = a
    generalize dis j = c
    cases a <;> cases c <;> decide
  exact ⟨j, hj, hk'.1, hk'.2⟩
#print axioms survivor

/-! ## B. Time factors and scalar tests (PLAN lines 53-64); `8*C = 16*P - P'` -/

theorem cube_double (B : Nat) : (2 * B) ^ 3 = 8 * B ^ 3 := by
  simp [Nat.mul_pow]
#print axioms cube_double

-- 0 ≤ G_2B ≤ G_B gives 0 ≤ P' ≤ 8 P; then P ≤ C ≤ 2 P.
theorem sandwich (P P' : Int) (h0 : 0 ≤ P') (h1 : P' ≤ 8 * P) :
    8 * P ≤ 16 * P - P' ∧ 16 * P - P' ≤ 16 * P := by omega
#print axioms sandwich

-- (1689) gives P' ≤ 4 P; then C ≥ (3/2) P.
theorem sandwich1689 (P P' : Int) (h : P' ≤ 4 * P) : 12 * P ≤ 16 * P - P' := by omega
#print axioms sandwich1689

-- constant P = c: 8C = 15c; P' = 4P (p_1 = c/t^2): 8C = 12P.
theorem scalarTests (c P : Int) : 16 * c - c = 15 * c ∧ 16 * P - 4 * P = 12 * P := by omega
#print axioms scalarTests

/-! ## C. Exponent bookkeeping in section 5, as beta-exponents, R = beta^(1/64)

Each line: rational claim, then the integer form after multiplying by the
stated positive denominator. -/

theorem boxExponents :
    -- R^4/beta ≤ R^(-1/2):        4/64 - 1 ≤ -1/128         (x128)
    (4 * 2 - 128 : Int) ≤ -1 ∧
    -- R^16/beta ≤ R^(-1/2):       16/64 - 1 ≤ -1/128        (x128)
    (16 * 2 - 128 : Int) ≤ -1 ∧
    -- lift x frame x faces:       8 + 8 + 4 = 20 ; likelihood 8 + 3 = 11 ≤ 12
    (8 + 8 + 4 : Nat) = 20 ∧ (8 + 3 : Nat) ≤ 12 ∧
    -- R^20/sqrt(beta) ≤ R^(-1/4): 20/64 - 1/2 ≤ -1/256      (x256)
    (20 * 4 - 128 : Int) ≤ -1 := by decide
#print axioms boxExponents

theorem momentExponents :
    -- Hoelder at theta = 1/3:     1/3 + (2/3)/4 = 1/2        (x12)
    (4 + 2 : Nat) = 6 ∧
    -- (R^(-1/4))^(1/3) = R^(-1/12) and R^(-1/12) = beta^(-1/768)
    (4 * 3 : Nat) = 12 ∧ (12 * 64 : Nat) = 768 ∧
    -- cubic remainder (R^8/sqrt beta)^3 = R^24 beta^(-3/2)
    (8 * 3 : Nat) = 24 ∧
    -- R^24 beta^(-3/2) ≤ beta^(-1-1/768): 24/64 - 3/2 ≤ -769/768   (x768)
    (24 * 12 - 1152 : Int) ≤ -769 ∧
    -- R^16 beta^(-3/2) ≤ beta^(-1-1/768): 16/64 - 3/2 ≤ -769/768   (x768)
    (16 * 12 - 1152 : Int) ≤ -769 ∧
    -- squared: 2(-769/768) ≤ -2 - 1/512                           (x1536)
    (2 * (-769) * 2 : Int) ≤ -3075 := by decide
#print axioms momentExponents

theorem observationExponents :
    -- sigma = 1/512, units 1/1024: (2 + sigma/2) + (-2 - sigma) = -sigma/2
    ((2048 + 1) + (-2048 - 2) : Int) = -1 ∧
    -- spatial and temporal sides cancel; factor 2 (A2) x 3 links per site
    ((3 : Int) - 3 = 0) ∧ (2 * 3 : Nat) = 6 ∧
    -- variance b^2/(k q^8), b ≤ y, k ≥ c D^3: 2 - (2 + sigma/2) = -sigma/2
    ((2048 : Int) - 2049 = -1) := by decide
#print axioms observationExponents

theorem cellConstants :
    -- neighbours of a cell in the 3^4 block, PAIR's u = 6400 delta
    (3 ^ 4 - 1 : Nat) = 80 ∧ (80 : Nat) ^ 2 = 6400 ∧
    -- faces at an edge in 4D: 2(4-1) = 6 = C(4,2); five other faces
    (2 * (4 - 1) : Nat) = 6 ∧ (4 * 3 / 2 : Nat) = 6 ∧ (6 - 1 : Nat) = 5 ∧
    -- flat comparison interval [1/(12 beta), 1/(6 beta)] is nonempty: 1/12 < 1/6
    (6 : Nat) < 12 ∧
    -- chessboard y-factor: (3/2) * 24 = 36
    (3 * 24 / 2 : Nat) = 36 := by decide
#print axioms cellConstants

-- kappa exponent of (4): h k/16 - 3(k+1) lambda/16 -> (3k - 3(k+1))/16 = -3/16
theorem kappaExponent (k : Int) : 3 * k - 3 * (k + 1) = -3 := by omega
#print axioms kappaExponent

/-! ## D. Chessboard head factor (gap-wpar-astra62.md (4)): with V = L^4,
h_L = 3 + 1/V, lambda_L = (L-2)^4/V and M = L - 2,
L^4 (h_L - 3 lambda_L) = 3 L^4 + 1 - 3 (L-2)^4 = 24 M^3 + 72 M^2 + 96 M + 49. -/

theorem chessPoly (M : Int) :
    3 * (M + 2) ^ 4 + 1 - 3 * M ^ 4 = 24 * M ^ 3 + 72 * M ^ 2 + 96 * M + 49 := by
  grind
#print axioms chessPoly

theorem chessPolyL (M : Int) :
    24 * (M + 2) ^ 3 - 72 * (M + 2) ^ 2 + 96 * (M + 2) - 47
      = 24 * M ^ 3 + 72 * M ^ 2 + 96 * M + 49 := by
  grind
#print axioms chessPolyL

-- 0 < L^4 (h_L - 3 lambda_L) ≤ 24 L^3, i.e. 0 < h_L - 3 lambda_L ≤ 24/L
theorem chessBound (M : Int) (hM : 0 ≤ M) :
    0 < 24 * M ^ 3 + 72 * M ^ 2 + 96 * M + 49 ∧
    24 * M ^ 3 + 72 * M ^ 2 + 96 * M + 49 ≤ 24 * (M + 2) ^ 3 := by
  have e : 24 * (M + 2) ^ 3 = 24 * M ^ 3 + 144 * M ^ 2 + 288 * M + 192 := by grind
  have p2 : 0 ≤ M ^ 2 := by
    have : M ^ 2 = M * M := by grind
    rw [this]; exact Int.mul_nonneg hM hM
  have p3 : 0 ≤ M ^ 3 := by
    have : M ^ 3 = M * M * M := by grind
    rw [this]; exact Int.mul_nonneg (Int.mul_nonneg hM hM) hM
  rw [e]
  omega
#print axioms chessBound

end Check2499
