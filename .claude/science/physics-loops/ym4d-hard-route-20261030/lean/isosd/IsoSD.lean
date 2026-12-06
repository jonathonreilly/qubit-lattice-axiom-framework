import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Algebra.Order.Star.Real
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import WellCert

/-!
# Isotropic SU(2) plaquette certificates

Row 1787, §7 (Neon), with the physical inputs checked by hand in row 1811.
The twelve coordinates are, in order, 1, u, q₂, q₃, q₄, vₚ, v꜀, wₚ, w꜀,
q₁₂, q₁₃, zₚₚ. The conclusion bounds u. K = 2(d − 2). The coupling is
β = 4 β₁₇₀₈. The SU(2) matrix size in the two loop equations is 2.
The symbol N in the finite-volume theorems denotes the side of the cube.

All dual matrices and multipliers below are 10000 times the printed rational
duals and multipliers. This common positive scale cancels in the bounds.
-/

namespace IsoSD
noncomputable section
open scoped BigOperators
set_option autoImplicit false

abbrev Moments := Fin 12 → ℝ
abbrev Sq (n : ℕ) := Matrix (Fin n) (Fin n) ℝ

inductive Block
  | imGram | imRP | imC2 | scalH | scalRP | spin32 | chair | mono

abbrev Block.size : Block → ℕ
  | .imGram => 4
  | .imRP | .scalH | .scalRP => 3
  | .imC2 => 2
  | .spin32 | .chair | .mono => 1

def sd₁ (K β : ℝ) (x : Moments) : ℝ :=
  -β * x 0 + 3 * x 1 + β * x 2 - β * x 5 - K * β * x 6

def sd₂ (K β : ℝ) (x : Moments) : ℝ :=
  -x 0 - β * x 1 + 4 * x 2 + β * x 3 - β * x 7 - K * β * x 8

/-- The first seven blocks are common to all volumes. For the eighth, t = 0
in the limit and t = 1/2^k on the finite even cube, by (7.2). -/
def primal (K t : ℝ) (x : Moments) : (b : Block) → Sq b.size :=
  let a := x 0 - x 2
  let s := K*a + K*x 5 + K*(K-2)*x 6
  fun
    | .imGram => !![a, x 5, K*x 6, x 1-x 3;
                    x 5, a, K*x 6, x 7;
                    K*x 6, K*x 6, s, K*x 8;
                    x 1-x 3, x 7, K*x 8, x 2-x 4]
    | .imRP   => !![x 5, K*x 6, x 7; K*x 6, s, K*x 8; x 7, K*x 8, x 11]
    | .imC2   => !![x 2-x 4, x 11; x 11, x 2-x 4]
    | .scalH  => !![x 0, x 1, x 2; x 1, x 2, x 3; x 2, x 3, x 4]
    | .scalRP => !![x 0, x 1, x 1; x 1, x 9, x 10;
                    x 1, x 10, (x 2 + x 9 + (K-2)*x 10)/K]
    | .spin32 => !![2*x 3-x 1]
    | .chair  => !![x 10+x 6]
    | .mono   => !![x 1-(x 9+x 5)-t*(x 1-x 0)]

def quadratic {n : ℕ} (B : Sq n) (v : Fin n → ℝ) : ℝ :=
  ∑ i, ∑ j, v i * v j * B i j

/-- Each primal block is displayed symmetrically, so its quadratic-form
inequality is exactly the usual real PSD condition. -/
structure Feasible (K β t : ℝ) (x : Moments) : Prop where
  one : x 0 = 1
  box : ∀ i, |x i| ≤ 1
  loop₁ : sd₁ K β x = 0
  loop₂ : sd₂ K β x = 0
  psd : ∀ b v, 0 ≤ quadratic (primal K t x b) v

/-- Physical input for a cube of side N. The implication is (7.2) together
with the volume-independent equations, box bounds and other seven blocks. -/
def EvenCube (N : ℕ) (K β : ℝ) (x : Moments) : Prop :=
  Even N ∧ ∀ k : ℕ, 1 ≤ k → 2^k + 2 ≤ N → Feasible K β (1/(2:ℝ)^k) x

/-- For these symmetric matrices this entrywise pairing is tr(Z B). -/
def pairing {n : ℕ} (Z B : Sq n) : ℝ := ∑ i, ∑ j, Z i j * B i j

