import WilsonPlaneRefine
import WilsonSliceThermalGap

/-!
Only the first separated pairing must stay bounded in physical
units. The thermal cost after rescaling may be linear in length.
The physical limits of the other pairings are not used here.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic
open SlabEnergy

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (unit : G.normalizedRealTrace 1 = 1)
open Wave.Band.Transverse

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)

def bounded_cost :=
  ∃ B : ℝ, 0 ≤ B ∧ ∀ᶠ i in l, ∀ h : 8 ≤ Dyadic.half (u i),
    w i^2 * (quarter (u i) h).cost ct (u i).beta ≤ length (u i) * B

variable (fineMesh : Tendsto (fun i => shell (u i) 0) l atTop)
  (cold : Tendsto (fun i => (u i).beta) l atTop)

include s cy tr unit fineMesh cold in
theorem recovery {m : ℕ} (enough : ∀ᶠ i in l, room (u i) (m+1))
    (bd : bounded_cost ct u l w)
    {A : ℝ} (ap : 0 ≤ A) (first : ∀ᶠ i in l, w i^2 * sample (u i) G 1 ≤ A) :
    Tendsto (fun i => w i^2 * missed (u i) ct m) l (nhds 0) := by
  obtain ⟨B,bp,d⟩ := bd
  apply vanishing_loss ct s cy tr unit u l w fineMesh cold enough
    (show 0 ≤ 16*(index m:ℝ)*B + A by positivity)
  filter_upwards [d,first] with i hi h
  intro x
  exact allowance_le ct x bp h (hi _)

section
open Response
attribute [local instance] Response.countable Response.prob

include fineMesh cold in
theorem recover_matched {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
    (axis : matched p Response.G u l w) (bd : bounded_cost Response.ct u l w)
    {m : ℕ} (enough : ∀ᶠ i in l, room (u i) (m+1)) :
    Tendsto (fun i => w i^2 * missed (u i) Response.ct m) l (nhds 0) := by
  have one : Response.G.normalizedRealTrace 1 = 1 := by
    refine (Overlap.Two.reTrace 1).trans ?_
    change ((1 : Matrix (Fin 2) (Fin 2) ℂ) 0 0).re = 1
    simp
  apply recovery Response.ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide))
    (su_bound 2 (by decide)) one u l w fineMesh cold enough bd
    (add_nonneg (Z_nn p 0) zero_le_one)
  filter_upwards [(axis 0).eventually (gt_mem_nhds (lt_add_one (Z p 0)))] with i hi
  rw [show sample (u i) Response.G 1 = entry (u i) Response.G 0 0 by
    rw [← match_entry,pow_zero],Dyadic.diagonal]
  exact hi.le
end

#print axioms recovery
#print axioms recover_matched
end ObliqueWilson.Time.Curvature
