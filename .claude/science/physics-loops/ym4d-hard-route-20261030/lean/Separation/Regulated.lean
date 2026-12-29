import Bridge
import Local

/-! All lengths here are in units of the spatial sampling step. We allow
any time delay t > 0. The test only uses finitely many local pairs at
each of arbitrarily large regulators. -/
open Filter Topology MeasureTheory Set
namespace Separation
noncomputable section

variable {N : ℕ → ℕ} {F V : ℕ → ℕ → ℝ} {f : ℕ → ℝ} {B : ℝ}

theorem sampled (ν : Measure ℝ) [IsFiniteMeasure ν] {a : ℝ} {g : ℝ → ℝ}
    (s : Samples ν f a) (hc : ContinuousAt g 0)
    (hm : ∀ᶠ n in atTop, IntegrableOn g (window n) ∧
      (∫ x in window n, g x) ≤ ν.real (window n))
    (size : Tendsto N atTop atTop)
    (hp : ∀ᶠ j in atTop, Polar (N j) (rest (V j)) (rest (F j)) ∧ V j 1 ≤ B)
    (h : ∀ i, Tendsto (fun j => F j i) atTop (𝓝 (f i))) :
    ∃ D, g 0 ≤ D ∧ Tendsto (fun j => axial (F j) (N j + 1)) atTop (𝓝 D) := by
  have ns : Tendsto (fun j => N j + 1) atTop atTop := by
    refine tendsto_atTop.2 fun k => ?_
    filter_upwards [size.eventually (eventually_ge_atTop k)] with j hj
    exact hj.trans (Nat.le_succ _)
  obtain ⟨D,hl,hd,_⟩ := noRate (W := V) (B := B) ns
    (hp.mono fun j hj => ⟨hj.1.mirrors,hj.2⟩) h
  exact ⟨D,local_lower ν s hl hc hm,hd⟩

/-- This upper reading uses only measured entries at the given regulator. -/
def upper (k : ℕ) (c v : ℕ → ℝ) : ℝ := reading k c + 2*v 1/4^k

theorem upper_bound {n : ℕ} {c v : ℕ → ℝ} (h : Polar n (rest v) (rest c))
    (k : ℕ) (hk : k ≤ n) : axial c (n+1) ≤ upper k c v := by
  have a : axial c (n+1) - reading k c ≤ 2 * v 1 / 4^k := by
    refine (le_abs_self _).trans ((le_div_iff₀ (by positivity : 0 < (4:ℝ)^k)).mpr ?_)
    rw [mul_comm]
    exact accelerated h k hk
  unfold upper
  linarith

theorem regulated (μ ν : Measure ℝ) [IsLocallyFiniteMeasure μ] [IsFiniteMeasure ν]
    {W g : ℝ → ℝ} {Spec : Set ℝ} {A C R t z a ε : ℝ} {d m n k : ℕ}
    (hA : 0 ≤ A) (hr : 1 ≤ R) (ht : 0 < t) (hz : 1 ≤ z) (he : 0 < ε)
    (hu : t*(z/R)^2 ≤ 1) (hC : C * R^8 ≤ ε * z^m)
    (hn : 6 ≤ n) (hmd : m + d ≤ n)
    (vt : VT W Spec n ε)
    (growth : ∀ E, 0 < E → W E ≤ C * (1+E)^d)
    (shell : ∀ E, 0 < E → W E ≤ A * E^6 * light μ E)
    (hi : Integrable (kernel Real.pi t) μ)
    (weight : (∫ s, kernel Real.pi t s ∂μ) ≤ t * g 0)
    (s : Samples ν f a) (hc : ContinuousAt g 0)
    (hm : ∀ᶠ n in atTop, IntegrableOn g (window n) ∧
      (∫ x in window n, g x) ≤ ν.real (window n))
    (size : Tendsto N atTop atTop)
    (polar : ∀ᶠ j in atTop, Polar (N j) (rest (V j)) (rest (F j)) ∧ V j 1 ≤ B)
    (h : ∀ i, Tendsto (fun j => F j i) atTop (𝓝 (f i)))
    (test : ∃ᶠ j in atTop, A * R^2 * Real.exp (1+t*Real.pi) *
      (t * upper k (F j) (V j)) ≤ ε * Real.pi^4) :
    ∀ E ∈ Spec, 0 < E → (2*R)⁻¹ ≤ E := by
  obtain ⟨D,gd,hd⟩ := sampled ν s hc hm size polar h
  have r0 : 0 < R := by linarith
  have pay : A * R^2 * light μ (z/R) ≤ ε := by
    apply le_of_mul_le_mul_right _ (by positivity : 0 < Real.pi^4)
    have a := aliasBound μ (by linarith [Real.pi_gt_three] : 1 ≤ Real.pi)
      ht hu hi (weight.trans (mul_le_mul_of_nonneg_left gd ht.le))
    calc
      _ = A * R^2 * (Real.pi^4 * light μ (z/R)) := by ring
      _ ≤ A * R^2 * (Real.exp (1+t*Real.pi) * (t*D)) :=
        mul_le_mul_of_nonneg_left a (by positivity)
      _ = A * R^2 * Real.exp (1+t*Real.pi) * (t*D) := by ring
      _ ≤ _ := by
        apply le_of_tendsto_of_tendsto_of_frequently
          ((hd.const_mul t).const_mul (A*R^2*Real.exp (1+t*Real.pi))) tendsto_const_nhds
        refine (test.and_eventually (polar.and (size.eventually (eventually_ge_atTop k)))).mono ?_
        rintro j ⟨testj, ⟨hj, _⟩, skj⟩
        exact (mul_le_mul_of_nonneg_left
          (mul_le_mul_of_nonneg_left (upper_bound hj k skj) ht.le) (by positivity)).trans testj
  apply vt R r0
  intro E hE
  rcases le_or_gt E (z/R) with lowE|highE
  · exact smallCorner μ hA r0 hE lowE he hn (shell E hE) pay
  · have ze := (div_lt_iff₀ r0).mp highE
    rw [mul_comm] at ze
    exact largeCorner hr hz he hE hC hmd ze.le (growth E hE)

#print axioms sampled
#print axioms upper_bound
#print axioms regulated
end
end Separation
