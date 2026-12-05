import R2221.StressWord

/-!
# FINISH row 2221: at a fixed spacing the stress field is a release scalar field

For every spacing `a > 0` and compactly supported test `h` there is a C¹ (indeed smooth)
compactly supported test `g`, supported within `a/4` of `supp h`, whose release smeared energy is
the stress difference `Σ_p d_p E_p h(x_p)`. Distinct plaquettes have barycentres at sup-distance
at least `a/2`, so one bump per barycentre separates them.
-/

set_option autoImplicit false
set_option Elab.async false
noncomputable section

open Filter MeasureTheory Set
open scoped BigOperators Topology
open YangMills YangMills.Construction SeparatedTuples
open InfiniteLattice

namespace GapChain.R2221

/-- Number of times axis `i` occurs among the two axes `l, h` of a plaquette. -/
def axisCount (l h i : Fin 4) : ℤ := (if i = l then 1 else 0) + (if i = h then 1 else 0)

theorem axisCount_bound : ∀ l h i : Fin 4, l < h → 0 ≤ axisCount l h i ∧ axisCount l h i ≤ 1 := by
  decide

theorem axes_of_axisCount : ∀ l h l' h' : Fin 4, l < h → l' < h' →
    (∀ i, axisCount l h i = axisCount l' h' i) → l = l' ∧ h = h' := by
  decide

theorem center_apply {a : ℝ} (p : ElementaryPlaquette a) (i : Fin 4) :
    p.center i = (p.corner : AmbientSpace) i + (axisCount p.lowAxis p.highAxis i : ℝ) * (a / 2) := by
  unfold ElementaryPlaquette.center axisCount
  simp only [Pi.add_apply, Pi.single_apply]
  split_ifs <;> push_cast <;> ring

/-- Distinct plaquettes have barycentres at sup-distance at least `a/2`. -/
theorem center_sep {a : ℝ} (ha : 0 < a) (p q : ElementaryPlaquette a) (hpq : p ≠ q) :
    ∃ i, a / 2 ≤ |p.center i - q.center i| := by
  by_contra hcon
  push_neg at hcon
  apply hpq
  obtain ⟨n, hn⟩ := p.corner.2
  obtain ⟨m, hm⟩ := q.corner.2
  have key : ∀ i, n i = m i ∧
      axisCount p.lowAxis p.highAxis i = axisCount q.lowAxis q.highAxis i := by
    intro i
    have h1 := hcon i
    rw [center_apply, center_apply, hn i, hm i] at h1
    have hA := axisCount_bound p.lowAxis p.highAxis i p.lowAxis_lt_highAxis
    have hB := axisCount_bound q.lowAxis q.highAxis i q.lowAxis_lt_highAxis
    set A := axisCount p.lowAxis p.highAxis i
    set B := axisCount q.lowAxis q.highAxis i
    have he : (n i : ℝ) * a + (A : ℝ) * (a / 2) - ((m i : ℝ) * a + (B : ℝ) * (a / 2)) =
        ((2 * (n i - m i) + (A - B) : ℤ) : ℝ) * (a / 2) := by
      push_cast; ring
    rw [he, abs_mul, abs_of_pos (by positivity : (0 : ℝ) < a / 2)] at h1
    have hlt : |((2 * (n i - m i) + (A - B) : ℤ) : ℝ)| < 1 := by
      by_contra hc
      push_neg at hc
      have := mul_le_mul_of_nonneg_right hc (by positivity : (0 : ℝ) ≤ a / 2)
      linarith
    have hz : |2 * (n i - m i) + (A - B)| < 1 := by
      rw [← Int.cast_abs] at hlt
      exact_mod_cast hlt
    rw [abs_lt] at hz
    omega
  have hc : p.corner = q.corner := by
    apply Subtype.ext
    funext i
    rw [hn i, hm i, (key i).1]
  have hax := axes_of_axisCount p.lowAxis p.highAxis q.lowAxis q.highAxis p.lowAxis_lt_highAxis
    q.lowAxis_lt_highAxis (fun i => (key i).2)
  exact ElementaryPlaquette.ext hc hax.1 hax.2

