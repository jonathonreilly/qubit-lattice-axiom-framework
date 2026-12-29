import Shell

/-! One scale of the alternating reading. W is the SQUARE of the norm
of the vacuum vector after an energy cut. The implication VT is an
explicit input. Spec is the spectrum of the physical Hamiltonian. -/

open MeasureTheory Set
namespace Separation
noncomputable section

def VT (W : ℝ → ℝ) (Spec : Set ℝ) (n : ℕ) (ε : ℝ) : Prop :=
  ∀ R : ℝ, 0 < R → (∀ E : ℝ, 0 < E → R^8 * W E ≤ ε * (1+R*E)^n) →
    ∀ E ∈ Spec, 0 < E → (2*R)⁻¹ ≤ E

/-- The small energy part. A is a constant in the comparison between
momentum density and energy density. -/
theorem smallCorner (μ : Measure ℝ) [IsLocallyFiniteMeasure μ]
    {A R E u w ε : ℝ} {n : ℕ} (hA : 0 ≤ A) (hR : 0 < R)
    (hE : 0 < E) (heu : E ≤ u) (he : 0 < ε) (hn : 6 ≤ n)
    (shell : w ≤ A * E^6 * light μ E) (paid : A * R^2 * light μ u ≤ ε) :
    R^8 * w ≤ ε * (1+R*E)^n := by
  have inc : light μ E ≤ light μ u := by
    exact measureReal_mono (Icc_subset_Icc le_rfl (by nlinarith : E^2 ≤ u^2))
      isCompact_Icc.measure_lt_top.ne
  calc
    _ ≤ R^8 * (A * E^6 * light μ E) := mul_le_mul_of_nonneg_left shell (by positivity)
    _ = A * R^2 * light μ E * (R*E)^6 := by ring
    _ ≤ ε * (R*E)^6 := mul_le_mul_of_nonneg_right
      ((mul_le_mul_of_nonneg_left inc (by positivity : 0 ≤ A*R^2)).trans paid) (by positivity)
    _ ≤ ε * (1+R*E)^n := by
      apply mul_le_mul_of_nonneg_left _ he.le
      exact (pow_le_pow_left₀ (by positivity : 0 ≤ R*E) (by linarith : R*E ≤ 1+R*E) 6).trans
        (pow_le_pow_right₀ (le_add_of_nonneg_right (by positivity : 0 ≤ R*E)) hn)

theorem largeCorner {R z E w C ε : ℝ} {d m n : ℕ}
    (hr : 1 ≤ R) (hz : 1 ≤ z) (he : 0 < ε) (hE : 0 < E)
    (hC : C * R^8 ≤ ε * z^m) (hn : m + d ≤ n) (hze : z ≤ R*E)
    (growth : w ≤ C * (1+E)^d) :
    R^8 * w ≤ ε * (1+R*E)^n := by
  have cmp : 1 + E ≤ 1 + R*E := by nlinarith
  have z0 : 0 ≤ z := by linarith
  calc
    _ ≤ R^8 * (C * (1+E)^d) := mul_le_mul_of_nonneg_left growth (by positivity)
    _ = C * R^8 * (1+E)^d := by ring
    _ ≤ ε * z^m * (1+E)^d := mul_le_mul_of_nonneg_right hC (by positivity)
    _ ≤ ε * (1+R*E)^m * (1+R*E)^d := by
      have hr0 : 0 < R := by linarith
      gcongr
      linarith
    _ ≤ ε * (1+R*E)^n := by
      rw [mul_assoc, ← pow_add]
      exact mul_le_mul_of_nonneg_left (pow_le_pow_right₀ (by linarith) hn) he.le

/-- A fixed observation with t = z^(2l) puts a lower bound
1/(2 z^(l+1)) on every positive spectral value. -/
theorem oneScale (μ : Measure ℝ) [IsLocallyFiniteMeasure μ]
    {W : ℝ → ℝ} {Spec : Set ℝ} {A C p z ε D : ℝ} {l d n : ℕ}
    (hA : 0 ≤ A) (hp : 1 ≤ p) (hz : 1 ≤ z) (he : 0 < ε)
    (hc : C ≤ ε*z) (hn : 8*(l+1)+1+d ≤ n)
    (vt : VT W Spec n ε)
    (growth : ∀ E, 0 < E → W E ≤ C * (1+E)^d)
    (shell : ∀ E, 0 < E → W E ≤ A * E^6 * light μ E)
    (hi : Integrable (kernel p (z^(2*l))) μ)
    (primary : (∫ s, kernel p (z^(2*l)) s ∂μ) ≤ z^(2*l) * D)
    (test : A * z^(4*l+2) * Real.exp (1+z^(2*l)*p) * D ≤ ε * p^4) :
    ∀ E ∈ Spec, 0 < E → (2*z^(l+1))⁻¹ ≤ E := by
  have z0 : 0 < z := by linarith
  have p0 : 0 < p := by linarith
  let R := z^(l+1)
  let u := (z^l)⁻¹
  have hr : 1 ≤ R := one_le_pow₀ hz
  have r0 : 0 < R := by linarith
  have htu : z^(2*l)*u^2 ≤ 1 := by
    unfold u
    rw [Nat.mul_comm, pow_mul, inv_pow, mul_inv_cancel₀ (by positivity)]
  have a := aliasBound μ hp (by positivity : 0 < z^(2*l)) htu hi primary
  have pay : A * R^2 * light μ u ≤ ε := by
    apply le_of_mul_le_mul_right _ (by positivity : 0 < p^4)
    calc
      _ = A * R^2 * (p^4 * light μ u) := by ring
      _ ≤ A * R^2 * (Real.exp (1+z^(2*l)*p) * (z^(2*l)*D)) :=
        mul_le_mul_of_nonneg_left a (by positivity)
      _ = A * z^(4*l+2) * Real.exp (1+z^(2*l)*p) * D := by
        unfold R
        rw [show 4*l+2 = (l+1)*2 + 2*l by omega, pow_add _ ((l+1)*2), pow_mul _ (l+1)]
        ring
      _ ≤ _ := test
  apply vt R r0
  intro E hE
  rcases le_or_gt E u with lowE|highE
  · exact smallCorner μ hA r0 hE lowE he (by omega) (shell E hE) pay
  · have c : C * R^8 ≤ ε * z^(8*(l+1)+1) := by
      unfold R
      rw [pow_succ _ (8*(l+1)), Nat.mul_comm 8, pow_mul]
      exact (mul_le_mul_of_nonneg_right hc (by positivity : 0 ≤ (z^(l+1))^8)).trans_eq
        (by ring)
    have ru : R*u = z := by
      unfold R u
      rw [pow_succ]
      field_simp
    exact largeCorner hr hz he hE c hn (ru.symm.trans_le (mul_le_mul_of_nonneg_left highE.le r0.le)) (growth E hE)

#print axioms smallCorner
#print axioms largeCorner
#print axioms oneScale
end
end Separation
