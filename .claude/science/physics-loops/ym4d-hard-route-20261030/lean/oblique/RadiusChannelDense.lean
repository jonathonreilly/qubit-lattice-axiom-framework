import RadiusChannelWindow

/-! Extract a subsequence on a countable dense set and approximate any positive interior time by a fixed member of that set. -/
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

open Averages
def rationals (φ : ℕ → ℕ) := ∀ q : ℚ, 1 < (q:ℝ) →
  ∃ d : ℝ, Tendsto (fun n => reading L (φ n) q) atTop (𝓝 d)

theorem diagonal :
    ∃ φ : ℕ → ℕ, StrictMono φ ∧ rationals L φ := by
  let f (n : ℕ) (q : ℚ) := max 0 (min 1 (reading L n q))
  have h : IsCompact (Set.univ.pi fun _ : ℚ => Set.Icc (0:ℝ) 1) :=
    isCompact_univ_pi (fun _ => isCompact_Icc)
  have b (n : ℕ) : f n ∈ Set.univ.pi fun _ : ℚ => Set.Icc (0:ℝ) 1 :=
    fun _ _ => ⟨le_max_left _ _,max_le zero_le_one (min_le_left _ _)⟩
  obtain ⟨d,_,φ,hφ,t⟩ := h.tendsto_subseq b
  refine ⟨φ,hφ,fun q hq => ⟨d q,(tendsto_pi_nhds.mp t q).congr' ?_⟩⟩
  filter_upwards [hφ.tendsto_atTop.eventually (unit_bound L hq)] with n k
  simp only [Function.comp_apply,f,min_eq_right k.2,max_eq_right k.1]

theorem at_window {x y t : ℝ} (h : 1 < x) (u : x < t) (v : t < y)
    {a : ℕ → ℕ} (p : AtTime L a t) :
    ∀ᶠ n in atTop, stamp L x n ≤ a n ∧ a n ≤ stamp L y n := by
  filter_upwards [earlier L (clock L (one_pos.trans h)) p u,
    earlier L p (clock L (by linarith : 0 < y)) v] with n l w
  exact ⟨l.le,w.le⟩

theorem approximate {t ε : ℝ} (ht : 1 < t) (ep : 0 < ε) :
    ∃ q : ℚ, 1 < (q:ℝ) ∧ ∀ᶠ n in atTop, dist (reading L n t) (reading L n q) < ε := by
  obtain ⟨x,y,h,u,v,w⟩ := window L t ht ep
  obtain ⟨q,l,a⟩ := exists_rat_btwn u
  refine ⟨q,h.trans l,?_⟩
  filter_upwards [at_window L h u v (clock L (one_pos.trans ht)),
    at_window L h l (a.trans v) (clock L (by linarith : 0 < (q:ℝ))),w] with n b c d
  exact d _ _ b.1 b.2 c.1 c.2

#print axioms diagonal
#print axioms at_window
#print axioms approximate
end Channel
end ObliqueWilson.Time.Staple.Radius
