/-! Row 2536, check 0.  Logic, counting and arithmetic behind section 10 and section 11 of check.md.
No theorem here states a fact about a field theory.  The premises of `package` and the entries of `table`
are proved or argued by hand in check.md; the kernel checks only what follows from them. -/
namespace Gates2536

/-! ### 1. The package -/

/-- up: entry and M force unbounded d.  close: H and unbounded d force a gap.  g1 g2 g3: the converses. -/
theorem package (gap entry M H unb : Prop)
    (up : entry → M → unb) (close : H → unb → gap)
    (g1 : gap → entry) (g2 : gap → M) (g3 : gap → H) :
    (entry ∧ M ∧ H) ↔ gap :=
  ⟨fun h => close h.2.2 (up h.1 h.2.1), fun g => ⟨g1 g, g2 g, g3 g⟩⟩
#print axioms package

/-- Rule 13(d), second clause, as r8:50 defines it: W is strictly weaker than O on the class X. -/
def StrictlyWeaker {X : Type} (W O : X → Prop) : Prop :=
  (∀ x, O x → W x) ∧ ∃ x, W x ∧ ¬ O x

/-- An equivalence on the class is never a strict weakening on that class. -/
theorem equivalentNotWeaker {X : Type} (W O : X → Prop) (h : ∀ x, W x ↔ O x) :
    ¬ StrictlyWeaker W O :=
  fun s => s.2.elim fun x hx => hx.2 ((h x).mp hx.1)
#print axioms equivalentNotWeaker

/-- Adverse direction: on one witness, bounded d, or an exact failure of entry, M or H, excludes its gap. -/
theorem adverse (gap entry M H unb : Prop)
    (g1 : gap → entry) (g2 : gap → M) (g3 : gap → H) (g4 : gap → unb) :
    (¬ unb → ¬ gap) ∧ (¬ entry → ¬ gap) ∧ (¬ M → ¬ gap) ∧ (¬ H → ¬ gap) :=
  ⟨fun n g => n (g4 g), fun n g => n (g1 g), fun n g => n (g2 g), fun n g => n (g3 g)⟩
#print axioms adverse

/-- One bad waiting time refutes nothing: the quantifier of M is existential in n. -/
theorem oneWaitRefutesNothing : ∃ P : Nat → Prop, ¬ P 3 ∧ ∃ n, P n :=
  ⟨fun n => n = 5, by decide, 5, rfl⟩
#print axioms oneWaitRefutesNothing

/-! ### 2. The table of positive spin-two data -/

structure Row where
  entry : Bool
  M : Bool
  H : Bool
  E : Bool      -- late dip, liminf Y = 0
  D : Bool
  R : Bool      -- the form of R when the trace channel vanishes: log mean of t^4 Z_X tends to 0
  gap : Bool
deriving DecidableEq

def flat    : Row := ⟨false, true,  true,  false, false, false, false⟩  -- ds
def gOnly   : Row := ⟨true,  false, true,  false, false, false, false⟩  -- g ds
def tail    : Row := ⟨true,  false, true,  true,  true,  true,  false⟩  -- min(s,1) ds
def thin    : Row := ⟨true,  true,  false, true,  true,  true,  false⟩  -- g exp(-1/s) ds
def ladder  : Row := ⟨true,  true,  false, false, false, false, false⟩  -- check.md, section 11, C1
def shifted : Row := ⟨true,  true,  true,  true,  true,  true,  true⟩   -- g 1_{s >= s0} ds
def table : List Row := [flat, gOnly, tail, thin, ladder, shifted]

/-- Every row respects the proved implications. -/
def lawful (r : Row) : Bool :=
  (!(r.entry && r.M && r.H) || r.gap) &&
  (!r.gap || (r.entry && r.M && r.H && r.E && r.D && r.R)) &&
  (!r.D || r.E) && (!r.E || r.entry)

theorem tableLawful : ∀ r ∈ table, lawful r = true := by decide
#print axioms tableLawful

