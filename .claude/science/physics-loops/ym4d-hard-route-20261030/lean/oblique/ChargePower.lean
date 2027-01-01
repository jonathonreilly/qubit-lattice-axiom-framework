import ChargeBootstrap

/-! Two ordinary reflected Wilson readings suffice on a subsequence,
with one common finite constant and a degree-dependent exponent.
Neither reading is divided out. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open Smear
variable {A : Axis} {D q : ℕ} (J : Rotation A D) (hd : q+5 ≤ D)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

variable {p} (M : Momentum p) (P : Shape) (L : Mesh) (X : Block L)

def TwoReadings (q : ℕ) : Prop := ∃ C : ℝ, 0 < C ∧
  ∃ᶠ k in atTop, ∃ᶠ n in atTop,
    load q (k+1) * lag L X n (2^(k+1)+1) ≤ C * lag L X n 1

theorem price_penalty (q k : ℕ) :
    load q (k+1) * penalty M P k ≤ Moments.factor * (p.u (1/2)).V := by
  rcases le_total 0 (penalty M P k) with h|h
  · have r : load q (k+1) ≤ R (k+1)^11 :=
      (load_le _ _).trans (pow_le_pow_right₀ (one _) (by decide))
    exact (mul_le_mul_of_nonneg_right r h).trans (bounded_cost M P k)
  · exact (mul_nonpos_of_nonneg_of_nonpos (load_pos _ _).le h).trans
      (mul_nonneg (by unfold Moments.factor; positivity) (p.u _).bounds.1)

theorem finite_transfer (g : Grids M P L X) (align : Aligned L) (h : TwoReadings L X q) :
    ∃ B, ∃ᶠ j in atTop, load q j * value M P j ≤ B := by
  obtain ⟨C,_,ok⟩ := h
  refine ⟨C * signal M P 1 + Moments.factor * (p.u (1/2)).V,?_⟩
  apply (tendsto_add_atTop_nat 1).frequently
  refine (ok.and_eventually ((weights L X M P g).and
    ((tendsto_add_atTop_nat 1).eventually align))).mono ?_
  rintro k ⟨small,⟨w,a,b,c,d⟩,z⟩
  refine le_trans ?_ (add_le_add (le_refl _) (price_penalty M P q k))
  apply le_of_tendsto_of_tendsto_of_frequently
    (c.const_mul _) ((b.const_mul C).add (d.const_mul _))
  refine (small.and_eventually (z.and ((safe L).and (fits_lag L X (2^(k+1)))))).mono ?_
  rintro n ⟨u,y,l,f⟩
  have v := internal L X y l f
  linarith only [mul_le_mul_of_nonneg_left u (a n),mul_le_mul_of_nonneg_left v
    (mul_nonneg (load_pos q (k+1)).le (a n))]

include J hd curl in
theorem gap_of_two (hq : 0 < q) (g : Grids M P L X)
    (align : Aligned L) (h : TwoReadings L X q) : Gap A := by
  obtain ⟨_,e⟩ := finite_transfer M P L X g align h
  exact endpoint_filter J hd curl M P hq e

theorem tenth (j : ℕ) : load 1 j = R j ^ 10 := by
  rw [load,Nat.div_one,← pow_add]

theorem ninth (j : ℕ) : load 2 j ≤ R j ^ 9 := by
  rw [load,show 9 = 8+1 from rfl,pow_add,pow_one]
  apply mul_le_mul_of_nonneg_left _ (pow_pos (R_pos _) _).le
  rw [R,← pow_mul]
  exact mono (by omega)

#print axioms price_penalty
#print axioms finite_transfer
#print axioms gap_of_two
#print axioms tenth
#print axioms ninth
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
