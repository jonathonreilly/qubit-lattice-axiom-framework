import FaceTest

/-!
Heat means and shrinking secants. Only a positive spectral measure
with finite positive-time moments is used. No pole at the edge is assumed.
-/
noncomputable section
open Filter Topology MeasureTheory Real FaceRay FaceEdge
namespace Offset

variable {α : Type*} [MeasurableSpace α] (p : Data α)
def mean (t : ℝ) := CurlRay.moment p.law (log t) / (p.u t).V

def Live := ∀ t, 0 < t → 0 < (p.u t).V

theorem mean_eq (h : Live p) {t : ℝ} (ht : 0 < t) :
    mean p t * (p.u t).V = CurlRay.moment p.law (log t) :=
  div_mul_cancel₀ _ (h t ht).ne'

theorem first (h : Live p) {t : ℝ} (ht : 0 < t) :
    (p.u t).D = t * (mean p t * (p.u t).V) := by
  rw [mean_eq p h ht,p.derivative _ ht]

theorem edge_le (h : Live p) {b t : ℝ} (ht : 0 < t) (edge : Edge p b) :
    b ≤ mean p t := by
  have g := floor_mean p edge ht
  rw [first p h ht, mul_comm b, mul_assoc] at g
  exact le_of_mul_le_mul_right (le_of_mul_le_mul_left g ht) (h _ ht)

theorem frequently_edge (h : Live p) {c : ℝ}
    (hit : ∃ᶠ t in atTop, c ≤ mean p t) : Edge p c := by
  let a := ∫ z, deficit p c z ∂p.law.μ
  have nn : 0 ≤ᵐ[p.law.μ] deficit p c := ae_of_all _ fun _ => le_max_right _ _
  have zero : a = 0 := by
    apply le_antisymm _ (integral_nonneg_of_ae nn)
    by_contra! ap
    let B := exp 4 * (p.u 1).V
    obtain ⟨t,hc,ht,hb⟩ := (hit.and_eventually
      ((eventually_gt_atTop 1).and (eventually_gt_atTop (1+B/a)))).exists
    have pos : 0 < t := by linarith only [ht]
    have g : (c*t-4)*(p.u t).V ≤ (p.u t).D := by
      rw [first p h pos]
      linarith only [mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_right hc (h t pos).le) pos.le, h t pos]
    have bound : (t-1)*a ≤ B := (restrict p ht).trans (budget p ht g)
    exact (not_lt.mpr bound) ((div_lt_iff₀ ap).mp (by linarith only [hb]))
  have z := (integral_eq_zero_iff_of_nonneg_ae nn (finite p c)).mp zero
  filter_upwards [z] with i hi
  change max _ 0 = (0:ℝ) at hi
  exact le_of_mul_le_mul_right (sub_nonpos.mp ((le_max_left _ _).trans hi.le)) (exp_pos _)

/-- The lower support endpoint exists, is attained as an a.e. lower
bound, and is the heat mean limit, even at zero. -/
theorem endpoint (h : Live p) :
    ∃ m : ℝ, 0 ≤ m ∧ IsGreatest {c | Edge p c} m ∧ Tendsto (mean p) atTop (𝓝 m) := by
  let S := {c | Edge p c}
  have z : (0:ℝ) ∈ S := ae_of_all _ p.law.positive
  have b : BddAbove S := ⟨mean p 1,fun _ hx => edge_le p h one_pos hx⟩
  obtain ⟨m,hm⟩ := Real.exists_isLUB ⟨0,z⟩ b
  have lim : Tendsto (mean p) atTop (𝓝 m) := by
    apply tendsto_order.mpr
    constructor
    · intro x hx
      filter_upwards [eventually_gt_atTop (0:ℝ)] with t ht
      exact hx.trans_le (hm.2 (fun _ ge => edge_le p h ht ge))
    · intro x hx
      by_contra! bad
      exact (not_le.mpr hx) (hm.1 (frequently_edge p h bad))
  have attained : Edge p m := by
    have H : ∀ᵐ i ∂p.law.μ, ∀ n : ℕ, m - ((n:ℝ)+1)⁻¹ ≤ p.law.E i := by
      apply ae_all_iff.mpr
      intro n
      apply frequently_edge p h
      exact ((lim.eventually (lt_mem_nhds (show m - ((n:ℝ)+1)⁻¹ < m by
        exact sub_lt_self _ (by positivity)))).mono fun _ hx => hx.le).frequently
    filter_upwards [H] with i hi
    by_contra! less
    obtain ⟨n,hn⟩ := exists_nat_gt (m-p.law.E i)⁻¹
    have hp : 0 < m-p.law.E i := by linarith
    have hc := (inv_lt_comm₀ hp (show 0 < (n:ℝ)+1 by positivity)).mp
      (show (m-p.law.E i)⁻¹ < n+1 by linarith)
    linarith [hi n]
  exact ⟨m,hm.1 z,⟨attained,hm.1⟩,lim⟩

theorem secant (h : Live p) {t u : ℝ} (ht : 0 < t) (hu : 0 < u) :
    (u-t) * mean p u * ((p.u u).V / (p.u t).V) ≤ 1 - (p.u u).V / (p.u t).V ∧
    1 - (p.u u).V / (p.u t).V ≤ (u-t) * mean p t := by
  have x := support p (a := 0) ht hu
  have y := support p (a := 0) hu ht
  rw [← mean_eq p h hu,exp_zero,one_mul,sub_zero,one_mul] at x
  rw [← mean_eq p h ht,exp_zero,one_mul,sub_zero,one_mul] at y
  rw [show 1 - (p.u u).V / (p.u t).V =
    ((p.u t).V - (p.u u).V) / (p.u t).V by rw [sub_div,div_self (h t ht).ne'],
    ← mul_div_assoc, div_le_div_iff_of_pos_right (h t ht), div_le_iff₀ (h t ht)]
  constructor <;> linarith

#print axioms frequently_edge
#print axioms endpoint
#print axioms secant
end Offset