/-- Each of entry, M, H is needed: dropping any one of the three leaves a gapless row. -/
theorem eachNeeded :
    (∃ r ∈ table, r.M && r.H && !r.gap) ∧ (∃ r ∈ table, r.entry && r.H && !r.gap) ∧
    (∃ r ∈ table, r.entry && r.M && !r.gap) := by decide
#print axioms eachNeeded

/-- M is not implied by entry, H, E, D and R together, and M with entry implies none of H, E, D, R. -/
theorem mIndependent :
    (∃ r ∈ table, r.entry && r.H && r.E && r.D && r.R && !r.M) ∧
    (∃ r ∈ table, r.entry && r.M && !r.H && !r.E && !r.D && !r.R) := by decide
#print axioms mIndependent

/-- H is not implied by entry, M, E, D and R together, and H implies none of entry, E, D, R. -/
theorem hIndependent :
    (∃ r ∈ table, r.entry && r.M && r.E && r.D && r.R && !r.H) ∧
    (∃ r ∈ table, r.H && !r.entry && !r.E && !r.D && !r.R) := by decide
#print axioms hIndependent

/-- Entry is strictly weaker than the late dip E on this table. -/
theorem entryWeakerThanDip :
    (∀ r ∈ table, r.E = true → r.entry = true) ∧ ∃ r ∈ table, r.entry && !r.E := by decide
#print axioms entryWeakerThanDip

/-! ### 3. Rule 13(c), counts -/

/-- Two rounds without a proved in-band lemma end the line (rule 13(c), as written). -/
def ended (rounds : Nat) (bandLemma : Bool) : Bool := decide (2 ≤ rounds) && !bandLemma
def mayRun (rounds : Nat) (bandLemma : Bool) : Bool := !ended rounds bandLemma

/-- Rounds on file when check 0 is written; none of these lines has an in-band lemma. -/
def onFile : List (String × Nat) := [("J", 1), ("H", 0), ("M", 0), ("D", 1), ("B", 1), ("I", 2), ("R", 2)]
def rounds (s : String) : Nat := ((onFile.find? fun p => p.1 == s).map (·.2)).getD 0

/-- J, H, M may each start, counted alone; I and R may not; J is used up by its run. -/
theorem alone :
    mayRun (rounds "J") false = true ∧ mayRun (rounds "H") false = true ∧
    mayRun (rounds "M") false = true ∧ mayRun (rounds "I") false = false ∧
    mayRun (rounds "R") false = false ∧ mayRun (rounds "J" + 1) false = false := by decide
#print axioms alone

/-- M keeps its one round if it is merged with any one of H (after its run), D or B. -/
theorem mWithOne :
    mayRun (rounds "M" + (rounds "H" + 1)) false = true ∧
    mayRun (rounds "M" + rounds "D") false = true ∧
    mayRun (rounds "M" + rounds "B") false = true := by decide
#print axioms mWithOne

/-- M loses its round only if two older lines are merged with it at once. -/
theorem mWithTwo :
    mayRun (rounds "M" + rounds "D" + rounds "B") false = false ∧
    mayRun (rounds "M" + (rounds "H" + 1) + rounds "D") false = false ∧
    mayRun (rounds "M" + (rounds "H" + 1) + rounds "B") false = false := by decide
#print axioms mWithTwo

/-! ### 4. Rule 13(g), repair -/

inductive Kill where
  | K1 | K2 | K3 | K4afterK2 | K4afterK3 | K4open
deriving DecidableEq

def eligible : Kill → Bool
  | .K2 | .K3 | .K4afterK2 | .K4afterK3 => true
  | _ => false

/-- P needs a checked eligible kill, a named change, a surviving estimate and a consumer. -/
def earnsP (k : Option Kill) (change surviving consumer : Bool) : Bool :=
  ((k.map eligible).getD false) && change && surviving && consumer

/-- An open estimate with no kill, or a two-round end at an open estimate, earns no repair. -/
theorem openEarnsNoP : ∀ a b c : Bool,
    earnsP none a b c = false ∧ earnsP (some .K4open) a b c = false ∧ earnsP (some .K1) a b c = false := by
  decide
