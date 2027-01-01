import PreparePast

/-! Compare the ordinary lag with the continuum sample. The error
here is bounded in units of the tenth power, before taking any
limit in the distance. The lag at separation one is never divided
out. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open Smear
variable {A : Axis} {D q : ℕ} (J : Rotation A D) (hd : q+5 ≤ D)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

variable {p} (M : Momentum p) (P : Shape) (L : Mesh) (X : Block L)

def eighth (n j : ℕ) := R j ^ 8 * lag L X n (2^j+1)

theorem table_upper (g : Grids M P L X) (align : Aligned L) :
    ∀ᶠ j in atTop, ∀ B : ℝ, (∃ᶠ n in atTop, eighth L X n j ≤ B * lag L X n 1) →
      load 1 j * sampleV p j ≤ 16 * (R j^2 * B * signal M P 1 +
        Moments.factor * (p.u (1/2)).V) + 17 := by
  obtain ⟨s,h⟩ := eventually_atTop.1 (weights L X M P g)
  filter_upwards [eventually_ge_atTop (s+1),align,price_error p 1] with j hj z err
  obtain _|k := j
  · omega
  obtain ⟨w,a,b,c,d⟩ := h k (by omega)
  intro B small
  have q : load 1 (k+1) * value M P (k+1) ≤
      R (k+1)^2 * B * signal M P 1 + Moments.factor * (p.u (1/2)).V := by
    refine le_trans ?_ (add_le_add (le_refl _) (price_penalty M P 1 k))
    apply le_of_tendsto_of_tendsto_of_frequently
      (c.const_mul _) ((b.const_mul _).add (d.const_mul _))
    refine (small.and_eventually (z.and ((safe L).and (fits_lag L X (2^(k+1)))))).mono ?_
    rintro n ⟨u,y,l,f⟩
    have v := mul_le_mul_of_nonneg_left (internal L X y l f)
      (mul_nonneg (load_pos 1 (k+1)).le (a n))
    have i := mul_le_mul_of_nonneg_left u (mul_nonneg (sq_nonneg (R (k+1))) (a n))
    simp only [load,Nat.div_one,eighth] at v i ⊢
    linarith only [i,v]
  have r := mul_le_mul_of_nonneg_left (transfer M P (k+1)) (load_pos 1 (k+1)).le
  unfold sampleV
  linarith only [q,r,err]

include J curl in
theorem above_error (d : 6 ≤ D) (low : ¬ Gap A) (B : ℝ) :
    ∀ᶠ j in atTop, B < load 1 j * sampleV p j := by
  by_contra! h
  exact low (endpoint_gap J (q:=1) d p curl one_pos h)

theorem absorb (j : ℕ) (S C : ℝ) (c : 0 < C) (b : 32*K*S ≤ C) :
    16 * (R j^2 * (critical p j / C) * S) ≤ load 1 j * sampleV p j / 2 := by
  have u := mul_le_mul_of_nonneg_right b (mul_nonneg (load_pos 1 j).le
    (show 0 ≤ sampleV p j from (p.u _).bounds.1))
  rw [critical,load,Nat.div_one]
  rw [load,Nat.div_one] at u
  field_simp
  linarith only [u]

#print axioms table_upper
#print axioms above_error
#print axioms absorb
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
