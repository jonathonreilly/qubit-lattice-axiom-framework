import Thermal.PeakScale

/-! Force a detectable link in any predetermined ordering. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
open Wilson.Assembly
variable {β d : ℝ} {k : PairFn (Slice R)} {t : ℕ}

theorem prefix_total (hk : StrictAmp k) (s : List (Edge R))
    (h : ∀ u e v, s = u ++ e :: v → linkCost k u e ≤ d) :
    mutualCost s k ≤ s.length * d := by
  induction s using List.reverseRecOn with
  | nil => simp [mutualCost,chainCost]
  | append_singleton s e ih =>
    have hs := ih (fun u f v hv => h u f (v ++ [e]) (by simp [hv]))
    have he := h s e [] rfl
    rw [mutual_step hk]
    simp only [List.length_append,List.length_singleton,Nat.cast_add,Nat.cast_one]
    linarith only [hs,he]

def FullOrder (s : List (Edge R)) := (∀ e, e ∈ s) ∧ s.length = Fintype.card (Edge R)

theorem prefix_test (hb : 0 < β) (hn : 3 ≤ period t)
    {s : List (Edge (testCube t))} (hs : FullOrder s)
    (h : ∀ u e v, s = u ++ e :: v →
      400 * linkCount t * linkCost (cylinder β (testCube t) t) u e ≤
        Real.exp (-d*period t) * costMass (cylinder β (testCube t) t)) :
    BoundaryTest β d := by
  let k := cylinder β (testCube t) t
  have hk := cylinder_strict β (testCube t) t
  refine ⟨t,hn,s,hs.1,marginal k,marginal_pos hk,?_⟩
  have hp := linkCount_pos t
  have hh := prefix_total (d := Real.exp (-d*period t)*costMass k/(400*linkCount t)) hk s
    (fun u e v he => (le_div_iff₀ (by positivity)).mpr (by rw [mul_comm]; exact h u e v he))
  have hl : (s.length : ℝ) = linkCount t := by rw [hs.2]; rfl
  rw [hl,show linkCount t * (Real.exp (-d*period t)*costMass k/(400*linkCount t)) =
    Real.exp (-d*period t)*costMass k/400 by field_simp] at hh
  change 400 * mutualCost s k ≤ Real.exp (-d*period t) * Z β (2*(t+1)) (testCube t)
  rw [← cost_eq_Z hb]
  linarith only [hh]

theorem prefix_witness (hb : 0 < β) (hn : 3 ≤ period t)
    (hd : best (torusData β hb) < d) {s : List (Edge (testCube t))} (hs : FullOrder s) :
    ∃ u e v, s = u ++ e :: v ∧
      Real.exp (-d*period t) * costMass (cylinder β (testCube t) t) <
        400 * linkCount t * linkCost (cylinder β (testCube t) t) u e := by
  by_contra! h
  exact hd.not_ge (boundary_rate hb ((finite_rate hb).2.1.trans_lt hd) (prefix_test hb hn hs h))

#print axioms prefix_total
#print axioms prefix_test
#print axioms prefix_witness
end
end GapChain.Thermal
