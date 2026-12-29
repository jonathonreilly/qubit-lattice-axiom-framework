import Mathlib

/-! For a finite positive moment measure on the unit interval, any
sequence between the two bounds of Cuts.sandwich at m=d=1 detects
a support gap. The sequence need not itself be a moment sequence. -/

open MeasureTheory Filter Set
open scoped Topology

namespace TorusRedraw.Spectral
variable (μ : Measure ℝ) [IsFiniteMeasure μ]

noncomputable def moment (k : ℕ) : ℝ := ∫ x, x^k ∂μ

-- The bounds from the one-term window, simplified without division.
structure Bounds (R : ℕ → ℝ) : Prop where
  lo : ∀ k, moment μ k - 3 * moment μ (k+1) + 3 * moment μ (k+2)
      - moment μ (k+3) ≤ R k
  hi : ∀ k, R k ≤ moment μ k - 2 * moment μ (k+1) + moment μ (k+2)

variable {μ} (unit : ∀ᵐ x ∂μ, x ∈ Icc (0 : ℝ) 1)
include unit

private theorem ipow (k : ℕ) : Integrable (fun x : ℝ => x^k) μ := by
  refine (integrable_const (μ := μ) (1 : ℝ)).mono' (by fun_prop) ?_
  filter_upwards [unit] with x hx
  rw [Real.norm_eq_abs, abs_of_nonneg (pow_nonneg hx.1 k)]
  exact pow_le_one₀ hx.1 hx.2

variable {R : ℕ → ℝ}

/-- The forward implication, with a cubic lower bound. -/
theorem of_support (b : Bounds μ R) {r : ℝ} (hr : r < 1)
    (cut : ∀ᵐ x ∂μ, x ≤ r) (k : ℕ) :
    (1-r)^3 * moment μ k ≤ R k := by
  have i := ipow unit
  have i1 : Integrable (fun x => x^k - 3*x^(k+1)) μ :=
    (i k).sub ((i (k+1)).const_mul 3)
  have i2 : Integrable (fun x => x^k - 3*x^(k+1) + 3*x^(k+2)) μ :=
    i1.add ((i (k+2)).const_mul 3)
  refine le_trans ?_ (b.lo k)
  unfold moment
  rw [← integral_const_mul, ← integral_const_mul, ← integral_const_mul,
      ← integral_sub (i k) ((i (k+1)).const_mul 3),
      ← integral_add i1 ((i (k+2)).const_mul 3),
      ← integral_sub i2 (i (k+3))]
  refine integral_mono_ae ((i k).const_mul _) ?_ ?_
  · exact i2.sub (i (k+3))
  filter_upwards [unit, cut] with x hx hxr
  have le := mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ (sub_nonneg.mpr hr.le) (sub_le_sub_left hxr 1) 3)
    (pow_nonneg hx.1 k)
  convert le using 1
  ring

/-- A measured fraction forces a geometric envelope even at one index. -/
theorem envelope (b : Bounds μ R) {ε t : ℝ} (ht : 0 ≤ t)
    {k : ℕ} (paid : ε * moment μ k ≤ R k) :
    (ε - (1-t)^2) * moment μ k ≤ μ.real univ * t^k := by
  have i := ipow unit
  have i1 : Integrable (fun x => x^k - 2*x^(k+1)) μ :=
    (i k).sub ((i (k+1)).const_mul 2)
  have h : moment μ k - 2 * moment μ (k+1) + moment μ (k+2) ≤
      (1-t)^2 * moment μ k + μ.real univ * t^k := by
    unfold moment
    rw [← integral_const_mul, ← integral_const_mul,
      ← integral_sub (i k) ((i (k+1)).const_mul 2),
      ← integral_add i1 (i (k+2)),
      show μ.real univ * t^k = ∫ _ : ℝ, t^k ∂μ by
        rw [integral_const, smul_eq_mul],
      ← integral_add ((i k).const_mul _) (integrable_const _)]
    refine integral_mono_ae (((i k).sub ((i (k+1)).const_mul 2)).add (i (k+2)))
        (((i k).const_mul _).add (integrable_const _)) ?_
    filter_upwards [unit] with x hx
    change x^k - 2*x^(k+1) + x^(k+2) ≤ (1-t)^2 * x^k + t^k
    rw [show x^k - 2*x^(k+1) + x^(k+2) = (1-x)^2 * x^k by ring]
    rcases le_total t x with htx | hxt
    · exact le_add_of_le_of_nonneg (mul_le_mul_of_nonneg_right
        (pow_le_pow_left₀ (sub_nonneg.mpr hx.2) (sub_le_sub_left htx 1) 2)
        (pow_nonneg hx.1 k)) (pow_nonneg ht k)
    · have hsq : (1-x)^2 ≤ 1 :=
        pow_le_one₀ (sub_nonneg.mpr hx.2) (sub_le_self _ hx.1)
      apply le_add_of_nonneg_of_le (mul_nonneg (sq_nonneg _) (pow_nonneg hx.1 k))
      exact (mul_le_of_le_one_left (pow_nonneg hx.1 k) hsq).trans
        (pow_le_pow_left₀ hx.1 hxt k)
  linarith [b.hi k]

