import Init

-- Kernel-checkable finite, algebraic, and inductive lemmas for FINISH row 2083
-- (library/gap-p4-1w-carbon.md).
-- Toolchain target: Lean 4.36.0, Init only, kernel reduction only, all binder types annotated,
-- line comments only so nested block-comment delimiters cannot occur.

set_option autoImplicit false

namespace OneWallExitP4

-- 1. Proposition 1.1(3) and Theorem 2.1(3): spectral double-bound and Theorem S seed thresholds.
theorem spectralAndSeedThresholds :
    ((1 : Rat) + 2/7) / ((1 : Rat) - 2/7) = 9/5 ∧
    (2 : Rat) * (2/7) = 4/7 ∧
    (1/2 : Rat) < 4/7 ∧
    ((1 : Rat) + 1/2) * ((1 : Rat) + 1/2) / ((1 : Rat) + (1/2) * (1/2)) = 9/5 ∧
    ((19/100000 : Rat) / ((1 : Rat) - 19/100000) = 19/99981) ∧
    (5041 : Rat) * (19/99981) = 95779/99981 ∧
    (95779/99981 : Rat) < 24/25 ∧
    (24/25 : Rat) < 1 ∧
    ((1/10084 : Rat) / ((1 : Rat) - 1/10084) = 1/10083) ∧
    (5041 : Rat) * (1/10083) = 5041/10083 ∧
    (5041/10083 : Rat) < 1/2 ∧
    ((1/10085 : Rat) / ((1 : Rat) - 1/10085) = 1/10084) := by
  decide +kernel

-- 2. Theorem 1.2(2)-(3): finite 3-orbit witness where neutral state psi_1 vanishes at U = 1,
--    flat-wall K(0,0) = 1 misses lambda_1 = 1/4, and one-wall fidelity rho(U, 1) detects it.
def sumRat : List Rat → Rat
  | [] => (0 : Rat)
  | (x : Rat) :: (xs : List Rat) => x + sumRat xs

theorem neutralZeroAtOneWitness :
    let w0 : Rat := 5/9
    let w1 : Rat := 2/9
    let w2 : Rat := 2/9
    let p10 : Rat := 0
    let p11 : Rat := 3/2
    let p12 : Rat := -3/2
    let lam1 : Rat := 1/4
    let k00 : Rat := 1 + lam1 * p10 * p10
    let k11 : Rat := 1 + lam1 * p11 * p11
    let k22 : Rat := 1 + lam1 * p12 * p12
    let k12 : Rat := 1 + lam1 * p11 * p12
    let zPerD : Rat := w0 * k00 + w1 * k11 + w2 * k22
    let zPer2D : Rat :=
      w0 * w0 * k00 * k00 + 2 * w0 * w1 + 2 * w0 * w2 +
      w1 * w1 * k11 * k11 + 2 * w1 * w2 * k12 * k12 + w2 * w2 * k22 * k22
    let mu0 : Rat := w0 * k00 / zPerD
    let mu1 : Rat := w1 * k11 / zPerD
    let mu2 : Rat := w2 * k22 / zPerD
    let rho0 : Rat := 1
    let rho1 : Rat := 4/5
    let rho2 : Rat := 4/5
    w0 + w1 + w2 = 1 ∧
    w0 * p10 + w1 * p11 + w2 * p12 = 0 ∧
    w0 * p10 * p10 + w1 * p11 * p11 + w2 * p12 * p12 = 1 ∧
    p10 = 0 ∧
    k00 = 1 ∧
    (0 : Rat) < k12 ∧
    zPerD = 5/4 ∧
    zPer2D = 17/16 ∧
    rho1 * rho1 = 1 / k11 ∧
    (0 : Rat) < 1 - zPer2D / (zPerD * zPerD) ∧
    1 - zPer2D / (zPerD * zPerD) ≤
      8 * (mu0 * (1 - rho0) + mu1 * (1 - rho1) + mu2 * (1 - rho2)) := by
  decide +kernel

