import Init

/-!
Standalone `import Init` Lean 4 certificate and discrete skeleton theorems for
`library/gap-step1-carbon.md` (Carbon3 STEP-1 attack).

Conventions follow `lean/strongedge/StripEdge438.lean` and `lean/step1/GlueFixtures.lean`:
- Only `import Init` (no Mathlib, no `native_decide`, no `sorry`, no classical axioms).
- Unreduced signed rational pairs `F` guard positivity of both denominators on every comparison.
- Positive natural differences are accompanied by addition identities so truncated `Nat`
  subtraction cannot pass a check.
- Note: `lean` is not installed in the sandboxed worker container; every arithmetic expression
  below is mirrored bit-for-bit and executed in `carbon3/verify_step4_lean_mirror.py`, ready
  for `lean Step1Foundations.lean` kernel verification on the Mac mini.
-/

namespace Carbon3.Step1Foundations

set_option Elab.async false
set_option maxRecDepth 4096
set_option maxHeartbeats 0
set_option exponentiation.threshold 1024

/-- Unreduced signed fractions. Every comparison checks both denominator signs. -/
structure F where
  num : Int
  den : Int

def frac (a b : Nat) : F := ⟨Int.ofNat a, Int.ofNat b⟩
instance (n : Nat) : OfNat F n := ⟨frac n 1⟩
instance : Add F := ⟨fun a b => ⟨a.num * b.den + b.num * a.den, a.den * b.den⟩⟩
instance : Sub F := ⟨fun a b => ⟨a.num * b.den - b.num * a.den, a.den * b.den⟩⟩
instance : Mul F := ⟨fun a b => ⟨a.num * b.num, a.den * b.den⟩⟩
instance : Div F := ⟨fun a b => ⟨a.num * b.den, a.den * b.num⟩⟩

abbrev below (a b : F) : Prop :=
  0 < a.den ∧ 0 < b.den ∧ a.num * b.den < b.num * a.den
abbrev atMost (a b : F) : Prop :=
  0 < a.den ∧ 0 < b.den ∧ a.num * b.den ≤ b.num * a.den
abbrev same (a b : F) : Prop :=
  0 < a.den ∧ 0 < b.den ∧ a.num * b.den = b.num * a.den

/-! ## Section 1: Exact Based-Ghost Sum on `(Z/2Z)^4 \ {0}` (`Theorem 3.1`) -/

def ghostWeight (i : Nat) : Nat :=
  (i % 2) + ((i / 2) % 2) + ((i / 4) % 2) + ((i / 8) % 2)

def ghostTerm (i : Nat) : F :=
  let w := ghostWeight i
  frac 1 (16 * (4 * w) * (4 * w))

def sumGhost : Nat → F
  | 0 => 0
  | k + 1 => sumGhost k + ghostTerm (k + 1)

abbrev GhostChecks : Prop :=
  same (sumGhost 15) (frac 865 36864) ∧
  same (3 * sumGhost 15) (frac 2595 36864) ∧
  same (3 * sumGhost 15) (frac 865 12288) ∧
  (12 = 3 + 9) ∧ (9 + 2 = 11) ∧
  same (frac 3 2 * frac 11 12) (frac 11 8)

theorem ghost_checked : GhostChecks := by decide +kernel

/-! ## Section 2: All-`d` Wilson Five-Diagram `O(a^-2 T^2)` Cancellation (`Theorem 3.2`)

For every dimension `d = m + 1` (`m : Nat`), the five-diagram coefficients of `I_0`
(`-3 d(d-1) + (3 d^2 - 3d/2) - 3d/2 = 0`, cleared by 2) and of `1`
(`(7/4)(d-1) - d/4 - 3d/2 + 3/2 + 3/4 - 1/2 = 0`, cleared by 4) cancel identically. -/

