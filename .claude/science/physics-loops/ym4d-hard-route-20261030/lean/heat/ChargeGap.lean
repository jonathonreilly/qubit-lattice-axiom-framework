import ChargeDetect
import FaceTest

/-!
Proof from the two frequency orders of an implementing local charge.
The test on the unnormalised plaquette pairs enters via FaceEdge.sound.
Locality, implementation and approximation by the stated spectra
remain hypotheses. We use an energy set without an assumed threshold
comparison and without StressCharge.Axis.
-/
noncomputable section
open Real MeasureTheory Filter Topology FaceRay FaceEdge
namespace LocalCharge

variable {α : Type*} [MeasurableSpace α] (p : Data α)

/-- Centered energy density pair in the shell table. -/
def density (s : Shell) := s.a + 2*s.A/3

theorem compare (s : Shell) : density s ≤ s.V := by
  obtain ⟨a,b,c,A,B,C⟩ := s.pos
  unfold density Shell.V
  linarith only [a,b,A,B]

/-- A vacuum frequency e can be used if every interval below a
strictly higher level contributes a positive heat lower bound. -/
def Visible (e : ℝ) : Prop :=
  ∀ u : ℝ, e < u → ∃ K : ℝ, 0 < K ∧
    ∀ t : ℝ, 1 ≤ t → K ≤ exp ((t-1)*u) * density (p.u t)

variable {p} {c e : ℝ}

/-- Sufficient visibility test for a centered energy density represented
by a separate positive measure, on the same normalization as the shells. -/
theorem from_support {β : Type*} [MeasurableSpace β] (q : CurlRay.Spectrum β)
    (heat : ∀ t, 1 ≤ t → density (p.u t) = CurlRay.heat q (log t))
    (he : ∀ u, e < u → ∃ᵐ z ∂q.μ, q.E z < u) : Visible p e := by
  intro u hu
  let f := fun z => max (exp (-1*q.E z) - exp (-u)) 0
  have nn : 0 ≤ᵐ[q.μ] f := ae_of_all _ fun _ => le_max_right _ _
  have h1 := q.finite 1 one_pos
  have hi : Integrable f q.μ := by
    apply h1.mono' ((h1.aestronglyMeasurable.sub
      (aestronglyMeasurable_const (b := exp (-u)))).sup aestronglyMeasurable_const)
    filter_upwards with z
    change ‖f z‖ ≤ exp (-1*q.E z)
    rw [Real.norm_eq_abs, abs_of_nonneg (le_max_right _ _ : 0 ≤ f z)]
    exact max_le (sub_le_self _ (exp_pos _).le) (exp_pos _).le
  refine ⟨∫ z, f z ∂q.μ, ?_, ?_⟩
  · refine lt_of_le_of_ne (integral_nonneg_of_ae nn) ?_
    intro g
    have hz := (integral_eq_zero_iff_of_nonneg_ae nn hi).mp g.symm
    apply he u hu
    filter_upwards [hz] with z h
    change f z = 0 at h
    intro a
    have st : exp (-u) < exp (-1*q.E z) := exp_lt_exp.mpr (by linarith)
    exact (ne_of_gt ((sub_pos.mpr st).trans_le (le_max_left _ _))) h
  intro t ht
  have pt : 0 < t := by linarith
  rw [heat t ht,CurlRay.heat,exp_log pt,← integral_const_mul]
  apply integral_mono hi ((q.finite t pt).const_mul _)
  intro z
  change f z ≤ exp ((t-1)*u) * exp (-t*q.E z)
  rw [← exp_add]
  apply max_le _ (exp_pos _).le
  rcases le_total (q.E z) u with l|l
  · exact (sub_le_self _ (exp_pos _).le).trans (exp_monotone (by nlinarith))
  · exact (sub_nonpos.mpr (exp_monotone (by linarith))).trans (exp_pos _).le

theorem decay (edge : Edge p c) {t : ℝ} (ht : 1 ≤ t) :
    exp ((t-1)*c) * density (p.u t) ≤ (p.u 1).V := by
  have h : 0 < t := by linarith
  apply le_trans (mul_le_mul_of_nonneg_left (compare _) (exp_pos _).le)
  rw [p.heat t h, p.heat 1 one_pos]
  unfold CurlRay.heat
  rw [exp_log h,exp_log one_pos,← integral_const_mul]
  apply integral_mono_ae ((p.law.finite t h).const_mul _) (p.law.finite 1 one_pos)
  filter_upwards [edge] with z hz
  rw [← exp_add]
  exact exp_monotone (by nlinarith)

theorem visible_edge (edge : Edge p c) (he : Visible p e) : c ≤ e := by
  by_contra! bad
  let u := (e+c)/2
  obtain ⟨K,hk,H⟩ := he u (by unfold u; linarith)
  have pos : 0 < (c-u)*K := mul_pos (by unfold u; linarith) hk
  obtain ⟨t,ht⟩ := exists_gt (max 1 ((p.u 1).V / ((c-u)*K) + 1))
  obtain ⟨ht,hbig⟩ := max_lt_iff.mp ht
  have l := mul_le_mul_of_nonneg_left (H t ht.le) (exp_pos ((t-1)*(c-u))).le
  rw [← mul_assoc,← exp_add,show (t-1)*(c-u)+(t-1)*u = (t-1)*c by ring] at l
  have r := mul_le_mul_of_nonneg_right (add_one_le_exp ((t-1)*(c-u))) hk.le
  have a : (p.u 1).V < (t-1)*((c-u)*K) := (div_lt_iff₀ pos).mp (by linarith)
  linarith only [l.trans (decay edge ht.le),r,a,hk]