-- 3. Theorem 1.3 and Theorem 2.1(2),(4): dyadic pressure-excess constant 16, single-torus and
--    four-aspect exit margins, oscillator UV-tail shell bound < 65, and check 2076 spectator.
theorem dyadicZ3AndSpectatorBounds :
    (3/16 : Rat) + (3 * 16 : Rat) / 64 = 15/16 ∧
    (1 : Rat) / ((1 : Rat) - 1/16) = 16/15 ∧
    (16 : Rat) * (15/16) * (16/15) = 16 ∧
    16 * (256 ^ 4) < 5041 * (2 ^ 40) ∧
    16 * (2197 ^ 4) < 5041 * (2 ^ 40) ∧
    (1 : Rat) / (2 ^ 24) < (256 - 1 : Rat) / 162 ∧
    (1 : Rat) / (2 ^ 24) < (2197 - 1 : Rat) / 162 ∧
    (1 : Rat) - 8 * (1/18) = 5/9 ∧
    2 * (2197 ^ 4) < 2 ^ 49 ∧
    (1 : Rat) / (2 ^ 15) < (256 - 1 : Rat) / 162 ∧
    (1 : Rat) + 3 + 9/2 + 9/2 + 27/8 + 81/40 + 81/80 = 1553/80 ∧
    (1553/80 : Rat) * (57/50) = 88521/4000 ∧
    (22 : Rat) < 88521/4000 ∧
    (2 : Rat) / ((1 : Rat) - 1 / (484 * 484)) < 9/4 ∧
    (4 : Rat) * (22/7) < 13 ∧
    (22/21 : Rat) + (2/3) * (22/441) + (1/9) * (506/9261) = 90596/83349 ∧
    (117/2 : Rat) * (90596/83349) = 588874/9261 ∧
    (588874/9261 : Rat) < 65 ∧
    (4 : Rat) * 9 * (4/7) = 144/7 ∧
    (20 : Rat) < 144/7 ∧
    ((144/7 : Rat) / ((1 : Rat) + 144/7) = 144/151) ∧
    (20/21 : Rat) < 144/151 ∧
    (9600 : Rat) * (1/10085) < 144/151 := by
  decide +kernel

-- 4. Theorem 3.1 and Theorem 3.2: internal-cut Fisher variance cancellation, (3, 4, 5)
--    Pythagorean finite-coupling step >= 1/2, and paired-plane Debye shift dn/3 + 1/2 - 5/(6*dn).
def debyeShift (dn : Nat) : Rat :=
  (1/2 : Rat) + (dn : Rat) / 3 - (5 : Rat) / (6 * (dn : Rat))

theorem pythagoreanStepAndDebyeControl :
    let p0 : Rat := 3/8
    let p1 : Rat := 5/8
    let u0 : Rat := 7/5
    let u1 : Rat := 4/5
    let s0 : Rat := 2/3
    let s1 : Rat := -2/5
    let varS : Rat := p0 * s0 * s0 + p1 * s1 * s1
    let d2_0 : Rat := s0 * s0 + 1/5
    let d2_1 : Rat := (varS - p0 * d2_0) / p1
    p0 * s0 + p1 * s1 = 0 ∧
    p0 * d2_0 + p1 * d2_1 = varS ∧
    (([0, 1/2, 1, -3/2] : List Rat).all (fun (c : Rat) =>
      let sc : Rat := 1/4
      let hc0 : Rat := u0 + c * c * sc * d2_0
      let hc1 : Rat := u1 + c * c * sc * d2_1
      decide ((p0 * hc0 + p1 * hc1) - c * c * sc * varS = p0 * u0 + p1 * u1))) = true ∧
    (1 : Rat) + 9/16 = (5/4) * (5/4) ∧
    (3/4 : Rat) - (9/16) / ((1 : Rat) + 5/4) = 1/2 ∧
    (11/27 : Rat) * (7/10) = 77/270 ∧
    (11/12 : Rat) * (77/270) < 1/2 ∧
    debyeShift 1 = 0 ∧
    debyeShift 2 = 3/4 ∧
    ((List.range 12).all (fun (idx : Nat) =>
      let dn : Nat := idx + 1
      ([2, 3, 13] : List Nat).all (fun (lFac : Nat) =>
        decide (debyeShift (lFac * dn) - debyeShift dn =
          (((lFac - 1 : Nat) : Rat) * (dn : Rat)) / 3 +
          (5 * ((lFac - 1 : Nat) : Rat)) / (6 * (lFac : Rat) * (dn : Rat)))))) = true := by
  decide +kernel