/-- Entrywise LDLᵀ identity, positive pivots, and unit lower triangular L. -/
def HasLDL {n : ℕ} (Z : Sq n) : Prop :=
  ∃ (L : Sq n) (p : Fin n → ℝ),
    (∀ i j, Z i j = ∑ k, L i k * p k * L j k) ∧
    (∀ k, 0 < p k) ∧ (∀ i, L i i = 1) ∧ (∀ i j, i < j → L i j = 0)

/-- The checked triangular and pivot conditions also imply strict positive
definiteness in Mathlib's matrix sense. -/
theorem HasLDL.posDef {n : ℕ} {Z : Sq n} (h : HasLDL Z) : Z.PosDef := by
  obtain ⟨L, p, entry, pivot, diag, upper⟩ := h
  have tri : L.IsLowerTriangular := fun {i j} hij => upper i j hij
  have unit : IsUnit L := by
    rw [Matrix.isUnit_iff_isUnit_det, Matrix.det_of_isLowerTriangular L tri]
    simp [diag]
  have eqn : Z = L * Matrix.diagonal p * L.conjTranspose := by
    ext i j
    rw [Matrix.mul_apply]
    simpa only [Matrix.mul_diagonal, Matrix.conjTranspose_apply, star_trivial] using entry i j
  rw [eqn]
  exact (Matrix.PosDef.diagonal pivot).mul_mul_conjTranspose_same
    (Matrix.vecMul_injective_of_isUnit unit)

theorem pairing_nonneg {n : ℕ} {Z B : Sq n} (hZ : HasLDL Z)
    (hB : ∀ v, 0 ≤ quadratic B v) : 0 ≤ pairing Z B := by
  obtain ⟨L, p, entry, pivot, _, _⟩ := hZ
  calc
    0 ≤ ∑ k, p k * quadratic B (fun i => L i k) :=
      Finset.sum_nonneg fun k _ => mul_nonneg (pivot k).le (hB _)
    _ = ∑ k, ∑ i, ∑ j, L i k * p k * L j k * B i j := by
      simp only [quadratic, Finset.mul_sum]
      refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun i _ => ?_
      exact Finset.sum_congr rfl fun j _ => by ring
    _ = pairing Z B := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.sum_comm]
      simp only [entry, Finset.sum_mul]

abbrev Dual := (b : Block) → Sq b.size

/-- Eight trace pairings and the two signed equality multipliers. -/
def dualValue (Z : Dual) (w₁ w₂ K β t : ℝ) (x : Moments) : ℝ :=
  let tr (b : Block) := pairing (Z b) (primal K t x b)
  w₁ * sd₁ K β x + w₂ * sd₂ K β x +
    tr .imGram + tr .imRP + tr .imC2 + tr .scalH +
    tr .scalRP + tr .spin32 + tr .chair + tr .mono

theorem dualValue_nonneg {Z : Dual} (hZ : ∀ b, HasLDL (Z b))
    {K β t : ℝ} {x : Moments} (h : Feasible K β t x) (w₁ w₂ : ℝ) :
    0 ≤ dualValue Z w₁ w₂ K β t x := by
  have hp (b : Block) := pairing_nonneg (hZ b) (h.psd b)
  simp only [dualValue, h.loop₁, h.loop₂, mul_zero, zero_add]
  linarith only [hp .imGram, hp .imRP, hp .imC2, hp .scalH, hp .scalRP,
    hp .spin32, hp .chair, hp .mono]

/-- The signed denominator test of §7.2 for any dual whose coefficients have
been checked. At t = 0 this gives the two infinite-volume formulas. At
t = 2⁻ᵏ the coefficient of u changes by exactly the eighth dual weight times t. -/
theorem certificate_bounds {Z : Dual} (factor : ∀ b, HasLDL (Z b))
    {K β t : ℝ} {x : Moments} (h : Feasible K β t x)
    (w₁ w₂ a b : ℝ) (s : Fin 10 → ℝ)
    (coeff : dualValue Z w₁ w₂ K β t x =
      a + b * x 1 + (∑ i, s i * x (i.natAdd 2)) - Z .mono 0 0 * t * (x 1 - 1)) :
    let δ := Z .mono 0 0 * t
    let r := ∑ i, |s i|
    (δ < b → (-a-r-δ)/(b-δ) ≤ x 1) ∧ (b < δ → x 1 ≤ (a+r+δ)/(δ-b)) := by
  dsimp only
  have tail : ∑ i, s i * x (i.natAdd 2) ≤ ∑ i, |s i| := by
    apply Finset.sum_le_sum
    intro i _
    calc
      _ ≤ |s i * x (i.natAdd 2)| := le_abs_self _
      _ ≤ |s i| := by
        rw [abs_mul]
        simpa using mul_le_mul_of_nonneg_left (h.box (i.natAdd 2)) (abs_nonneg (s i))
  have hs := dualValue_nonneg factor h w₁ w₂
  rw [coeff] at hs
  constructor
  · intro hp
    apply (div_le_iff₀ (sub_pos.mpr hp)).2
    linarith only [hs, tail]
  · intro hp
    apply (le_div_iff₀ (sub_pos.mpr hp)).2
    linarith only [hs, tail]