omit unit [IsFiniteMeasure μ] in
-- Tangent to the negative power at r, with no division by x.
private theorem tangent {x r : ℝ} (hx : 0 ≤ x) (hr : 0 ≤ r) (m : ℕ) :
    m * (r-x) * x^m ≤ r * (r^m - x^m) := by
  induction m with
  | zero => simp
  | succ m ih =>
    have h : (r-x) * x^(m+1) ≤ (r-x) * r^(m+1) := by
      rcases le_total x r with h | h
      · exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx h _) (sub_nonneg.mpr h)
      · exact mul_le_mul_of_nonpos_left (pow_le_pow_left₀ hr h _) (sub_nonpos.mpr h)
    rw [Nat.cast_succ]
    rw [pow_succ,pow_succ] at h ⊢
    linarith only [h, mul_le_mul_of_nonneg_right ih hx]

omit unit [IsFiniteMeasure μ] in
private theorem tangent_sq {x r δ : ℝ} {m : ℕ}
    (hx : x ∈ Icc (0 : ℝ) 1) (hr : 0 ≤ r) (hd : δ = 1-r)
    (hm : 0 < m) (cut : r ≤ m * δ) :
    m * (1-x)^2 * x^(2*m) ≤ δ*(m*δ-r) * x^(2*m) + δ*r * r^(2*m) := by
  have mp : (0 : ℝ) < m := by exact_mod_cast hm
  have a : m * (1-x) * x^m ≤ (m*δ-r)*x^m + r*r^m := by
    rw [hd]
    linarith only [tangent hx.1 hr m]
  have nonneg : 0 ≤ m * (1-x) * x^m :=
    mul_nonneg (mul_nonneg mp.le (sub_nonneg.mpr hx.2)) (pow_nonneg hx.1 _)
  have c := mul_nonneg (mul_nonneg (sub_nonneg.mpr cut) hr) (sq_nonneg (x^m-r^m))
  apply le_of_mul_le_mul_left _ mp
  rw [Nat.mul_comm 2 m, pow_mul, pow_mul]
  linarith only [pow_le_pow_left₀ nonneg a 2,c]

