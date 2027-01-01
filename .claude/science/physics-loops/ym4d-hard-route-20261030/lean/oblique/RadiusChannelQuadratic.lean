import RadiusChannelMatrix

/-! Take the limit of shifted Gram matrices. Each signed quadratic form is nonnegative and log convex in the positive time shift. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

variable {ι : Type*} [Fintype ι] (c : ι → ℝ) {s : ι → ℝ}

def form (u : ℝ → ℝ) (s : ι → ℝ) (t : ℝ) :=
  ∑ i, ∑ j, (c i * c j) * u (s i + s j + t)

def indices (s : ι → ℝ) (t : ℝ) (n : ℕ) (i : ι) :=
  stamp L (s i + t/2) n

variable (hs : ∀ i, 1/2 < s i) {a b : ℝ}
include hs in
theorem indices_fit (ha : 0 ≤ a) :
    ∀ᶠ n in atTop, fits L n (indices L s a n) := by
  unfold fits
  refine eventually_all.mpr fun i => ?_
  have p : 0 < s i + a/2 := by linarith [hs i]
  filter_upwards [placement L (clock L p) p] with n e
  exact ⟨le_trans (by decide) e.1,e.2⟩

open Averages
variable {φ : ℕ → ℕ} {u : ℝ → ℝ} (inc : StrictMono φ) (lim : realizes L φ u)
include inc lim

include hs
omit inc in
theorem matrix_limit (ha : 0 ≤ a) (hb : 0 ≤ b) :
    Tendsto (fun n => mixed L c (φ n) (indices L s a (φ n)) (indices L s b (φ n)))
      atTop (𝓝 (form c u s ((a+b)/2))) := by
  refine tendsto_finsetSum _ fun i _ => tendsto_finsetSum _ fun j _ => ?_
  have x : 0 < s i + a/2 := by linarith [hs i]
  have y : 0 < s j + b/2 := by linarith [hs j]
  have k := Channel.add L (clock L x) (clock L y)
  rw [show s i+a/2+(s j+b/2) = s i+s j+(a+b)/2 by ring] at k
  exact (lim _ (by linarith [hs i,hs j]) _ k).const_mul _

theorem quadratic (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ form c u s a ∧
    form c u s ((a+b)/2)^2 ≤ form c u s a * form c u s b := by
  have p := matrix_limit L c hs lim ha ha
  have q := matrix_limit L c hs lim hb hb
  rw [add_self_div_two] at p q
  have k := matrix_limit L c hs lim ha hb
  constructor
  · apply ge_of_tendsto p
    filter_upwards [inc.tendsto_atTop.eventually (indices_fit L hs ha),
      inc.tendsto_atTop.eventually (L.fits 1 one_pos)] with n f t
    exact (finite_form L c (le_trans (by decide) t.1) t.2 f f).1
  apply le_of_tendsto_of_tendsto (k.pow 2) (p.mul q)
  filter_upwards [inc.tendsto_atTop.eventually (indices_fit L hs ha),
    inc.tendsto_atTop.eventually (indices_fit L hs hb),
    inc.tendsto_atTop.eventually (L.fits 1 one_pos)] with n f g t
  exact (finite_form L c (le_trans (by decide) t.1) t.2 f g).2

#print axioms indices_fit
#print axioms matrix_limit
#print axioms quadratic
end Channel
end ObliqueWilson.Time.Staple.Radius
