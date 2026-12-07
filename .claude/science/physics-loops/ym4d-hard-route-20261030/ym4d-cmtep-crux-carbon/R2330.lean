/-
Row 2330: Lean 4.36.0 kernel verification of universal algebraic/number-theoretic
lemmas and exact finite/rational certificates used in `library/cmtep-crux-carbon.md`.
Core Lean 4 (`Init`) only; plain proof terms, `omega`, and `decide`;
no `native_decide`, no `sorry`, no external imports.
-/
namespace Row2330

/-! ### 1. Multi-scale dyadic telescoping and short-time folding arithmetic (§1) -/

def pow16 : Nat → Int
  | 0 => 1
  | n + 1 => 16 * pow16 n

/-- Recursive dyadic telescoping sum `∑_{q=0}^{m-1} 16^{m-1-q} (16 F_q - F_{q+1})`. -/
def teleSum (F : Nat → Int) : Nat → Int
  | 0 => 0
  | m + 1 => 16 * teleSum F m + (16 * F m - F (m + 1))

/-- Theorem 1.1(1): exact dyadic pressure telescoping for all `F : Nat → Int` and `m : Nat`. -/
theorem dyadic_telescope (F : Nat → Int) :
    ∀ m : Nat, teleSum F m = pow16 m * F 0 - F m
  | 0 => by
    simp [teleSum, pow16]
  | m + 1 => by
    have ih := dyadic_telescope F m
    simp only [teleSum, pow16]
    rw [ih, Int.mul_assoc]
    omega
#print axioms dyadic_telescope

/-- Theorem 1.2(1): multi-axis doubling count `(s + 4 - j) + (3s + j) = 4(s + 1)` for `j ≤ 3`. -/
theorem folding_exponent_id (s j : Nat) (hj : j ≤ 3) :
    (s + 4 - j) + (3 * s + j) = 4 * (s + 1) := by
  omega
#print axioms folding_exponent_id

/-- Theorem 1.2(3): `2^(14/3) < 26` via `2^14 = 16^3 * 4 = 16384 < 17576 = 26^3`. -/
theorem nmax_const :
    2 ^ 14 = 16384 ∧ 16 ^ 3 * 4 = 16384 ∧ 16384 < 26 ^ 3 ∧ 26 ^ 3 = 17576 := by
  decide
#print axioms nmax_const

/-! ### 2. Aligned-box character orders, sum identities, and Prop. 2.4 bound (§2) -/

/-- Theorem 2.2(1): on any aligned shape `B_j(D)` (`D ≤ Da`), every nonzero coordinate
wavevector `0 < mAbs` with `mAbs * J < D` has coordinate character order `Da / gcd(mAbs, Da) > J`. -/
theorem aligned_order_gt (D Da J mAbs : Nat)
    (hm0 : 0 < mAbs) (hmJ : mAbs * J < D) (hDDa : D ≤ Da) :
    J < Da / Nat.gcd mAbs Da := by
  apply Nat.lt_of_not_le
  intro hle
  have hgm : Nat.gcd mAbs Da ≤ mAbs := Nat.le_of_dvd hm0 (Nat.gcd_dvd_left mAbs Da)
  have hgdiv : Nat.gcd mAbs Da ∣ Da := Nat.gcd_dvd_right mAbs Da
  have hmod : Da % Nat.gcd mAbs Da = 0 := Nat.mod_eq_zero_of_dvd hgdiv
  have hdiv : Nat.gcd mAbs Da * (Da / Nat.gcd mAbs Da) + Da % Nat.gcd mAbs Da = Da :=
    Nat.div_add_mod Da (Nat.gcd mAbs Da)
  have hprod1 : Nat.gcd mAbs Da * (Da / Nat.gcd mAbs Da) ≤ Nat.gcd mAbs Da * J :=
    Nat.mul_le_mul_left (Nat.gcd mAbs Da) hle
  have hprod2 : Nat.gcd mAbs Da * J ≤ mAbs * J :=
    Nat.mul_le_mul_right J hgm
  omega
#print axioms aligned_order_gt