/-- A single redraw of depth one, with one squared difference, gives a
geometric bound from any earlier age j with a long enough even separation.
The threshold for δ is independent of μ. -/
theorem one_age (b : Bounds μ R) {j m : ℕ} (hm : 0 < m)
    {δ : ℝ} (hd : 0 < δ) (hd' : δ < 1) (cut : 1-δ ≤ m * δ)
    (paid : δ^2 * moment μ (j+2*m) ≤ R (j+2*m)) :
    moment μ (j+2*m) ≤ (1-δ)^(2*m) * moment μ j := by
  let k := j+2*m
  let r := 1-δ
  have hr : 0 < r := sub_pos.mpr hd'
  have i := ipow unit
  have i1 : Integrable (fun x => x^k - 2*x^(k+1)) μ :=
    (i k).sub ((i (k+1)).const_mul 2)
  have i2 : Integrable (fun x => x^k - 2*x^(k+1) + x^(k+2)) μ := i1.add (i (k+2))
  have est : m * (moment μ k - 2*moment μ (k+1) + moment μ (k+2)) ≤
      δ*(m*δ-r)*moment μ k + (δ*r*r^(2*m))*moment μ j := by
    unfold moment
    rw [← integral_const_mul 2, ← integral_sub (i k) ((i (k+1)).const_mul 2),
        ← integral_add i1 (i (k+2)), ← integral_const_mul, ← integral_const_mul,
        ← integral_const_mul, ← integral_add ((i k).const_mul _) ((i j).const_mul _)]
    refine integral_mono_ae (i2.const_mul _) (((i k).const_mul _).add ((i j).const_mul _)) ?_
    filter_upwards [unit] with x hx
    have h := tangent_sq hx hr.le (show δ = 1-r by unfold r; ring) hm cut
    change m * (x^k - 2*x^(k+1) + x^(k+2)) ≤
      δ*(m*δ-r)*x^k + δ*r*r^(2*m)*x^j
    rw [show x^k - 2*x^(k+1) + x^(k+2) = (1-x)^2*x^k by ring,
        show x^k = x^j * x^(2*m) by exact pow_add _ _ _]
    linarith only [mul_le_mul_of_nonneg_right h (pow_nonneg hx.1 j)]
  have a := mul_le_mul_of_nonneg_left (paid.trans (b.hi k)) (Nat.cast_nonneg (α := ℝ) m)
  apply le_of_mul_le_mul_left _ (mul_pos hd hr)
  change δ * r * moment μ k ≤ δ * r * (r^(2*m) * moment μ j)
  linarith only [est,a]

#print axioms one_age

/-- No density or atomicity hypothesis. r is any cut strictly above t. -/
theorem to_support (b : Bounds μ R) {ε t r : ℝ} (ht : 0 ≤ t)
    (htr : t < r) (he : (1-t)^2 < ε)
    (often : ∃ᶠ k in atTop, ε * moment μ k ≤ R k) :
    ∀ᵐ x ∂μ, x ≤ r := by
  let w (x : ℝ) := max (x-r) 0
  have rp : 0 < r := ht.trans_lt htr
  have wpos : ∀ᵐ x ∂μ, 0 ≤ w x := Eventually.of_forall fun _ => le_max_right _ _
  have wle : ∀ x ∈ Icc (0 : ℝ) 1, w x ≤ 1 :=
    fun _ hx => max_le (by linarith [hx.2]) zero_le_one
  have iw : Integrable w μ := by
    refine (integrable_const (μ := μ) (1 : ℝ)).mono' (by unfold w; fun_prop) ?_
    filter_upwards [unit,wpos] with x hx hw
    rw [Real.norm_eq_abs, abs_of_nonneg hw]
    exact wle x hx
  have lb (k : ℕ) : r^k * (∫ x, w x ∂μ) ≤ moment μ k := by
    rw [← integral_const_mul]
    refine integral_mono_ae (iw.const_mul _) (ipow unit k) ?_
    filter_upwards [unit] with x hx
    rcases le_total r x with h | h
    · exact (mul_le_of_le_one_right (pow_nonneg rp.le k) (wle x hx)).trans
        (pow_le_pow_left₀ rp.le h k)
    · simpa [w, max_eq_right (sub_nonpos.mpr h : x-r ≤ 0)]
        using pow_nonneg hx.1 k
  have hz : (∫ x, w x ∂μ) = 0 := by
    refine le_antisymm ?_ (integral_nonneg_of_ae wpos)
    by_contra! pos
    have hp := mul_pos (sub_pos.mpr he) pos
    have lim : Tendsto (fun k : ℕ => μ.real univ * (t/r)^k) atTop (𝓝 0) := by
      simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (div_nonneg ht rp.le)
        ((div_lt_one rp).mpr htr)).const_mul (μ.real univ)
    obtain ⟨k, hk, hsmall⟩ := (often.and_eventually (lim.eventually_lt_const hp)).exists
    rw [div_pow, ← mul_div_assoc, div_lt_iff₀ (pow_pos rp k)] at hsmall
    have lower := mul_le_mul_of_nonneg_left (lb k) (sub_nonneg.mpr he.le)
    have upper := envelope unit b ht hk
    linarith
  have hw := (integral_eq_zero_iff_of_nonneg_ae wpos iw).mp hz
  filter_upwards [hw] with x hx
  have h : w x = 0 := hx
  exact sub_nonpos.mp ((le_max_left (x-r) 0).trans h.le)

theorem criterion (b : Bounds μ R) :
    (∃ r : ℝ, 0 ≤ r ∧ r < 1 ∧ ∀ᵐ x ∂μ, x ≤ r) ↔
    (∃ ε : ℝ, 0 < ε ∧ ∃ᶠ k in atTop, ε * moment μ k ≤ R k) := by
  constructor
  · rintro ⟨r, -, hr, hc⟩
    exact ⟨(1-r)^3, pow_pos (sub_pos.mpr hr) 3,
      (Eventually.of_forall (of_support unit b hr hc)).frequently⟩
  · rintro ⟨ε, he, hf⟩
    let δ := min ε 1 / 4
    have d0 : 0 < δ := by unfold δ; positivity
    have d1 : δ ≤ 1/4 := by unfold δ; linarith [min_le_right ε (1 : ℝ)]
    have de : 4 * δ ≤ ε := by unfold δ; linarith [min_le_left ε (1 : ℝ)]
    refine ⟨1-δ/2, by linarith, by linarith, to_support unit b
      (t := 1-δ) (by linarith) (by linarith) ?_ hf⟩
    nlinarith

#print axioms envelope
#print axioms criterion
#print axioms to_support
end TorusRedraw.Spectral