theorem bp : 0 < b := by norm_num [b,d]

/-- L rescales energies. U bounds the energy of the bra before
rescaling. Widen both frequencies by b/8 for smoothing. -/
def Order (p : Data α) (L U w k : ℝ) : Prop :=
  (∃ r s x y : ℝ, |x| ≤ r ∧ |y| ≤ s ∧ r ≤ L*U ∧
    |w-(r-s)| ≤ b/8 ∧ |k-(x-y)| ≤ b/8) ∨
  (∃ e : ℝ, Visible p e ∧ |w-L*e| ≤ b/8)

theorem order_band {L U w k : ℝ} (edge : Edge p c) (hl : 0 < L)
    (scale : 2*π ≤ L*c) (small : L*U ≤ b/4) (o : Order p L U w k) :
    π ≤ w ∨ w ≤ b - |k| := by
  rcases o with ⟨r,s,x,y,hx,hy,hr,hw,hk⟩ | ⟨e,he,h⟩
  · right
    have kt := abs_add_le (k-(x-y)) (x-y)
    rw [sub_add_cancel] at kt
    linarith only [kt, abs_sub x y, hx,hy,hr,hk,(abs_le.mp hw).2,small,bp]
  · left
    have z := mul_le_mul_of_nonneg_left (visible_edge edge he) hl.le
    have t := (abs_le.mp h).1
    unfold b d at t
    linarith [pi_gt_three]

/-- One observation of a commutator, before frequency exclusion. -/
structure Observation (p : Data α) (L U : ℝ) where
  size : ℕ
  a : Fin size → ℂ
  w : Fin size → ℝ
  k : Fin size → ℝ
  transfer : ∀ i, Order p L U (w i) (k i)

variable {L U : ℝ}

def Observation.read (o : Observation p L U) (j : ℕ) (t : ℝ) :=
  ∑ i, o.a i * Z (o.k i)^j * wave (o.w i) t

/-- A nonzero charge v measured on a fixed word and low-energy
vector. Only approximations on finite time intervals are asked for. -/
def Witness (p : Data α) (L U : ℝ) : Prop :=
  ∃ v : ℂ, v ≠ 0 ∧ ∃ᶠ n : ℕ in atTop,
    ∃ (o : Observation p L U) (ε : ℝ), 0 ≤ ε ∧
      (∑ i, ‖o.a i‖) ≤ (3/2:ℝ)^n ∧ (8*cost)^n * ε ≤ (1/2:ℝ)^n ∧
      (∀ t : ℝ, |t| ≤ n*2048 → ‖o.read 0 t - v‖ ≤ ε) ∧
      (∀ j, n ≤ j → j ≤ n+n → ∀ t : ℝ, |t| ≤ n*2048 → ‖o.read j t‖ ≤ ε)

theorem exclude_soft (edge : Edge p c) (hl : 0 < L) (scale : 2*π ≤ L*c)
    (small : L*U ≤ b/4) (witness : Witness p L U) : False := by
  obtain ⟨v,hv,obs⟩ := witness
  refine hv (vanish (B := fun n => (3/2:ℝ)^n) (R := fun n => (1/2:ℝ)^n) ?_ ?_)
  · simp only [← mul_pow]
    have h := tendsto_pow_atTop_nhds_zero_of_lt_one
      (by norm_num : (0:ℝ) ≤ 1/2 * (3/2)) (by norm_num)
    have g := tendsto_pow_atTop_nhds_zero_of_lt_one
      (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)
    simpa using h.add (g.const_mul 2)
  · refine obs.mono ?_
    rintro n ⟨o,ε,h,hm,hc,h0,hn⟩
    let q : Packet := ⟨o.size,o.a,o.w,o.k,fun i => order_band edge hl scale small (o.transfer i)⟩
    exact ⟨q,ε,h,hm,hc,h0,hn⟩

/-- Each positive spectral point below a cutoff U has a nonzero
translation matrix element detected by some compact word. -/
def LocalLaw (p : Data α) (energy : Set ℝ) : Prop :=
  ∀ L U : ℝ, 0 < L → 0 < U → ∀ e ∈ energy, 0 < e → e < U → Witness p L U

theorem gap_from_sign {ι : Type*} {l : Filter ι} {raw : ℕ → ι → ℝ}
    (hc : 0 < c) (matching : Matching p c l raw) (hits : Signs l raw)
    {energy : Set ℝ} (charge : LocalLaw p energy) (excited : ∃ e ∈ energy, 0 < e) :
    (∃ e ∈ energy, 0 < e) ∧ 0 < b*c/(8*π) ∧
      ∀ e ∈ energy, 0 < e → b*c/(8*π) ≤ e := by
  have h := bp
  have u : 0 < b*c/(8*π) := by positivity
  refine ⟨excited,u,?_⟩
  intro e he hp
  by_contra! low
  have l : 0 < 2*π/c := by positivity
  have t : (2*π/c) * (b*c/(8*π)) = b/4 := by field_simp; norm_num
  exact exclude_soft (sound p hc matching hits) l (div_mul_cancel₀ (2*π) hc.ne').ge
    t.le (charge _ _ l u e he hp low)

#print axioms from_support
#print axioms visible_edge
#print axioms order_band
#print axioms exclude_soft
#print axioms gap_from_sign
end LocalCharge
