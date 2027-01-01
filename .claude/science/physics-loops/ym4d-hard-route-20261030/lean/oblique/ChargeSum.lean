import ChargeScales

/-! Sum the separated contributions to each ordering of the fields.
The geometric remainder is uniform in the highest intermediate energy. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

local notation "cut" => StressCharge.band

def Envelope (F : Corners E) (D j : ℕ) (V : ℝ) : Prop :=
  ∀ v : ℝ, 0 < v → F.N v ≤ V * (1 + R j * v)^D

def Cost (F : Corners E) (A B : Layer E) (L : ℝ) : Prop :=
  ∀ v : ℝ, 0 < v → ‖A.op v‖ * ‖B.op v‖ ≤ L * F.N v ^ 2

def tailCost (D i : ℕ) (L V : ℝ) : ℝ := 2*L*V^2 * (3^(2*D)/(4^i)^12)
def cap (F : Corners E) (D j i : ℕ) (L V : ℝ) : ℝ :=
  L * F.N (cut j i)^2 + 2 * tailCost D i L V

def ordered (T : HermitianScalarTheory H) (A B : Layer E) (D j i : ℕ)
    (x y : H) (v : ℝ) : ℂ :=
  pair T A B (cut j (i+1)) (radius j i) (order D) x y v

variable {F : Corners E} {A B : Layer E} {D j i : ℕ} {L V : ℝ}
  (hL : 0 ≤ L) (cost : Cost F A B L) (env : Envelope F D j V)

include hE hL cost env in
theorem increment (i n : ℕ) (x y : H) :
    ‖ordered T A B D j i x y (level j i (n+1)) -
        ordered T A B D j i x y (level j i n)‖ ≤
      tailCost D i L V / R n * ‖x‖ * ‖y‖ := by
  have hu := cut_pos j (i+1)
  have h := level_gap j i n
  have t := level_step j i n
  have hv := (hu.trans h).trans_le t
  have m := (cost _ hv).trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (norm_nonneg _) (env _ hv) 2) hL)
  rw [mul_pow, ← pow_mul, mul_comm D 2] at m
  apply (pair_step hE A B hu.le h t (radius_pos j i) (order D) x y).trans
  apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
  apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
  have r := radius_pos j i
  have d := sub_pos.mpr h
  rw [mul_assoc _ ‖A.op _‖]
  apply (mul_le_mul_of_nonneg_left m (by positivity)).trans
  unfold tailCost
  convert mul_le_mul_of_nonneg_left (factor j i n D) (show 0 ≤ 2*L*V^2 by positivity)
    using 1 <;> ring

theorem sum_dyadic {z : ℕ → ℂ} {a c : ℝ} (p : 0 ≤ c) (h : ‖z 0‖ ≤ a)
    (g : ∀ n, ‖z (n+1) - z n‖ ≤ c / R n) (n : ℕ) : ‖z n‖ ≤ a + 2*c := by
  suffices ∀ m, ‖z m‖ + 2*c/R m ≤ a + 2*c from
    (le_add_of_nonneg_right (div_nonneg (by positivity) (R_pos n).le)).trans (this n)
  intro m
  induction m with
  | zero => simpa [R] using h
  | succ m ih =>
    have r := norm_le_norm_sub_add (z (m+1)) (z m)
    rw [R_succ,show 2*c/(2*R m) = c/R m by ring]
    rw [mul_div_assoc] at ih
    linarith [g m]

include hE hL cost env in
theorem ordered_bound (i n : ℕ) (x y : H) :
    ‖ordered T A B D j i x y (level j i n)‖ ≤ cap F D j i L V * ‖x‖ * ‖y‖ := by
  let z := fun m => ordered T A B D j i x y (level j i m)
  have u : ‖z 0‖ ≤ L * F.N (cut j i)^2 * ‖x‖ * ‖y‖ := by
    simp only [z,ordered,level_zero]
    exact (pair_bound hE _ _ _ _ (radius_pos j i) _ _ _).trans
      (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (cost _ (cut_pos j i))
        (norm_nonneg _)) (norm_nonneg _))
  have g : ∀ m, ‖z (m+1) - z m‖ ≤ tailCost D i L V * ‖x‖ * ‖y‖ / R m :=
    fun m => (increment hE hL cost env i m x y).trans_eq (by ring)
  exact (sum_dyadic (by unfold tailCost; positivity) u g n).trans_eq (by unfold cap; ring)

#print axioms increment
#print axioms sum_dyadic
#print axioms ordered_bound
end StressCharge.Wightman
