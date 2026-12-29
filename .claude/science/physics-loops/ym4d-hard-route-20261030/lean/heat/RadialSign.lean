import RadialFloor

/-!
The equality case of the moving sign test. The spin-two mixed moment
is controlled by the other two spin-two moments. This relation and
the radial resolution are additional to the abstract FaceRay.Data.
-/
noncomputable section
open Filter Topology MeasureTheory Real FaceRay FaceEdge
namespace RadialFloor

theorem mixed {β : Type*} [MeasurableSpace β] {μ : Measure β} {s q : β → ℝ}
    (ha : Integrable (fun x => q x ^ 2) μ)
    (hb : Integrable (fun x => s x * q x) μ)
    (hc : Integrable (fun x => s x ^ 2) μ) :
    2 * (∫ x, s x * q x ∂μ) ≤ (∫ x, q x ^ 2 ∂μ) + ∫ x, s x ^ 2 ∂μ := by
  rw [← integral_const_mul, ← integral_add ha hc]
  apply integral_mono (hb.const_mul 2) (ha.add hc)
  intro x
  dsimp
  linarith only [sq_nonneg (s x - q x)]

theorem remainder (u : Shell) {j : ℝ} (hj : 2 ≤ j) (mix : 2*u.B ≤ u.A+u.C) :
    j^2 * (4*u.P + 2*u.Z - u.D + 4*u.V) + 6*u.Z ≥ 5*u.V := by
  have pos : 0 ≤ 4*u.P + 2*u.Z - u.D + 4*u.V := by linarith only [(costs u).2.1]
  have lb := mul_le_mul_of_nonneg_right (show 4 ≤ j^2 by nlinarith) pos
  obtain ⟨a,b,c,d,e,f⟩ := u.pos
  refine le_trans ?_ (add_le_add_left lb (6*u.Z))
  unfold Shell.D Shell.V Shell.P Shell.Z
  linarith only [a,b,d,e,f,mix]

theorem fine_radius {c : ℝ} (hc : 0 < c) (j : ℕ) :
    (j:ℝ)^2 * ((j:ℝ)^2+3/2-c*radius c j) ≤ 9/8 := by
  have root : (c*radius c j)^2 = (j:ℝ)^2*((j:ℝ)^2+3) := by
    rw [radius, mul_div_cancel₀ _ hc.ne',mul_pow,sq_sqrt (by positivity)]
  have a := (window hc j).1
  have b : 0 ≤ (j:ℝ)^2+3/2-c*radius c j := by
    nlinarith only [root, a, sq_nonneg (j:ℝ)]
  linarith only [root, mul_nonneg b
    (show 0 ≤ c*radius c j - (j:ℝ)^2 + 3/2 by linarith)]

variable {ι α : Type*} [MeasurableSpace ι] [MeasurableSpace α] {p : Data α} {c : ℝ}
  (r : Resolution ι p c)
  (mix : ∀ t, 0 < t → 2*(p.u t).B ≤ (p.u t).A+(p.u t).C)

include r mix in
theorem margin (hc : 0 < c) (edge : Edge p c) {j : ℕ} (hj : 2 ≤ j) :
    7/8*(p.u (radius c j)).V ≤ ((j:ℝ)^2+3)^2 * reading p c j := by
  have hj' : (2:ℝ) ≤ j := by exact_mod_cast hj
  have ht : 0 < radius c j := by
    unfold radius
    have : 0 < (j:ℝ) := by linarith
    positivity
  let u := p.u (radius c j)
  have low := mul_le_mul_of_nonneg_left (strengthened r edge ht) (sq_nonneg (j:ℝ))
  have win := mul_le_mul_of_nonneg_right (fine_radius hc j) u.bounds.1
  change 7/8*u.V ≤ ((j:ℝ)^2+3)^2 * pair u j
  rw [identity]
  linarith only [remainder u hj' (mix _ ht),low,win]

include r mix in
theorem strict (hc : 0 < c) (edge : Edge p c) (nz : ∀ t, 0 < t → 0 < (p.u t).V)
    {j : ℕ} (hj : 2 ≤ j) : 0 < reading p c j := by
  have hj' : 0 < (j:ℝ) := by exact_mod_cast (by omega : 0 < j)
  have ht : 0 < radius c j := by unfold radius; positivity
  apply pos_of_mul_pos_right _ (sq_nonneg ((j:ℝ)^2+3))
  exact lt_of_lt_of_le (mul_pos (by norm_num) (nz _ ht)) (margin r mix hc edge hj)

include r mix in
/-- A single fixed calibration. No strict inequality at the edge is needed. -/
theorem dichotomy {κ : Type*} {l : Filter κ} [l.NeBot] {raw : ℕ → κ → ℝ}
    (hc : 0 < c) (nz : ∀ t, 0 < t → 0 < (p.u t).V)
    (matchPair : Matching p c l raw) :
    (Signs l raw ↔ Edge p c) ∧
    (Edge p c → ∀ j, 2 ≤ j → ∀ᶠ i in l, 0 < raw j i) ∧
    (¬ Edge p c → ∀ᶠ j in atTop, ∀ᶠ i in l, raw j i < 0) := by
  have step (edge : Edge p c) (j : ℕ) (hj : 2 ≤ j) : ∀ᶠ i in l, 0 < raw j i := by
    obtain ⟨w,hw⟩ := matchPair
    filter_upwards [(hw j hj).eventually (lt_mem_nhds (strict r mix hc edge nz hj))] with i hi
    exact pos_of_mul_pos_right hi (sq_nonneg _)
  refine ⟨⟨sound p hc matchPair, ?_⟩,step,negative_tail p hc matchPair⟩
  intro edge
  exact ((eventually_ge_atTop 2).mono fun j hj =>
    ((step edge j hj).mono fun i hi => hi.le).frequently).frequently

#print axioms mixed
#print axioms remainder
#print axioms fine_radius
#print axioms margin
#print axioms strict
#print axioms dichotomy
end RadialFloor