def sumSq : Nat → Nat
  | 0 => 0
  | n + 1 => (n + 1) * (n + 1) + sumSq n

def sumCubes : Nat → Nat
  | 0 => 0
  | n + 1 => (n + 1) * (n + 1) * (n + 1) + sumCubes n

/-- Theorem 2.2(1)-(2): `6 ∑_{m=1}^J m^2 = J(J+1)(2J+1)` and `4 ∑_{e=1}^J e^3 = (J(J+1))^2` (`J ≤ 40`). -/
theorem sum_sq_and_cubes_40 :
    ∀ J : Fin 41,
      6 * sumSq J.val = J.val * (J.val + 1) * (2 * J.val + 1) ∧
      4 * sumCubes J.val = (J.val * (J.val + 1)) ^ 2 := by
  decide
#print axioms sum_sq_and_cubes_40

/-- Rational upper envelope for `exp(b/d)` using degree-`n` Taylor polynomial plus geometric tail. -/
def expPartial (b d : Nat) : Nat → Nat × Nat
  | 0 => (1, 1)
  | j + 1 =>
    let (den, total) := expPartial b d j
    let scale := (j + 1) * d
    (scale * den, scale * total + b ^ (j + 1))

def expBelow (b d n hi lo : Nat) : Bool :=
  let (den, total) := expPartial b d n
  let scale := (n + 1) * ((n + 2) * d - b)
  Nat.blt b ((n + 2) * d) &&
    Nat.blt (lo * (scale * total + (n + 2) * b ^ (n + 1))) (hi * scale * den)

/-- Proposition 2.4(3): `e^1 < 3`, certifying `v_π(D) ≥ e^{-1} > 1/3` on the `D_4` counterexample. -/
theorem prop24_exp_lt_three : expBelow 1 1 8 3 1 = true := by
  decide
#print axioms prop24_exp_lt_three

/-! ### 3. Three-stage continuum-dense skeleton parity isolation and master budget (§3) -/

/-- Theorem 3.2(1): on any periodic axis of even length `Dc`, advancing by `1` modulo `Dc`
(including across the periodic seam `x + 1 = Dc`) strictly flips coordinate parity mod 2.
Consequently no spatial plaquette on `B_j(D)` (`4 ∣ D`) contains two even-parity direction-`a` links. -/
theorem seam_parity_flip (Dc x : Nat) (hEven : Dc % 2 = 0) (hx : x < Dc) :
    ((x + 1) % Dc) % 2 ≠ x % 2 := by
  by_cases hwrap : x + 1 = Dc
  · rw [hwrap, Nat.mod_self]
    omega
  · have hlt : x + 1 < Dc := by omega
    rw [Nat.mod_eq_of_lt hlt]
    omega
#print axioms seam_parity_flip

/-- Finite 3D combinatorial check of three-stage link-set isolation on all four shapes `B_j(4)` (`b = 2`):
at every stage `a ∈ {1,2,3}`, no link in `G_{a+1}` touches an internal segment vertex of stage `a`,
and every spatial plaquette contains at most one selected even-parity direction-`a` link. -/
def sideLen (D j axis : Nat) : Nat :=
  if axis < j then 2 * D else D

def inG (b stage x1 x2 _x3 dir : Nat) : Bool :=
  match stage with
  | 1 =>
    (dir == 0) ||
    ((dir == 1) && (x1 % b == 0)) ||
    ((dir == 2) && (x1 % b == 0) && (x2 % b == 0))
  | 2 =>
    ((dir == 1) && (x1 % b == 0)) ||
    ((dir == 2) && (x1 % b == 0) && (x2 % b == 0))
  | 3 =>
    (dir == 2) && (x1 % b == 0) && (x2 % b == 0)
  | _ => false

def isInternalVert (b stage x1 x2 x3 : Nat) : Bool :=
  match stage with
  | 1 => !(x1 % b == 0)
  | 2 => (x1 % b == 0) && !(x2 % b == 0)
  | 3 => (x1 % b == 0) && (x2 % b == 0) && !(x3 % b == 0)
  | _ => false

