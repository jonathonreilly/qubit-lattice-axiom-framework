import ChargeBudget

/-! Compare whole envelopes at a fixed physical scale. A pointwise
operator versus vacuum estimate at the same energy is not used. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  {hE : T.IsEnergyMomentumMeasure E} {F : Corners E} (q : Thermal hE F)
  {j D : ℕ} {C M W B : ℝ}

/-- This is the full-space preparation hypothesis, in squared norms.
The constant must be uniform in j. -/
def Prepared (T : HermitianScalarTheory H) (F : Corners E) (D : ℕ) (C : ℝ) : Prop :=
  ∀ j : ℕ, ∀ M : ℝ, 0 ≤ M → (∀ i v, 0 < v →
    ‖F.field v i T.vacuum‖^2 ≤ M * (1 + R j * v)^(2*D)) →
    ∀ v, 0 < v → F.N v ^ 2 ≤ C * M * (1 + R j * v)^(2*D)

def UV (Q : ℝ → ℝ) (D : ℕ) (B : ℝ) : Prop :=
  ∀ t, 0 < t → t ≤ 1 → t^(2*D) * Q t ≤ B

def Cover (Q : ℝ → ℝ) (D j : ℕ) (W : ℝ) : Prop :=
  ∀ t, 0 < t → R j ^ 10 * Q t ≤ W * (max 1 (R j / t))^(2*D)

theorem initial_cover (uv : UV q.Q D B) (j : ℕ) :
    Cover q.Q D j (R j ^ 10 * B) := by
  intro t ht
  rw [mul_assoc]
  apply mul_le_mul_of_nonneg_left _ (pow_pos (R_pos _) 10).le
  rcases le_total t 1 with h|h
  · have p : 1/t ≤ max 1 (R j / t) :=
      (div_le_div_of_nonneg_right (R_ge_one j) ht.le).trans (le_max_right _ _)
    calc
      _ = (t^(2*D) * q.Q t) * (1/t)^(2*D) := by rw [div_pow,one_pow]; field_simp
      _ ≤ _ := mul_le_mul (uv _ ht h) (pow_le_pow_left₀ (by positivity) p _)
        (by positivity) ((mul_nonneg (by positivity) (q.pos t ht)).trans (uv _ ht h))
  · have a : q.Q 1 ≤ B := by simpa using uv 1 zero_lt_one le_rfl
    exact (q.decay 1 t zero_lt_one h).trans (a.trans
      (le_mul_of_one_le_right ((q.pos _ zero_lt_one).trans a) (one_le_pow₀ (le_max_left _ _))))

theorem vacuum_cover (hW : 0 ≤ W) (bound : Cover q.Q D j W) (i : Fin 3)
    (v : ℝ) (hv : 0 < v) :
    ‖F.field v i T.vacuum‖^2 ≤ (Real.exp 1 * W / R j ^ 10) * (1 + R j * v)^(2*D) := by
  have r := R_pos j
  have e := bound (1/v) (by positivity)
  rw [show R j / (1/v) = R j * v by field_simp] at e
  have m : max 1 (R j * v) ≤ 1 + R j * v :=
    max_le (le_add_of_nonneg_right (by positivity)) (le_add_of_nonneg_left zero_le_one)
  have p := e.trans (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) m (2*D)) hW)
  refine (q.vacuum i hv).trans ?_
  rw [div_mul_eq_mul_div,le_div_iff₀ (by positivity)]
  exact le_trans (le_of_eq (by ring))
    ((mul_le_mul_of_nonneg_left p (Real.exp_pos 1).le).trans_eq (by ring))

theorem prepare (hC : 0 ≤ C) (prep : Prepared T F D C) (hW : 0 ≤ W)
    (bound : Cover q.Q D j W) :
    Envelope F D j (Real.sqrt (C * (Real.exp 1 * W / R j^10))) := by
  have r := R_pos j
  have p := prep j (Real.exp 1 * W / R j^10) (by positivity) (vacuum_cover q hW bound)
  intro v hv
  apply (sq_le_sq₀ (norm_nonneg _) (by positivity)).mp
  rw [mul_pow,Real.sq_sqrt (by positivity),← pow_mul,mul_comm D 2]
  exact p v hv

#print axioms initial_cover
#print axioms vacuum_cover
#print axioms prepare
end StressCharge.Wightman