-- 5. Theorem 2.1(1),(3): nonnegativity decomposition of M_1w = H_1w + N <= h_exit.
theorem nonnegSumBound (hVal : Int) (nVal : Int) (exitH : Int)
    (hPos : 0 ≤ hVal) (nPos : 0 ≤ nVal) (hSum : hVal + nVal ≤ exitH) :
    hVal ≤ exitH ∧ nVal ≤ exitH := by
  omega

-- 6. Theorem 2.1(1): exact telescoping of neutral increments sum_{m=0}^{J-1} (N_m - N_{m+1}).
def teleSum (f : Nat → Int) : Nat → Int
  | 0 => 0
  | m + 1 => teleSum f m + (f m - f (m + 1))

theorem telescopeDiff (f : Nat → Int) :
    ∀ (m : Nat), teleSum f m = f 0 - f m
  | 0 => by
    have h0 : teleSum f 0 = 0 := rfl
    omega
  | m + 1 => by
    have ih : teleSum f m = f 0 - f m := telescopeDiff f m
    have hdef : teleSum f (m + 1) = teleSum f m + (f m - f (m + 1)) := rfl
    omega

theorem telescopeLowerBound (f : Nat → Int) (m : Nat) (gCap : Int)
    (h0 : 0 ≤ f 0) (hm : f m ≤ gCap) :
    -gCap ≤ teleSum f m := by
  have hd : teleSum f m = f 0 - f m := telescopeDiff f m
  omega

-- 7. Theorem 4.1: universal stopped-recurrence iteration for M_1w.
def maxInt (a : Int) (b : Int) : Int :=
  if a ≤ b then b else a

theorem maxInt_spec (a : Int) (b : Int) :
    (b ≤ a ∧ maxInt a b = a) ∨ (a ≤ b ∧ maxInt a b = b) := by
  unfold maxInt
  by_cases h : a ≤ b
  · exact Or.inr ⟨h, if_pos h⟩
  · exact Or.inl ⟨by omega, if_neg h⟩

theorem stoppedRecurrenceStep (hExit : Int) (delta : Int) (hPrev : Int) (hNext : Int) (b : Int)
    (hStep : hNext ≤ maxInt hExit (hPrev - delta))
    (hInd : hPrev ≤ maxInt hExit b)
    (hPos : 0 ≤ delta) :
    hNext ≤ maxInt hExit (b - delta) := by
  cases maxInt_spec hExit (hPrev - delta) with
  | inl hs =>
    cases maxInt_spec hExit (b - delta) with
    | inl hg =>
      have e1 : maxInt hExit (hPrev - delta) = hExit := hs.2
      have e2 : maxInt hExit (b - delta) = hExit := hg.2
      omega
    | inr hg =>
      have e1 : maxInt hExit (hPrev - delta) = hExit := hs.2
      have e2 : maxInt hExit (b - delta) = b - delta := hg.2
      have g1 : hExit ≤ b - delta := hg.1
      omega
  | inr hs =>
    cases maxInt_spec hExit b with
    | inl hi =>
      have e1 : maxInt hExit (hPrev - delta) = hPrev - delta := hs.2
      have s1 : hExit ≤ hPrev - delta := hs.1
      have e2 : maxInt hExit b = hExit := hi.2
      cases maxInt_spec hExit (b - delta) with
      | inl hg =>
        have e3 : maxInt hExit (b - delta) = hExit := hg.2
        omega
      | inr hg =>
        have e3 : maxInt hExit (b - delta) = b - delta := hg.2
        have g1 : hExit ≤ b - delta := hg.1
        omega
    | inr hi =>
      have e1 : maxInt hExit (hPrev - delta) = hPrev - delta := hs.2
      have e2 : maxInt hExit b = b := hi.2
      cases maxInt_spec hExit (b - delta) with
      | inl hg =>
        have e3 : maxInt hExit (b - delta) = hExit := hg.2
        have g1 : b - delta ≤ hExit := hg.1
        omega
      | inr hg =>
        have e3 : maxInt hExit (b - delta) = b - delta := hg.2
        omega

def subSteps (delta : Int) : Nat → Int → Int
  | 0, b => b
  | m + 1, b => subSteps delta m b - delta

