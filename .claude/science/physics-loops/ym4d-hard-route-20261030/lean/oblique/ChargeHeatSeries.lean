import ChargeHeatPrice

/-! A bound uniform in the cutoff. At time t use an initial window
through twice (2D+1)/t, then a geometric series. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman.Pulse

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E} {A : Layer E}
  {u V : ℝ} {x : H} {j D : ℕ}

def readHeat (hE : T.IsEnergyMomentumMeasure E) (F : Corners E) (i : Fin 3)
    (t v : ℝ) := heat hE (F.field v i T.vacuum) t

variable {t : ℝ} (ht : 0 < t) (l : t ≤ 1) (h : Envelope F D 0 V) (i : Fin 3)

include ht in
theorem compare_heat {a b : ℝ} (ha : 0 < a) (hab : a ≤ b) :
    readHeat hE F i t a ≤ readHeat hE F i t b ∧
    readHeat hE F i t b ≤ readHeat hE F i t a + Real.exp (-t*a) *
      ‖F.field b i T.vacuum‖^2 := by
  unfold readHeat
  rw [F.compress a b ha hab,vacuum_low hE ha]
  exact heat_diff hE ht _ a

include h in
theorem vector_estimate (T : HermitianScalarTheory H) {a b : ℝ} (ha : 0 < a)
    (hab : a ≤ b) (hE : T.IsEnergyMomentumMeasure E) :
    ‖F.field a i T.vacuum‖ ≤ V * (1 + b)^D := by
  apply ((F.field a i).le_opNorm _).trans
  rw [T.norm_vacuum,mul_one]
  apply (norm_le_pi_norm (F.field a) i).trans
  apply (increasing hE F a b ha hab).trans
  simpa [R] using h _ (ha.trans_le hab)

include ht l h in
theorem heat_series (n : ℕ) :
    t^(2*D) * readHeat hE F i t (height (base D t) n) +
      2 * limitCost D V / R n ≤ 3 * limitCost D V := by
  have p := base_pos ht D
  have pos : ∀ n, 0 < height (base D t) n := fun n => p.trans (height_gt p n)
  induction n with
  | zero =>
    have b := (trivial_heat hE ht _).trans (pow_le_pow_left₀ (norm_nonneg _)
      (vector_estimate h i T (pos 0) (height_le p 0) hE) 2)
    have a := (mul_le_mul_of_nonneg_left b
      (by positivity : 0 ≤ t^(2*D))).trans (scale_cost ht l D 0 V)
    rw [R,pow_zero,one_pow,mul_one] at a
    rw [R,pow_zero,div_one,readHeat]
    linarith
  | succ n ih =>
    have q := (compare_heat (F := F) hE ht i (pos n) (height_le p n)).2
    have v := vector_estimate h i T (pos (n+1)) le_rfl hE
    have a := q.trans (add_le_add_right (mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (norm_nonneg _) v 2) (Real.exp_pos _).le) _)
    have d := mul_le_mul_of_nonneg_left a (by positivity : 0 ≤ t^(2*D))
    rw [mul_add] at d
    have b := d.trans (add_le_add_right (strip_cost ht l D n V) _)
    rw [R_succ,show 2 * limitCost D V / (2 * R n) = limitCost D V / R n by ring]
    rw [mul_div_assoc] at ih
    linarith

include ht l h in
theorem finite_uv {v : ℝ} (hv : 0 < v) :
    t^(2*D) * readHeat hE F i t v ≤ 3 * limitCost D V := by
  obtain ⟨n,hn⟩ := ((height_limit (base_pos ht D)).eventually (eventually_ge_atTop v)).exists
  have := R_pos n
  have b := mul_le_mul_of_nonneg_left (compare_heat (F := F) hE ht i hv hn).1
    (by positivity : 0 ≤ t^(2*D))
  apply b.trans
  exact (le_add_of_nonneg_right (by unfold limitCost; positivity)).trans
    (heat_series hE ht l h i n)

#print axioms compare_heat
#print axioms vector_estimate
#print axioms heat_series
#print axioms finite_uv
end StressCharge.Wightman.Pulse