#print axioms openEarnsNoP

/-- A line closes only by K1 or by a failed repair. -/
def closes (k : Kill) (repairFailed : Bool) : Bool := (k == .K1) || (eligible k && repairFailed)
theorem k4LeavesOpen : closes .K4open false = false ∧ closes .K4afterK3 false = false ∧
    closes .K3 true = true ∧ closes .K1 false = true := by decide
#print axioms k4LeavesOpen

/-! ### 5. PLAN rule 7, read literally -/

structure Event where
  topModelCrux : Bool
  plannedReturn : Bool
  decided : Bool     -- a decision about it is on record

def stops (e : Event) : Bool := e.topModelCrux && !e.plannedReturn && !e.decided
def rows2534 (decided : Bool) : Event := ⟨true, false, decided⟩
theorem interrupt : stops (rows2534 false) = true ∧ stops (rows2534 true) = false := by decide
#print axioms interrupt

/-! ### 6. Arithmetic for the example C1 of section 11 -/

/-- Exponent of 2 in n!, by Legendre's recursion; it is the sum of the first n ruler values. -/
def v : Nat → Nat
  | 0 => 0
  | n + 1 => (n + 1) / 2 + v ((n + 1) / 2)
decreasing_by omega

theorem v_le (n : Nat) : v n ≤ n := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    cases n with
    | zero => simp [v]
    | succ m =>
      have h : (m + 1) / 2 < m + 1 := by omega
      have := ih _ h
      rw [v]
      omega
#print axioms v_le

/-- Number of ones in the binary expansion. -/
def ones : Nat → Nat
  | 0 => 0
  | n + 1 => (n + 1) % 2 + ones ((n + 1) / 2)
decreasing_by omega

/-- Legendre: exponent of 2 in n! plus number of binary ones equals n. -/
theorem legendre (n : Nat) : v n + ones n = n := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    cases n with
    | zero => simp [v, ones]
    | succ m =>
      have h : (m + 1) / 2 < m + 1 := by omega
      have := ih _ h
      rw [v, ones]
      omega
#print axioms legendre

theorem ones_le (k : Nat) : ∀ n, n < 2 ^ k → ones n ≤ k := by
  induction k with
  | zero => intro n h; have : n = 0 := by simpa using h
            subst this; simp [ones]
  | succ k ih =>
    intro n h
    cases n with
    | zero => simp [ones]
    | succ m =>
      have h2 : (m + 1) / 2 < 2 ^ k := by
        have : 2 ^ (k + 1) = 2 * 2 ^ k := by rw [Nat.pow_succ, Nat.mul_comm]
        omega
      have := ih _ h2
      rw [ones]
      omega
#print axioms ones_le

/-- Number of factors 2 of n, with fuel. -/
def ruler : Nat → Nat → Nat
  | 0, _ => 0
  | f + 1, n => if n % 2 = 0 ∧ n ≠ 0 then 1 + ruler f (n / 2) else 0
def rulerSum (n : Nat) : Nat := ((List.range n).map fun i => ruler 12 (i + 1)).sum
/-- The recursion is the ruler sum, checked for n < 300. -/
theorem rulerSumIsV : ∀ n, n < 300 → rulerSum n = v n := by decide +kernel
#print axioms rulerSumIsV

/-- 2718/1000 < e < 27183/10000 is used by hand.
growth : 14^4 * 2^32 > e^28, so Y grows on average.
finite : 8^4 * 28^2 * 2^16 < e^28, so the density is finite at zero.
start  : e^7 > 2^10, so the first peak is an entry. -/
theorem ladderArithmetic :
    14 ^ 4 * 2 ^ 32 * 10000 ^ 28 > 27183 ^ 28 ∧
    8 ^ 4 * 28 ^ 2 * 2 ^ 16 * 1000 ^ 28 < 2718 ^ 28 ∧
    2 ^ 10 * 1000 ^ 7 < 2718 ^ 7 := by decide +kernel
#print axioms ladderArithmetic

end Gates2536
