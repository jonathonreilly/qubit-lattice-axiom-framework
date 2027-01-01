import Thermal.LinkCeiling
import Thermal.ChainThermal

/-! The largest one-link conditional information, allowing any list of
unobserved links on the final boundary. Average over the conditioning
variables. No supremum over pinned values is taken. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
open Wilson.Assembly
variable {k : PairFn (Slice R)} {β : ℝ}

def linkValues (k : PairFn (Slice R)) : Set ℝ :=
  {d | d = 0 ∨ ∃ s e, d = linkCost k s e / costMass k}

def signal (k : PairFn (Slice R)) := sSup (linkValues k)

theorem signal_le (hk : StrictAmp k) {d : ℝ} (hd : 0 ≤ d)
    (h : ∀ s e, linkCost k s e ≤ d * costMass k) : signal k ≤ d := by
  refine csSup_le (show (linkValues k).Nonempty from ⟨0,Or.inl rfl⟩) ?_
  rintro a (ha|⟨s,e,rfl⟩)
  · exact ha.le.trans hd
  exact (div_le_iff₀ (cost_pos hk)).mpr (h s e)

theorem signal_bdd (hk : StrictAmp k) (hs : LinkStable β k) : BddAbove (linkValues k) := by
  refine ⟨max 0 (12*β),?_⟩
  rintro a (ha|⟨s,e,rfl⟩)
  · exact ha.le.trans (le_max_left ..)
  exact ((div_le_iff₀ (cost_pos hk)).mpr (linkCost_ceiling s e hk hs)).trans (le_max_right ..)

theorem signal_nonneg (hk : StrictAmp k) (hs : LinkStable β k) : 0 ≤ signal k :=
  le_csSup (signal_bdd hk hs) (show (0:ℝ) ∈ linkValues k from Or.inl rfl)

theorem signal_controls (hk : StrictAmp k) (hs : LinkStable β k) (s : List (Edge R)) :
    mutualCost s k ≤ s.length * (signal k * costMass k) := by
  apply mutual_bound hk
  intro u e
  exact (div_le_iff₀ (cost_pos hk)).mp (le_csSup (signal_bdd hk hs)
    (show linkCost k u e / costMass k ∈ linkValues k from Or.inr ⟨u,e,rfl⟩))

theorem signal_ceiling (hb : 0 < β) (R : Box) (t : ℕ) :
    signal (cylinder β R t) ≤ 12*β :=
  signal_le (cylinder_strict β R t) (by positivity)
    (fun s e => linkCost_ceiling s e (cylinder_strict β R t) (cylinder_stable hb.le t))

theorem signal_row (hk : StrictAmp k) {u : C(Slice R, ℝ)} (hu : ∀ y, 0 < u y)
    {d : ℝ} (hd : 0 ≤ d) (h : ∀ s, chainCost s k (lastWeight u) ≤ d * costMass k) :
    signal k ≤ d := by
  refine signal_le hk hd fun s e => ?_
  have hl := (mutual_le (s ++ [e]) hk hu).trans (h _)
  rw [mutual_step hk] at hl
  exact (le_add_of_nonneg_left (chain_nonneg s hk (last_pos (marginal_pos hk)))).trans hl

theorem signal_thermal (hb : 0 < β) (hv : R.Valid) {t : ℕ} (hn : 3 ≤ 2*(t+1)) :
    signal (cylinder β R t) ≤
      edgeLoss β R * ((torusData β hb).spectrum R).thermal (2*(t+1)) := by
  obtain ⟨x,hx⟩ := chain_thermal hb hv hn
  apply signal_row (cylinder_strict β R t) (u := rowAt (cylinder β R t) x)
    (fun y => cylinder_strict β R t (x,y))
    (mul_nonneg (by unfold edgeLoss; positivity) (BoxSpectrum.thermal_nonneg _ _))
  rw [cost_eq_Z hb]
  exact hx

#print axioms signal_le
#print axioms signal_bdd
#print axioms signal_nonneg
#print axioms signal_controls
#print axioms signal_ceiling
#print axioms signal_row
#print axioms signal_thermal
end
end GapChain.Thermal