def iterMax (f : Nat → Int) (hExit : Int) (delta : Int) (h0 : Int) : Nat → Prop
  | 0 => f 0 ≤ maxInt hExit h0
  | m + 1 => iterMax f hExit delta h0 m ∧ f (m + 1) ≤ maxInt hExit (f m - delta)

theorem stoppedRecurrenceIter (f : Nat → Int) (hExit : Int) (delta : Int) (h0 : Int)
    (hPos : 0 ≤ delta) :
    ∀ (m : Nat), iterMax f hExit delta h0 m →
      f m ≤ maxInt hExit (subSteps delta m h0)
  | 0, h0_step => h0_step
  | m + 1, ⟨hm, hnext⟩ =>
      stoppedRecurrenceStep hExit delta (f m) (f (m + 1)) (subSteps delta m h0)
        hnext (stoppedRecurrenceIter f hExit delta h0 hPos m hm) hPos

-- 8. Theorem 4.1: rounding-free power alignment rJ >= kCut + 1 and even physical side.
theorem exactPowerAlignment (rJ : Nat) (kCut : Nat) (prod : Nat)
    (hAlign : kCut + 1 ≤ rJ)
    (hProd : 13 ≤ prod) :
    1 ≤ rJ - kCut ∧
    (2 * prod) % 2 = 0 ∧
    26 ≤ 2 * prod := by
  omega

-- 9. Theorem 4.1: one late exit + row 2079 radius-uniform choice (10) => cofinal CubicSeedAlong.
theorem singleExitToTailSeed (eligible innerTest outerTest passes : Nat → Nat → Prop)
    (outerSide : Nat → Nat)
    (choiceAtRadius : ∀ (u : Nat),
      (∀ (j : Nat), eligible j u → innerTest j u) ∨
      (∀ (j : Nat), eligible j u → outerTest j u))
    (consume : ∀ (j u : Nat), outerTest j u → passes j (outerSide u))
    (jStar u : Nat)
    (tail : ∀ (j : Nat), jStar ≤ j → eligible j u)
    (exitBelow : ¬ innerTest jStar u) :
    (∀ (j : Nat), jStar ≤ j → passes j (outerSide u)) ∧
    (∀ (startIdx : Nat), ∃ (j : Nat), startIdx ≤ j ∧ passes j (outerSide u)) := by
  cases choiceAtRadius u with
  | inl high =>
    exact False.elim (exitBelow (high jStar (tail jStar (Nat.le_refl jStar))))
  | inr low =>
    have hAll : ∀ (j : Nat), jStar ≤ j → passes j (outerSide u) :=
      fun (j : Nat) (hj : jStar ≤ j) => consume j u (low j (tail j hj))
    exact ⟨hAll, fun (startIdx : Nat) => ⟨jStar + startIdx, by omega, hAll (jStar + startIdx) (by omega)⟩⟩

-- 10. Theorem 4.1: rational carry window 0 < r - 1 < gamma < 1/2 and (61/64)*tau < tau.
theorem row2079CarryExponents :
    let q : Rat := 13 ^ 3
    let tau : Rat := (q - 1) / 81
    q = 2197 ∧
    (256 : Rat) ≤ q ∧
    (61/64 : Rat) * tau < tau ∧
    (([1/12, 1/6, 1/4] : List Rat).all (fun (eta : Rat) =>
      let r : Rat := 3 / (2 + 3 * eta)
      let gamma : Rat := (4 - 3 * eta) / (4 * (2 + 3 * eta))
      decide ((0 : Rat) < r - 1 ∧ r - 1 < gamma ∧ gamma < 1/2 ∧
        gamma - (r - 1) = (9 * eta) / (4 * (2 + 3 * eta))))) = true := by
  decide +kernel

#print axioms spectralAndSeedThresholds
#print axioms neutralZeroAtOneWitness
#print axioms dyadicZ3AndSpectatorBounds
#print axioms pythagoreanStepAndDebyeControl
#print axioms nonnegSumBound
#print axioms telescopeDiff
#print axioms telescopeLowerBound
#print axioms maxInt_spec
#print axioms stoppedRecurrenceStep
#print axioms stoppedRecurrenceIter
#print axioms exactPowerAlignment
#print axioms singleExitToTailSeed
#print axioms row2079CarryExponents

end OneWallExitP4
