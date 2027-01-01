import Thermal.PinProduct

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic
variable {R : Box} {β : ℝ} {n t : ℕ}
variable {k : PairFn (Slice R)}
variable {ι : Type} [Fintype ι] {f g : ι → C(Slice R,ℝ)}

def pinLeft (t : ℕ) (f : C(Slice R,ℝ)) (U : Config (sides (t+t+2) R)) :=
  f (pinEnds t R U).1

def pinRight (t : ℕ) (g : C(Slice R,ℝ)) (U : Config (sides (t+t+2) R)) :=
  g (pinEnds t R U).2

theorem pin_left_mean (hb : 0 < β) (t : ℕ) (f : C(Slice R,ℝ)) :
    wilsonMean β (pinLeft t f) =
      weighted (cylinder β R t) (firstWeight f) / costMass (cylinder β R t) :=
  pin_law hb t (firstWeight f)

theorem pin_right_mean (hb : 0 < β) (t : ℕ) (g : C(Slice R,ℝ)) :
    wilsonMean β (pinRight t g) =
      weighted (cylinder β R t) (lastWeight g) / costMass (cylinder β R t) :=
  pin_law hb t (lastWeight g)

theorem pin_independent (hb : 0 < β) (t : ℕ) (δ : ℝ)
    (ht : ∀ x y, ∑ i, f i x * g i y ≤ Real.exp (2*δ) *
      pinLikelihood (cylinder β R t) (cylinder_strict β R t) (x,y)) :
    (∑ i, wilsonMean β (pinLeft t (f i)) * wilsonMean β (pinRight t (g i))) ≤ Real.exp (2*δ) := by
  simp only [pin_left_mean hb,pin_right_mean hb,div_mul_div_comm,← Finset.sum_div,← sq]
  exact (div_le_iff₀ (sq_pos_of_pos (cost_pos (cylinder_strict β R t)))).mpr
    (pin_mass_bound β t δ ht)

theorem pin_mean_pos {N : Sides} (β : ℝ) {a : Config N → ℝ} (ca : Continuous a)
    (pa : ∀ X, 0 < a X) : 0 < wilsonMean β a := by
  have hc : Continuous (fun U => density β U * a U) := (ribbon_density_cont β).mul ca
  exact div_pos (integral_pos_of_integrable_nonneg_nonzero (x := 1) hc (ribbon_int hc)
    (fun X => (mul_pos (Real.exp_pos _) (pa X)).le)
    (mul_pos (Real.exp_pos _) (pa _)).ne') (partition_pos β N)

#print axioms pin_left_mean
#print axioms pin_right_mean
#print axioms pin_independent
#print axioms pin_mean_pos
end
end GapChain.Thermal