theorem five_diag_I0_cancel (m : Nat) :
    6 * (m + 1) * (m + 1) = 6 * (m + 1) * m + 3 * (m + 1) + 3 * (m + 1) := by
  have hlin : 6 * (m + 1) = 3 * (m + 1) + 3 * (m + 1) := by omega
  calc
    6 * (m + 1) * (m + 1) = 6 * (m + 1) * m + 6 * (m + 1) * 1 :=
      Nat.mul_add (6 * (m + 1)) m 1
    _ = 6 * (m + 1) * m + 6 * (m + 1) := by rw [Nat.mul_one (6 * (m + 1))]
    _ = 6 * (m + 1) * m + (3 * (m + 1) + 3 * (m + 1)) := by rw [hlin]
    _ = 6 * (m + 1) * m + 3 * (m + 1) + 3 * (m + 1) := by ac_rfl

theorem five_diag_const_cancel (m : Nat) :
    7 * m + 6 + 3 = (m + 1) + 6 * (m + 1) + 2 := by
  omega

/-! ## Section 3: Finite-Aspect Shape Constant Enclosure at `rho = 512` (`Theorem 3.3`) -/

def R_h2 (alpha beta : F) : F :=
  let d := alpha - beta
  (0 - frac 5 8) * d * d + frac 3 2 * beta * d + 3 * beta * beta

def piLo : F := frac 3141592653 1000000000
def piHi : F := frac 3141592654 1000000000
def pi2Lo : F := frac 986960439 100000000
def pi2Hi : F := frac 986960441 100000000
def e3Lo : F := 0 - frac 8914058 1000000
def e3Hi : F := 0 - frac 8912782 1000000

def kShapeLo (z : Nat) : F :=
  let zf := frac z 1
  let cLo := (0 - e3Hi) / (pi2Hi * zf)
  let cHi := (0 - e3Lo) / (pi2Lo * zf)
  let uHi := frac 1 12 - cLo / 4
  let dLo := (0 - frac 1 3) + cLo / 3
  let bLo := cLo / 6
  let bHi := cHi / 6
  let rh2Lo := (0 - frac 5 8) * dLo * dLo + frac 3 2 * bHi * dLo + 3 * bLo * bLo
  (0 - 6) * uHi * uHi + frac 1 2 * rh2Lo

def kShapeHi (z : Nat) : F :=
  let zf := frac z 1
  let cLo := (0 - e3Hi) / (pi2Hi * zf)
  let cHi := (0 - e3Lo) / (pi2Lo * zf)
  let uLo := frac 1 12 - cHi / 4
  let dHi := (0 - frac 1 3) + cHi / 3
  let bLo := cLo / 6
  let bHi := cHi / 6
  let rh2Hi := (0 - frac 5 8) * dHi * dHi + frac 3 2 * bLo * dHi + 3 * bHi * bHi
  (0 - 6) * uLo * uLo + frac 1 2 * rh2Hi

def kInf : F := (0 - 6) * frac 1 12 * frac 1 12 + frac 1 2 * R_h2 (0 - frac 1 3) 0
def leadShape512 : F := frac (256 ^ 3) 1 * kInf - frac (2 * 512 ^ 3) 1 * kInf
def deltaShape512Lo : F := frac (256 ^ 3) 1 * kShapeLo 256 - frac (2 * 512 ^ 3) 1 * kShapeHi 512
def deltaShape512Hi : F := frac (256 ^ 3) 1 * kShapeHi 256 - frac (2 * 512 ^ 3) 1 * kShapeLo 512

abbrev ShapeChecks : Prop :=
  below pi2Lo (piLo * piLo) ∧
  below (piHi * piHi) pi2Hi ∧
  same (R_h2 (0 - frac 1 3) 0) (0 - frac 5 72) ∧
  same kInf (0 - frac 11 144) ∧
  same leadShape512 (frac 57671680 3) ∧
  below (frac 19108998 1) deltaShape512Lo ∧
  below deltaShape512Lo deltaShape512Hi ∧
  below deltaShape512Hi (frac 19109027 1) ∧
  below deltaShape512Hi leadShape512