/-- Check each entry against the given unit lower triangle and its pivots. -/
local macro "checkLDL" : tactic => `(tactic|
  (refine ⟨?_, ?_, ?_, ?_⟩
   · intro i j
     fin_cases i <;> fin_cases j <;> norm_num [Fin.sum_univ_succ, Matrix.of_apply]
   · intro k
     fin_cases k <;> norm_num
   · intro i
     fin_cases i <;> norm_num [Matrix.of_apply]
   · intro i j
     fin_cases i <;> fin_cases j <;> norm_num [Fin.lt_def, Matrix.of_apply]))

namespace Lower4D2

/-- Scaled integer matrices in the source block order. -/
def Z : Dual
  | .imGram => !![233, 11, 216, -507;
                  11, 2, 11, -25;
                  216, 11, 202, -473;
                  -507, -25, -473, 1112]
  | .imRP => !![5248, 1416, -613;
                1416, 383, -166;
                -613, -166, 74]
  | .imC2 => !![38, -37;
                -37, 38]
  | .scalH => !![283, 3, -578;
                 3, 2, -5;
                 -578, -5, 1186]
  | .scalRP => !![16, -199, 91;
                  -199, 2511, -1150;
                  91, -1150, 527]
  | .spin32 => !![137]
  | .chair => !![2036]
  | .mono => !![2643]

theorem factors (b : Block) : HasLDL (Z b) := by
  cases b
  case imGram =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0, 0;
               11/233, 1, 0, 0;
               216/233, 187/345, 1, 0;
               -507/233, -248/345, -833/457, 1],
      ![233, 345/233, 457/345, 1654/457], ?_⟩
    checkLDL
  case imRP =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0;
               177/656, 1, 0;
               -613/5248, -395/616, 1],
      ![5248, 77/82, 9913/4928], ?_⟩
    checkLDL
  case imC2 =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0;
               -37/38, 1],
      ![38, 75/38], ?_⟩
    checkLDL
  case scalH =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0;
               3/283, 1, 0;
               -578/283, 319/557, 1],
      ![283, 557/283, 2699/557], ?_⟩
    checkLDL
  case scalRP =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0;
               -199/16, 1, 0;
               91/16, -291/575, 1],
      ![16, 575/16, 134/575], ?_⟩
    checkLDL
  case spin32 =>
    dsimp only [Z, Block.size]
    refine ⟨!![1],
      ![137], ?_⟩
    checkLDL
  case chair =>
    dsimp only [Z, Block.size]
    refine ⟨!![1],
      ![2036], ?_⟩
    checkLDL
  case mono =>
    dsimp only [Z, Block.size]
    refine ⟨!![1],
      ![2643], ?_⟩
    checkLDL

/-- Exact scaled coefficient vector and finite-volume correction. -/
theorem replay (t : ℝ) (x : Moments) :
    dualValue Z (2482) (-639) 4 2 t x =
      -1451 * x 0 + 10006 * x 1 - 5/4 * x 2 - 2 * x 4 + 3 * x 5
      + 4 * x 6 + 2 * x 7 - 1/4 * x 9 - 1/2 * x 10 - 2643 * t * (x 1 - x 0) := by
  dsimp only [dualValue, pairing, Z, primal, sd₁, sd₂, Block.size]
  simp only [Fin.sum_univ_four, Fin.sum_univ_three, Fin.sum_univ_two, Fin.sum_univ_one]
  simp only [Matrix.of_apply, Matrix.cons_val]
  ring

/-- The sum of absolute residual coefficients is 13 in integer scale. -/
theorem estimate {t : ℝ} {x : Moments} (h : Feasible 4 2 t x) :
    0 ≤ (-1451 : ℝ) + (10006) * x 1 + 13 - 2643 * t * (x 1 - 1) := by
  have hs := dualValue_nonneg factors h (2482) (-639)
  rw [replay, h.one] at hs
  have box (i : Fin 12) := abs_le.mp (h.box i)
  linarith only [hs, (box 2).1, (box 4).1, (box 5).2, (box 6).2,
    (box 7).2, (box 9).1, (box 10).1]

end Lower4D2

namespace Upper4D2

/-- Scaled integer matrices in the source block order. -/
def Z : Dual
  | .imGram => !![1266, -10, -79, -1381;
                  -10, 4, 0, 11;
                  -79, 0, 6, 86;
                  -1381, 11, 86, 1512]
  | .imRP => !![4308, -923, 60;
                -923, 198, -14;
                60, -14, 7]
  | .imC2 => !![5, -3;
                -3, 5]
  | .scalH => !![65, -219, 170;
                 -219, 1462, -1455;
                 170, -1455, 1520]
  | .scalRP => !![4437, -5312, -166;
                  -5312, 6628, -69;
                  -166, -69, 274]
  | .spin32 => !![2]
  | .chair => !![1]
  | .mono => !![6697]

theorem factors (b : Block) : HasLDL (Z b) := by
  cases b
  case imGram =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0, 0;
               -5/633, 1, 0, 0;
               -79/1266, -395/2482, 1, 0;
               -1381/1266, 29/1241, -401/2410, 1],
      ![1266, 2482/633, 1205/1241, 26629/4820], ?_⟩
    checkLDL
  case imRP =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0;
               -923/4308, 1, 0;
               5/359, -4932/1055, 1],
      ![4308, 1055/4308, 857/1055], ?_⟩
    checkLDL
  case imC2 =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0;
               -3/5, 1],
      ![5, 16/5], ?_⟩
    checkLDL
  case scalH =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0;
               -219/65, 1, 0;
               34/13, -57345/47069, 1],
      ![65, 47069/65, 25755/47069], ?_⟩
    checkLDL
  case scalRP =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0;
               -5312/4437, 1, 0;
               -166/4437, -1187945/1191092, 1],
      ![4437, 1191092/4437, 906187/1191092], ?_⟩
    checkLDL
  case spin32 =>
    dsimp only [Z, Block.size]
    refine ⟨!![1],
      ![2], ?_⟩
    checkLDL
  case chair =>
    dsimp only [Z, Block.size]
    refine ⟨!![1],
      ![1], ?_⟩
    checkLDL
  case mono =>
    dsimp only [Z, Block.size]
    refine ⟨!![1],
      ![6697], ?_⟩
    checkLDL

/-- Exact scaled coefficient vector and finite-volume correction. -/
theorem replay (t : ℝ) (x : Moments) :
    dualValue Z (-798) (72) 4 2 t x =
      8112 * x 0 - 9999 * x 1 - 3/2 * x 2 - 2 * x 4 + 3 * x 5
      + x 6 - 2 * x 7 - 1/2 * x 9 + x 11 - 6697 * t * (x 1 - x 0) := by
  dsimp only [dualValue, pairing, Z, primal, sd₁, sd₂, Block.size]
  simp only [Fin.sum_univ_four, Fin.sum_univ_three, Fin.sum_univ_two, Fin.sum_univ_one]
  simp only [Matrix.of_apply, Matrix.cons_val]
  ring

/-- The sum of absolute residual coefficients is 11 in integer scale. -/
theorem estimate {t : ℝ} {x : Moments} (h : Feasible 4 2 t x) :
    0 ≤ (8112 : ℝ) + (-9999) * x 1 + 11 - 6697 * t * (x 1 - 1) := by
  have hs := dualValue_nonneg factors h (-798) (72)
  rw [replay, h.one] at hs
  have box (i : Fin 12) := abs_le.mp (h.box i)
  linarith only [hs, (box 2).1, (box 4).1, (box 5).2, (box 6).2,
    (box 7).1, (box 9).1, (box 11).2]

end Upper4D2

namespace Lower4D4

/-- Scaled integer matrices in the source block order. -/
def Z : Dual
  | .imGram => !![901, 99, 673, -1308;
                  99, 13, 74, -144;
                  673, 74, 504, -979;
                  -1308, -144, -979, 1903]
  | .imRP => !![7038, 2470, -1288;
                2470, 868, -453;
                -1288, -453, 240]
  | .imC2 => !![121, -120;
                -120, 121]
  | .scalH => !![813, -35, -1320;
                 -35, 3, 56;
                 -1320, 56, 2146]
  | .scalRP => !![36, -325, 116;
                  -325, 2965, -1060;
                  116, -1060, 382]
  | .spin32 => !![68]
  | .chair => !![1930]
  | .mono => !![3061]

theorem factors (b : Block) : HasLDL (Z b) := by
  cases b
  case imGram =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0, 0;
               99/901, 1, 0, 0;
               673/901, 47/1912, 1, 0;
               -1308/901, -63/478, -3796/2491, 1],
      ![901, 1912/901, 2491/1912, 2709/2491], ?_⟩
    checkLDL
  case imRP =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0;
               1235/3519, 1, 0;
               -28/153, -3427/4042, 1],
      ![7038, 4042/3519, 13993/4042], ?_⟩
    checkLDL
  case imC2 =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0;
               -120/121, 1],
      ![121, 241/121], ?_⟩
    checkLDL
  case scalH =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0;
               -35/813, 1, 0;
               -440/271, -336/607, 1],
      ![813, 1214/813, 1438/607], ?_⟩
    checkLDL
  case scalRP =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0;
               -325/36, 1, 0;
               29/9, -92/223, 1],
      ![36, 1115/36, 658/223], ?_⟩
    checkLDL
  case spin32 =>
    dsimp only [Z, Block.size]
    refine ⟨!![1],
      ![68], ?_⟩
    checkLDL
  case chair =>
    dsimp only [Z, Block.size]
    refine ⟨!![1],
      ![1930], ?_⟩
    checkLDL
  case mono =>
    dsimp only [Z, Block.size]
    refine ⟨!![1],
      ![3061], ?_⟩
    checkLDL

/-- Exact scaled coefficient vector and finite-volume correction. -/
theorem replay (t : ℝ) (x : Moments) :
    dualValue Z (2416) (-716) 4 4 t x =
      -1697 * x 0 + 10001 * x 1 + 3/2 * x 2 + x 4 - x 5
      -14 * x 6 - 1/2 * x 9 + x 10 - 3061 * t * (x 1 - x 0) := by
  dsimp only [dualValue, pairing, Z, primal, sd₁, sd₂, Block.size]
  simp only [Fin.sum_univ_four, Fin.sum_univ_three, Fin.sum_univ_two, Fin.sum_univ_one]
  simp only [Matrix.of_apply, Matrix.cons_val]
  ring

/-- The sum of absolute residual coefficients is 19 in integer scale. -/
theorem estimate {t : ℝ} {x : Moments} (h : Feasible 4 4 t x) :
    0 ≤ (-1697 : ℝ) + (10001) * x 1 + 19 - 3061 * t * (x 1 - 1) := by
  have hs := dualValue_nonneg factors h (2416) (-716)
  rw [replay, h.one] at hs
  have box (i : Fin 12) := abs_le.mp (h.box i)
  linarith only [hs, (box 2).2, (box 4).2, (box 5).1, (box 6).1,
    (box 9).1, (box 10).2]

end Lower4D4

namespace Lower4D8

/-- Scaled integer matrices in the source block order. -/
def Z : Dual
  | .imGram => !![2555, 463, 1733, -2682;
                  463, 87, 315, -487;
                  1733, 315, 1177, -1820;
                  -2682, -487, -1820, 2819]
  | .imRP => !![9732, 4058, -2289;
                4058, 1693, -955;
                -2289, -955, 542]
  | .imC2 => !![272, -271;
                -271, 272]
  | .scalH => !![1812, -60, -2468;
                 -60, 3, 82;
                 -2468, 82, 3363]
  | .scalRP => !![60, -467, 122;
                  -467, 3670, -964;
                  122, -964, 256]
  | .spin32 => !![11]
  | .chair => !![1801]
  | .mono => !![3734]

theorem factors (b : Block) : HasLDL (Z b) := by
  cases b
  case imGram =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0, 0;
               463/2555, 1, 0, 0;
               1733/2555, 1223/3958, 1, 0;
               -2682/2555, -2519/7916, -2193/4942, 1],
      ![2555, 7916/2555, 2471/1979, 15457/4942], ?_⟩
    checkLDL
  case imRP =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0;
               2029/4866, 1, 0;
               -763/3244, -2649/4456, 1],
      ![9732, 2228/2433, 29371/8912], ?_⟩
    checkLDL
  case imC2 =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0;
               -271/272, 1],
      ![272, 543/272], ?_⟩
    checkLDL
  case scalH =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0;
               -5/151, 1, 0;
               -617/453, 14/51, 1],
      ![1812, 153/151, 73/51], ?_⟩
    checkLDL
  case scalRP =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0;
               -467/60, 1, 0;
               61/30, -866/2111, 1],
      ![60, 2111/60, 4248/2111], ?_⟩
    checkLDL
  case spin32 =>
    dsimp only [Z, Block.size]
    refine ⟨!![1],
      ![11], ?_⟩
    checkLDL
  case chair =>
    dsimp only [Z, Block.size]
    refine ⟨!![1],
      ![1801], ?_⟩
    checkLDL
  case mono =>
    dsimp only [Z, Block.size]
    refine ⟨!![1],
      ![3734], ?_⟩
    checkLDL

/-- Exact scaled coefficient vector and finite-volume correction. -/
theorem replay (t : ℝ) (x : Moments) :
    dualValue Z (2300) (-694) 4 8 t x =
      -1712 * x 0 + 10001 * x 1 - 4 * x 2 - 2 * x 3 + 4 * x 5
      + 9 * x 6 + 8 * x 8 + x 10 - 3734 * t * (x 1 - x 0) := by
  dsimp only [dualValue, pairing, Z, primal, sd₁, sd₂, Block.size]
  simp only [Fin.sum_univ_four, Fin.sum_univ_three, Fin.sum_univ_two, Fin.sum_univ_one]
  simp only [Matrix.of_apply, Matrix.cons_val]
  ring

/-- The sum of absolute residual coefficients is 28 in integer scale. -/
theorem estimate {t : ℝ} {x : Moments} (h : Feasible 4 8 t x) :
    0 ≤ (-1712 : ℝ) + (10001) * x 1 + 28 - 3734 * t * (x 1 - 1) := by
  have hs := dualValue_nonneg factors h (2300) (-694)
  rw [replay, h.one] at hs
  have box (i : Fin 12) := abs_le.mp (h.box i)
  linarith only [hs, (box 2).1, (box 3).1, (box 5).2, (box 6).2,
    (box 8).2, (box 10).2]

end Lower4D8

namespace Lower5D4

/-- Scaled integer matrices in the source block order. -/
def Z : Dual
  | .imGram => !![683, 63, 517, -1061;
                  63, 8, 49, -99;
                  517, 49, 393, -805;
                  -1061, -99, -805, 1652]
  | .imRP => !![6322, 2031, -1042;
                2031, 653, -336;
                -1042, -336, 176]
  | .imC2 => !![89, -88;
                -88, 89]
  | .scalH => !![727, -23, -1153;
                 -23, 2, 36;
                 -1153, 36, 1831]
  | .scalRP => !![27, -280, 91;
                  -280, 3001, -981;
                  91, -981, 325]
  | .spin32 => !![44]
  | .chair => !![1746]
  | .mono => !![3055]

theorem factors (b : Block) : HasLDL (Z b) := by
  cases b
  case imGram =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0, 0;
               63/683, 1, 0, 0;
               517/683, 896/1495, 1, 0;
               -1061/683, -774/1495, -81/59, 1],
      ![683, 1495/683, 1298/1495, 93/59], ?_⟩
    checkLDL
  case imRP =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0;
               2031/6322, 1, 0;
               -521/3161, -1578/661, 1],
      ![6322, 3305/6322, 844/661], ?_⟩
    checkLDL
  case imC2 =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0;
               -88/89, 1],
      ![89, 177/89], ?_⟩
    checkLDL
  case scalH =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0;
               -23/727, 1, 0;
               -1153/727, -347/925, 1],
      ![727, 925/727, 2033/925], ?_⟩
    checkLDL
  case scalRP =>
    dsimp only [Z, Block.size]
    refine ⟨!![1, 0, 0;
               -280/27, 1, 0;
               91/27, -1007/2627, 1],
      ![27, 2627/27, 10507/2627], ?_⟩
    checkLDL
  case spin32 =>
    dsimp only [Z, Block.size]
    refine ⟨!![1],
      ![44], ?_⟩
    checkLDL
  case chair =>
    dsimp only [Z, Block.size]
    refine ⟨!![1],
      ![1746], ?_⟩
    checkLDL
  case mono =>
    dsimp only [Z, Block.size]
    refine ⟨!![1],
      ![3055], ?_⟩
    checkLDL

/-- Exact scaled coefficient vector and finite-volume correction. -/
theorem replay (t : ℝ) (x : Moments) :
    dualValue Z (2417) (-571) 6 4 t x =
      -1376 * x 0 + 10000 * x 1 - 17/6 * x 2 - 2 * x 3 + x 4 + x 5
      + 6 * x 6 + 2 * x 7 + 12 * x 8 + 1/6 * x 9 + 2/3 * x 10 - 3055 * t * (x 1 - x 0) := by
  dsimp only [dualValue, pairing, Z, primal, sd₁, sd₂, Block.size]
  simp only [Fin.sum_univ_four, Fin.sum_univ_three, Fin.sum_univ_two, Fin.sum_univ_one]
  simp only [Matrix.of_apply, Matrix.cons_val]
  ring

/-- The sum of absolute residual coefficients is 83/3 in integer scale. -/
theorem estimate {t : ℝ} {x : Moments} (h : Feasible 6 4 t x) :
    0 ≤ (-1376 : ℝ) + (10000) * x 1 + 83/3 - 3055 * t * (x 1 - 1) := by
  have hs := dualValue_nonneg factors h (2417) (-571)
  rw [replay, h.one] at hs
  have box (i : Fin 12) := abs_le.mp (h.box i)
  linarith only [hs, (box 2).1, (box 3).1, (box 4).2, (box 5).2,
    (box 6).2, (box 7).2, (box 8).2, (box 9).2, (box 10).2]

end Lower5D4

/-- All forty displayed dual matrices are strictly positive definite. -/
theorem positive_duals (b : Block) :
    (Lower4D2.Z b).PosDef ∧ (Upper4D2.Z b).PosDef ∧ (Lower4D4.Z b).PosDef ∧
    (Lower4D8.Z b).PosDef ∧ (Lower5D4.Z b).PosDef :=
  ⟨(Lower4D2.factors b).posDef, (Upper4D2.factors b).posDef, (Lower4D4.factors b).posDef,
    (Lower4D8.factors b).posDef, (Lower5D4.factors b).posDef⟩

/-! ## Plaquette bounds in a subsequential limit (t = 0) -/

theorem limit4D2 {x : Moments} (h : Feasible 4 2 0 x) :
    719/5003 ≤ x 1 ∧ x 1 ≤ 8123/9999 := by
  constructor
  · linarith only [Lower4D2.estimate h]
  · linarith only [Upper4D2.estimate h]

theorem limit4D4 {x : Moments} (h : Feasible 4 4 0 x) :
    1678/10001 ≤ x 1 := by linarith only [Lower4D4.estimate h]

theorem limit4D8 {x : Moments} (h : Feasible 4 8 0 x) :
    1684/10001 ≤ x 1 := by linarith only [Lower4D8.estimate h]

theorem limit5D4 {x : Moments} (h : Feasible 6 4 0 x) :
    809/6000 ≤ x 1 := by linarith only [Lower5D4.estimate h]

/-! ## Finite even cubes -/

theorem cube4D2 {N : ℕ} {x : Moments} (side : 18 ≤ N) (cube : EvenCube N 4 2 x) :
    20365/157453 ≤ x 1 ∧ x 1 ≤ 136665/166681 := by
  have h := cube.2 4 (by norm_num) (by simpa using side)
  constructor
  · linarith only [Lower4D2.estimate h]
  · linarith only [Upper4D2.estimate h]

theorem cube4D4 {N : ℕ} {x : Moments} (side : 18 ≤ N) (cube : EvenCube N 4 4 x) :
    23787/156955 ≤ x 1 := by
  have h := cube.2 4 (by norm_num) (by simpa using side)
  linarith only [Lower4D4.estimate h]

theorem cube4D8 {N : ℕ} {x : Moments} (side : 18 ≤ N) (cube : EvenCube N 4 8 x) :
    11605/78141 ≤ x 1 := by
  have h := cube.2 4 (by norm_num) (by simpa using side)
  linarith only [Lower4D8.estimate h]

theorem cube5D4 {N : ℕ} {x : Moments} (side : 18 ≤ N) (cube : EvenCube N 6 4 x) :
    11111/94167 ≤ x 1 := by
  have h := cube.2 4 (by norm_num) (by simpa using side)
  linarith only [Lower5D4.estimate h]

theorem cube5D4_at34 {N : ℕ} {x : Moments} (side : 34 ≤ N) (cube : EvenCube N 6 4 x) :
    24055/190167 ≤ x 1 := by
  have h := cube.2 5 (by norm_num) (by simpa using side)
  linarith only [Lower5D4.estimate h]

theorem eighth_comparison :
    (1/8 : ℝ) < 20365/157453 ∧ (1/8 : ℝ) < 23787/156955 ∧
    (1/8 : ℝ) < 11605/78141 ∧ (1/8 : ℝ) < 24055/190167 ∧
    (11111/94167 : ℝ) < 1/8 := by norm_num

/-! ## The fixed-exterior WELL, row 1763

The rational action, point and derivatives belong to a different theorem.
Reuse the existing exact data. They have no role in the SDP inequalities. -/
namespace FixedExterior
open WellCert

/-- The eight signed interaction words and twelve fixed linear staple terms. -/
def rationalAction (u : Link → Q ℚ) : ℚ := block staple u

/-- At link l take w²/(w·w), with w the l-th printed rational seed. -/
def criticalPoint (l : Link) : Q ℚ := Q.unitOf (criticalSeed l)

theorem critical_value : physical (point criticalPoint) = (rationalAction criticalPoint : ℝ) :=
  physical_point criticalPoint

theorem local_gradient (l : Link) :
    (staple l).w + (field l).w = strength l * (criticalPoint l).w ∧
    (staple l).x + (field l).x = strength l * (criticalPoint l).x ∧
    (staple l).y + (field l).y = strength l * (criticalPoint l).y ∧
    (staple l).z + (field l).z = strength l * (criticalPoint l).z :=
  local_field_identity l

/-- The fixed-exterior chart spans all 36 real tangent directions. -/
theorem critical_hessian :
    unitState (point criticalPoint) ∧ (∀ i, action.grad i = 0) ∧
    ∀ v : Vec, v ≠ 0 → form (fun i j => (action.hess i j : ℝ)) v < 0 :=
  ⟨admissible_points.1, gradient_zero, negative_hessian⟩

theorem physical_second_derivative (v : Vec) (hv : v ≠ 0) :
    let F := fun t => physical (chart (ray v t))
    HasDerivAt F 0 0 ∧
    HasDerivAt (deriv F) (form (fun i j => (action.hess i j : ℝ)) v) 0 ∧
    deriv (deriv F) 0 < 0 :=
  physical_variations v hv

end FixedExterior
end
end IsoSD

/-! ## Kernel axiom report -/

#print axioms IsoSD.HasLDL.posDef
#print axioms IsoSD.certificate_bounds
#print axioms IsoSD.positive_duals
#print axioms IsoSD.pairing_nonneg
#print axioms IsoSD.dualValue_nonneg
#print axioms IsoSD.Lower4D2.factors
#print axioms IsoSD.Lower4D2.replay
#print axioms IsoSD.Lower4D2.estimate
#print axioms IsoSD.Upper4D2.factors
#print axioms IsoSD.Upper4D2.replay
#print axioms IsoSD.Upper4D2.estimate
#print axioms IsoSD.Lower4D4.factors
#print axioms IsoSD.Lower4D4.replay
#print axioms IsoSD.Lower4D4.estimate
#print axioms IsoSD.Lower4D8.factors
#print axioms IsoSD.Lower4D8.replay
#print axioms IsoSD.Lower4D8.estimate
#print axioms IsoSD.Lower5D4.factors
#print axioms IsoSD.Lower5D4.replay
#print axioms IsoSD.Lower5D4.estimate
#print axioms IsoSD.limit4D2
#print axioms IsoSD.limit4D4
#print axioms IsoSD.limit4D8
#print axioms IsoSD.limit5D4
#print axioms IsoSD.cube4D2
#print axioms IsoSD.cube4D4
#print axioms IsoSD.cube4D8
#print axioms IsoSD.cube5D4
#print axioms IsoSD.cube5D4_at34
#print axioms IsoSD.eighth_comparison
#print axioms IsoSD.FixedExterior.critical_value
#print axioms IsoSD.FixedExterior.local_gradient
#print axioms IsoSD.FixedExterior.critical_hessian
#print axioms IsoSD.FixedExterior.physical_second_derivative
