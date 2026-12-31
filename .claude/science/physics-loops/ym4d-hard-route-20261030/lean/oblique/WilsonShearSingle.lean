import WilsonShearBudget

/-! No comparison at half distance. A single relative Wilson
test on each selected box suffices under the short grid hypothesis
and the continuum data, without assumptions on late matching. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

variable (L : Mesh) (X : Block L)

def Thin : Prop := ∃ᶠ k in atTop, ∃ᶠ n in atTop,
  R (k+1)^11 * lag L X n (2^(k+1)+1) ≤ lag L X n 1

def Single : Prop :=
  ∃ κ : ℝ, 0 < κ ∧ κ < 1 ∧ ∀ b : ℕ, ∃ᶠ n in atTop,
    ∃ m : ℕ, b ≤ m ∧ room L X n m ∧ pass L X n m κ (lag L X n 1)

theorem thin (h : Single L X) : Thin L X := by
  obtain ⟨κ,a,b,q⟩ := h
  have nn : ∀ᶠ n in atTop, 0 ≤ lag L X n 1 := by
    simpa only [← at_scale,pow_zero] using positive L X 0
  apply Eventually.frequently
  filter_upwards [(tendsto_add_atTop_nat 1).eventually (margin a b 0)] with k e
  simp only [mul_zero,add_zero] at e
  refine ((q (2^(k+1)+1)).and_eventually ((safe L).and nn)).mono ?_
  rintro n ⟨⟨m,le,fit,h⟩,lo,p⟩
  have v := chain L X lo a (le_refl _) fit h (Nat.le_add_left 1 (2^(k+1))) le
  rw [Nat.add_sub_cancel] at v
  exact (mul_le_mul_of_nonneg_left v (pow_pos (R_pos _) 11).le).trans
    (by rw [← mul_assoc]; exact mul_le_of_le_one_left p e)

variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)
variable {A : Axis} {D : ℕ} (J : Rotation A D) (hd : 6 ≤ D)

variable (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

theorem from_two_pairs (g : Grids K P L X) (align : Aligned L) (h : Thin L X) :
    ∃ᶠ j in atTop, R j ^ 11 * value K P j ≤
      signal K P 1 + Moments.factor * (p.u (1/2)).V := by
  apply (tendsto_add_atTop_nat 1).frequently
  refine (h.and_eventually ((weights L X K P g).and
    ((tendsto_add_atTop_nat 1).eventually align))).mono ?_
  rintro k ⟨small,⟨w,a,b,c,d⟩,z⟩
  have r := R_pos (k+1)
  refine le_trans ?_ (add_le_add (le_refl _) (bounded_cost K P k))
  apply le_of_tendsto_of_tendsto_of_frequently (c.const_mul _) (b.add (d.const_mul _))
  refine (small.and_eventually (z.and ((safe L).and (fits_lag L X (2^(k+1)))))).mono ?_
  rintro n ⟨u,y,l,f⟩
  have v := internal L X y l f
  linarith only [mul_le_mul_of_nonneg_left u (a n),mul_le_mul_of_nonneg_left v
    (mul_nonneg (pow_pos r 11).le (a n))]

include hd J curl in
theorem gap_of_thin (g : Grids K P L X) (align : Aligned L) (h : Thin L X) : Gap A :=
  sparse_gap K P J hd curl (from_two_pairs L X K P g align h)

include hd J curl in
theorem gap_of_single (g : Grids K P L X) (align : Aligned L) (h : Single L X) : Gap A :=
  gap_of_thin L X K P J hd curl g align (thin L X h)

#print axioms thin
#print axioms from_two_pairs
#print axioms gap_of_thin
#print axioms gap_of_single
end ObliqueWilson.Time.Shear.Probe.LocalTime