theorem dist_center_ge {a : ℝ} (ha : 0 < a) (p q : ElementaryPlaquette a) (hpq : p ≠ q) :
    a / 2 ≤ dist p.center q.center := by
  obtain ⟨i, hi⟩ := center_sep ha p q hpq
  calc a / 2 ≤ |p.center i - q.center i| := hi
    _ = ‖(p.center - q.center) i‖ := by rw [Pi.sub_apply, Real.norm_eq_abs]
    _ ≤ ‖p.center - q.center‖ := norm_le_pi_norm (p.center - q.center) i
    _ = dist p.center q.center := (dist_eq_norm _ _).symm

/-- **Bridge.** At a fixed spacing the stress difference of `h` is the release smeared energy of
a C¹ compactly supported test `g` supported within `a/4` of the support of `h`. -/
theorem stress_is_scalar_at_spacing {a : ℝ} (ha : 0 < a) (h : RealValued) (hh : HasCompactSupport h) :
    ∃ g : RealValued, IsC1c g ∧ (∀ x ∈ tsupport g, ∃ y ∈ tsupport h, dist x y ≤ a / 4) ∧
      ∀ U : GaugeField a, smearedEnergy g U = labelledEnergy true h U := by
  classical
  let P := (FaceEnergyBounds.finite_setOf_center_mem ha hh.isBounded).toFinset
  let φ (p : ElementaryPlaquette a) : ContDiffBump p.center :=
    ⟨a / 8, a / 4, by positivity, by linarith⟩
  let c (p : ElementaryPlaquette a) : ℝ := planeWeight true p * h p.center
  let g : RealValued := fun x => ∑ p ∈ P, c p * φ p x
  have far (p : ElementaryPlaquette a) (x : AmbientSpace) (hx : a / 4 < dist x p.center) : φ p x = 0 :=
    (φ p).zero_of_le_dist hx.le
  have self (p : ElementaryPlaquette a) : φ p p.center = 1 :=
    (φ p).one_of_mem_closedBall (Metric.mem_closedBall_self (by positivity))
  have hval (q : ElementaryPlaquette a) : g q.center = c q := by
    change ∑ p ∈ P, c p * φ p q.center = c q
    rw [Finset.sum_eq_single q]
    · rw [self, mul_one]
    · intro p _ hpq
      rw [far p q.center (by have := dist_center_ge ha q p (Ne.symm hpq); linarith), mul_zero]
    · intro hq
      have h0 : h q.center = 0 := by
        apply image_eq_zero_of_notMem_tsupport
        intro hm
        exact hq ((Set.Finite.mem_toFinset _).2 hm)
      simp only [c, h0, mul_zero, zero_mul]
  let Kset : Set AmbientSpace := ⋃ p ∈ P, Metric.closedBall p.center (a / 4)
  have hK : IsCompact Kset := P.isCompact_biUnion fun p _ => isCompact_closedBall _ _
  have hout (x : AmbientSpace) (hx : x ∉ Kset) : g x = 0 := by
    apply Finset.sum_eq_zero
    intro p hp
    have hd : a / 4 < dist x p.center := by
      by_contra hle
      push_neg at hle
      exact hx (Set.mem_biUnion hp (Metric.mem_closedBall.2 hle))
    rw [far p x hd, mul_zero]
  have hcd : ContDiff ℝ 1 g :=
    ContDiff.sum fun p _ => contDiff_const.mul (φ p).contDiff
  have hcs : HasCompactSupport g := HasCompactSupport.intro hK hout
  have hsub : tsupport g ⊆ Kset := by
    apply closure_minimal _ hK.isClosed
    intro x hx
    by_contra hn
    exact hx (hout x hn)
  refine ⟨g, ⟨hcd, hcs⟩, fun x hx => ?_, fun U => ?_⟩
  · obtain ⟨p, hp, hxp⟩ := Set.mem_iUnion₂.1 (hsub hx)
    have hp' : p ∈ {q : ElementaryPlaquette a | q.center ∈ tsupport h} := (Set.Finite.mem_toFinset _).1 hp
    exact ⟨p.center, hp', Metric.mem_closedBall.1 hxp⟩
  · exact smearedEnergy_eq_stress_of_interpolates h g (fun q => hval q) U

end GapChain.R2221

#print axioms GapChain.R2221.axisCount_bound
#print axioms GapChain.R2221.axes_of_axisCount
#print axioms GapChain.R2221.center_apply
#print axioms GapChain.R2221.center_sep
#print axioms GapChain.R2221.dist_center_ge
#print axioms GapChain.R2221.stress_is_scalar_at_spacing
