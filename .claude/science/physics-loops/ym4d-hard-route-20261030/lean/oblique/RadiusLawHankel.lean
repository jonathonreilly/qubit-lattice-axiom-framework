import RadiusMeetingSingle
import Mathlib.Analysis.Convex.KreinMilman
import Mathlib.MeasureTheory.Measure.Prokhorov

/-! Bounded positive Hankel kernels on the half-line. Signed forms are decreasing in the time shift, even without continuity. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

structure Good (f : ℝ → ℝ) : Prop where
  range : ∀ x, f x ∈ Set.Icc (0:ℝ) 1
  neg : ∀ x, x < 0 → f x = 0
  gram : ∀ (ι : Type) [Fintype ι] (c s : ι → ℝ), (∀ i, 0 ≤ s i) →
    ∀ t : ℝ, 0 ≤ t → 0 ≤ form c f s t

variable {f : ℝ → ℝ} (p : Good f)
variable {ι : Type} [Fintype ι] (c : ι → ℝ) {s : ι → ℝ} (hs : ∀ i, 0 ≤ s i)
include p hs

theorem chord (x y : ℝ) (a : 0 ≤ x) (b : 0 ≤ y) :
    2 * form c f s ((x+y)/2) ≤ form c f s x + form c f s y := by
  let d := Sum.elim c (fun i => -c i)
  let r := Sum.elim (fun i => s i+x/2) (fun i => s i+y/2)
  have k : ∀ i, 0 ≤ r i := by
    rintro (i|i)
    · exact add_nonneg (hs i) (by positivity)
    exact add_nonneg (hs i) (by positivity)
  have w := p.gram _ d r k 0 le_rfl
  have q (i j : ι) (a b : ℝ) : s i+a/2+(s j+b/2) = s i+s j+(a+b)/2 := by ring
  simp only [form,Fintype.sum_sum_type,d,r,Sum.elim_inl,Sum.elim_inr,add_zero,q,
    add_self_div_two,show (y+x)/2=(x+y)/2 by ring,neg_mul,mul_neg,
    sum_neg_distrib,sum_add_distrib] at w
  unfold form
  linarith only [w]

theorem down {x y : ℝ} (a : 0 ≤ x) (b : x ≤ y) : form c f s y ≤ form c f s x := by
  apply no_growth _ (∑ i, ∑ j, |c i*c j|) _ (chord p c hs) a b
  intro t _
  exact sum_le_sum fun i _ => sum_le_sum fun j _ =>
    (mul_le_mul_of_nonneg_right (le_abs_self _) (p.range _).1).trans
      (mul_le_of_le_one_right (abs_nonneg _) (p.range _).2)

omit hs in
theorem mono {x y : ℝ} (a : 0 ≤ x) (b : x ≤ y) : f y ≤ f x := by
  have z := down p (fun _ : Fin 1 => 1) (s:=fun _ => 0) (fun _ => le_rfl) a b
  simpa [form] using z

#print axioms chord
#print axioms down
#print axioms mono
end ObliqueWilson.Time.Staple.Radius.Channel.Law