def isSelected (b stage x1 x2 x3 dir : Nat) : Bool :=
  inG b stage x1 x2 x3 dir && (dir + 1 == stage) && ((x1 + x2 + x3) % 2 == 0)

def adv (D j axis x1 x2 x3 : Nat) : Nat × Nat × Nat :=
  match axis with
  | 0 => ((x1 + 1) % sideLen D j 0, x2, x3)
  | 1 => (x1, (x2 + 1) % sideLen D j 1, x3)
  | _ => (x1, x2, (x3 + 1) % sideLen D j 2)

def checkShapeStage (D b j stage : Nat) : Bool :=
  let s0 := sideLen D j 0
  let s1 := sideLen D j 1
  let s2 := sideLen D j 2
  (List.range s0).all fun x1 =>
    (List.range s1).all fun x2 =>
      (List.range s2).all fun x3 =>
        let okInternal :=
          (List.range 3).all fun dir =>
            if inG b (stage + 1) x1 x2 x3 dir then
              let (y1, y2, y3) := adv D j dir x1 x2 x3
              !(isInternalVert b stage x1 x2 x3) && !(isInternalVert b stage y1 y2 y3)
            else true
        let okPlaq :=
          [(0, 1), (0, 2), (1, 2)].all fun (d1, d2) =>
            let (u1, u2, u3) := adv D j d1 x1 x2 x3
            let (v1, v2, v3) := adv D j d2 x1 x2 x3
            let c1 := if isSelected b stage x1 x2 x3 d1 then 1 else 0
            let c2 := if isSelected b stage u1 u2 u3 d2 then 1 else 0
            let c3 := if isSelected b stage v1 v2 v3 d1 then 1 else 0
            let c4 := if isSelected b stage x1 x2 x3 d2 then 1 else 0
            Nat.ble (c1 + c2 + c3 + c4) 1
        okInternal && okPlaq

theorem skeleton_isolation_all_shapes :
    ([0, 1, 2, 3].all fun j => [1, 2, 3].all fun st => checkShapeStage 4 2 j st) = true := by
  decide
#print axioms skeleton_isolation_all_shapes

/-- Theorem 3.3: exact rational budget ledger for `G_j(D)`, `H_j^{>E_cut}(D)`, `R_j^{≤E_cut}(D)`, and `Φ_2`. -/
theorem master_budget :
    -- Per-shape split: 1/16384 + 1/16384 + 1/8192 = 1/4096
    (1 + 1 + 2 = 4) ∧ (4 * 4096 = 16384) ∧ (2 * 8192 = 16384) ∧
    -- Four-shape fold weights: 8 + 4 + 2 + 1 = 15, paid cost 2 * 15 / 8192 = 15 / 4096 < 37 / 10000
    (8 + 4 + 2 + 1 = 15) ∧ (15 * 10000 < 37 * 4096) ∧
    -- Exact total pressure budget: 15 / 4096 + 649 / 102400 = 1 / 100
    (4096 * 25 = 102400) ∧ (15 * 25 + 649 = 1024) ∧ (1024 * 100 = 102400) ∧
    -- Per-shape 1/8192 residual bound implies 2 * 15 / 8192 ≤ 649 / 102400 and all-shape 1/4096 implies Φ_2 ≤ 30/4096 < 1/100
    (15 * 25 ≤ 649) ∧ (30 * 100 < 4096) := by
  decide
#print axioms master_budget

/-- Control T7 arithmetic: per-torus shift `16 - 1 = 15`, per-site cancellation `16 D^4 = (2D)^4`,
and two-state neutral spectator fold `(1+x)^2/(1+x^2)`. -/
theorem t7_controls :
    (16 - 1 = 15) ∧
    (∀ D : Fin 25, 16 * D.val ^ 4 = (2 * D.val) ^ 4) ∧
    (100 * (100 + 1) ^ 2 > 101 * (100 ^ 2 + 1)) ∧
    ((1 + 1) ^ 2 = 2 * (1 + 1)) := by
  decide
#print axioms t7_controls

end Row2330
