import PrepareRelative
import PrepareTrade

/-! The index and the bound are chosen before either refinement.
Refinements can be common, or can be selected separately at i and j. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open Smear
variable {A : Axis} {D q : ℕ} (J : Rotation A D) (hd : q+5 ≤ D)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

variable {p} (M : Momentum p) (P : Shape) (L : Mesh) (X : Block L)

def Persistent (q : ℕ) : Prop :=
  ∃ (b : ℕ → ℝ) (c : ℝ), (∀ i, 0 ≤ b i) ∧ 0 < c ∧
    (∀ᶠ j in atTop, ∀ᶠ n in atTop, b j * lag L X n 1 < eighth L X n j) ∧
    ∀ s : ℕ, ∀ᶠ j in atTop, ∃ i, s ≤ i ∧ i < j ∧
      c * discount q ^ (j-(i+1)) ≤ b i * b j ^ q

include hd J curl in
theorem persistent (hq : 0 < q) (low : ¬ Gap A) (g : Grids M P L X)
    (align : Aligned L) : Persistent L X q := by
  obtain ⟨C,hC,h⟩ := relative_floor J curl M P L X (by omega) low g align
  have d := discount_pos q
  have f := floor_pos J
  refine ⟨fun i => critical p i / C,floorW J ^ (q+1) / (discount q * C^(q+1)),
    fun i => div_nonneg (critical_nn p i) hC.le,by positivity,?_,?_⟩
  · filter_upwards [h] with j hj
    filter_upwards [hj] with n hn
    rw [div_mul_eq_mul_div,div_lt_iff₀ hC,mul_comm (eighth _ _ _ _)]
    exact hn
  intro s
  filter_upwards [past_product J hd p curl hq low s] with j hj
  obtain ⟨i,a,b,e⟩ := hj
  refine ⟨i,a,b,?_⟩
  rw [div_pow,div_mul_eq_mul_div,div_mul_div_comm,← pow_succ',
    div_le_div_iff₀ (by positivity) (by positivity)]
  linarith only [mul_le_mul_of_nonneg_right e (pow_pos hC (q+1)).le]

theorem Persistent.product (h : Persistent L X q) :
    ∃ c : ℝ, 0 < c ∧ ∀ s : ℕ, ∀ᶠ j in atTop, ∃ i, s ≤ i ∧ i < j ∧
      ∃ N : ℕ, ∀ n ≥ N, ∀ m ≥ N, c * discount q ^ (j-(i+1)) *
        (lag L X n 1 * lag L X m 1 ^ q) < eighth L X n i * eighth L X m j ^ q := by
  obtain ⟨b,c,bp,cp,r,t⟩ := h
  obtain ⟨u,h⟩ := eventually_atTop.1 r
  refine ⟨c,cp,fun s => ?_⟩
  filter_upwards [t (max s u)] with j hj
  obtain ⟨i,hi,ij,e⟩ := hj
  obtain ⟨N,a⟩ := eventually_atTop.1
    (((h i (by omega)).and (h j (by omega))).and (anchor_nn L X))
  refine ⟨i,by omega,ij,N,fun n hn m hm => ?_⟩
  obtain ⟨⟨x,_⟩,p⟩ := a n hn
  obtain ⟨⟨_,y⟩,r⟩ := a m hm
  apply (mul_le_mul_of_nonneg_right e (mul_nonneg p (pow_nonneg r q))).trans_lt
  rw [mul_mul_mul_comm,← mul_pow]
  have z := mul_nonneg (bp j) r
  exact (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ z y.le q)
    (mul_nonneg (bp i) p)).trans_lt (mul_lt_mul_of_pos_right x (pow_pos (z.trans_lt y) _))

#print axioms persistent
#print axioms Persistent.product
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