theorem shape_checked : ShapeChecks := by decide +kernel

/-! ## Section 4: Constructive Telescoping, Carry-Free Block Pigeonhole & Budget Cap (`Theorem 6.2` & `6.3`) -/

def nTimes : Nat → Int → Int
  | 0, _ => 0
  | n + 1, x => nTimes n x + x

theorem nTimes_add (n : Nat) (a b : Int) :
    nTimes n (a + b) = nTimes n a + nTimes n b := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change nTimes n (a + b) + (a + b) = (nTimes n a + a) + (nTimes n b + b)
    rw [ih]
    omega

theorem nTimes_mono (n : Nat) {a b : Int} (h : a ≤ b) :
    nTimes n a ≤ nTimes n b := by
  induction n with
  | zero => exact Int.le_refl 0
  | succ n ih =>
    change nTimes n a + a ≤ nTimes n b + b
    omega

def prefixDiff (g : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => prefixDiff g n + (g (n + 1) - g n)

theorem telescope_exact (g : Nat → Int) (n : Nat) :
    prefixDiff g n = g n - g 0 := by
  induction n with
  | zero =>
    change (0 : Int) = g 0 - g 0
    omega
  | succ n ih =>
    change prefixDiff g n + (g (n + 1) - g n) = g (n + 1) - g 0
    rw [ih]
    omega

theorem pigeonhole_aux (g : Nat → Int) (N : Nat) (M : Int) :
    ∀ k : Nat,
      (∃ m, m < k ∧ -M ≤ nTimes N (g (m + 1) - g m)) ∨
      (0 < k → nTimes N (g k - g 0) < nTimes k (-M)) := by
  intro k
  induction k with
  | zero =>
    exact Or.inr (fun hk => absurd hk (by omega))
  | succ k ih =>
    match ih with
    | Or.inl ⟨m, hm, hgood⟩ =>
      exact Or.inl ⟨m, by omega, hgood⟩
    | Or.inr hbad =>
      if hstep : -M ≤ nTimes N (g (k + 1) - g k) then
        exact Or.inl ⟨k, by omega, hstep⟩
      else
        apply Or.inr
        intro _
        cases k with
        | zero =>
          change nTimes N (g (0 + 1) - g 0) < 0 + (-M)
          omega
        | succ k' =>
          have prev : nTimes N (g (k' + 1) - g 0) < nTimes (k' + 1) (-M) :=
            hbad (by omega)
          have hlin : g ((k' + 1) + 1) - g 0 =
              (g (k' + 1) - g 0) + (g ((k' + 1) + 1) - g (k' + 1)) := by
            omega
          have hadd : nTimes N (g ((k' + 1) + 1) - g 0) =
              nTimes N (g (k' + 1) - g 0) + nTimes N (g ((k' + 1) + 1) - g (k' + 1)) := by
            rw [hlin, nTimes_add]
          change nTimes N (g ((k' + 1) + 1) - g 0) < nTimes (k' + 1) (-M) + (-M)
          omega

/-- Constructive carry-free block pigeonhole (`Theorem 6.2(2)`): if `g N - g 0 >= -M` across
    `N > 0` consecutive blocks (e.g. `g m = log P(n_{K_* + m d}, beta_{K_* + m d})` when
    `0 <= J <= M`), at least one block `m < N` has `N * (g (m + 1) - g m) >= -M`. -/
theorem block_pigeonhole (g : Nat → Int) (N : Nat) (M : Int)
    (hN : 0 < N) (hbound : -M ≤ g N - g 0) :
    ∃ m, m < N ∧ -M ≤ nTimes N (g (m + 1) - g m) := by
  match pigeonhole_aux g N M N with
  | Or.inl hex => exact hex
  | Or.inr hbad =>
    have hlt : nTimes N (g N - g 0) < nTimes N (-M) := hbad hN
    have hle : nTimes N (-M) ≤ nTimes N (g N - g 0) := nTimes_mono N hbound
    omega

theorem dilation_drop_sum (J : Nat → Int) (d : Int) :
    ∀ R : Nat, (∀ r, r < R → d ≤ J r - J (r + 1)) → nTimes R d ≤ J 0 - J R := by
  intro R
  induction R with
  | zero =>
    intro _
    change (0 : Int) ≤ J 0 - J 0
    omega
  | succ R ih =>
    intro hstep
    have hprev : nTimes R d ≤ J 0 - J R := ih (fun r hr => hstep r (by omega))
    have hlast : d ≤ J R - J (R + 1) := hstep R (by omega)
    change nTimes R d + d ≤ J 0 - J (R + 1)
    omega

/-- Unconditional cumulative dilation cap (`Theorem 6.2(3)`): since impurity `J R >= 0`,
    `R` consecutive dilations each reducing `J` by at least `d` obey `R * d <= J 0`. -/
theorem cumulative_dilation_cap (J : Nat → Int) (d : Int) (R : Nat)
    (hpos : 0 ≤ J R) (hstep : ∀ r, r < R → d ≤ J r - J (r + 1)) :
    nTimes R d ≤ J 0 := by
  have hsum : nTimes R d ≤ J 0 - J R := dilation_drop_sum J d R hstep
  omega

def refLossRatio : F :=
  (frac 3 2 * frac 1 8 + 2 * frac 1 16 * (1 + frac 1 8)) * frac 2 3
def remGainRatio : F := 1 - refLossRatio - frac 1 4

def bEdge1024Num : Nat := 372555 * (2 ^ 40) * 5000000000
def bEdge1024Den : Nat := 94466093 * (2 ^ 30) - 564910 * 5000000000

abbrev MarginAndWeakEdgeChecks : Prop :=
  same refLossRatio (frac 7 32) ∧
  same remGainRatio (frac 17 32) ∧
  below (frac 1 2) remGainRatio ∧
  (564910 * 5000000000 + bEdge1024Den = 94466093 * (2 ^ 30)) ∧
  same (frac bEdge1024Num bEdge1024Den) (frac 39218420121600000000000 1888167222043) ∧
  (2 ^ 68) * (1888167222043 ^ 2) < (39218420121600000000000 ^ 2) ∧
  (39218420121600000000000 ^ 2) < (2 ^ 69) * (1888167222043 ^ 2)

theorem margin_and_edge_checked : MarginAndWeakEdgeChecks := by decide +kernel

structure Step1Core : Prop where
  ghost : GhostChecks
  fiveDiagI0 : ∀ m : Nat, 6 * (m + 1) * (m + 1) = 6 * (m + 1) * m + 3 * (m + 1) + 3 * (m + 1)
  fiveDiagConst : ∀ m : Nat, 7 * m + 6 + 3 = (m + 1) + 6 * (m + 1) + 2
  shape512 : ShapeChecks
  telescope : ∀ (g : Nat → Int) (n : Nat), prefixDiff g n = g n - g 0
  pigeonhole : ∀ (g : Nat → Int) (N : Nat) (M : Int),
    0 < N → -M ≤ g N - g 0 → ∃ m, m < N ∧ -M ≤ nTimes N (g (m + 1) - g m)
  budgetCap : ∀ (J : Nat → Int) (d : Int) (R : Nat),
    0 ≤ J R → (∀ r, r < R → d ≤ J r - J (r + 1)) → nTimes R d ≤ J 0
  margins : MarginAndWeakEdgeChecks

theorem step1Foundations : Step1Core where
  ghost := ghost_checked
  fiveDiagI0 := five_diag_I0_cancel
  fiveDiagConst := five_diag_const_cancel
  shape512 := shape_checked
  telescope := telescope_exact
  pigeonhole := block_pigeonhole
  budgetCap := cumulative_dilation_cap
  margins := margin_and_edge_checked

end Carbon3.Step1Foundations

#print axioms Carbon3.Step1Foundations.step1Foundations
