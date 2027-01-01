import Thermal.Additive

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k : PairFn (Slice R)} {d : ℝ}

def twoEnds (k : PairFn (Slice R)) (u v : List (Edge R)) := omitFirst u (hideAll v k)

theorem twoEnds_pos (hk : StrictAmp k) (u v) : StrictAmp (twoEnds k u v) :=
  omitFirst_pos u (hide_positive v hk)

theorem twoEnds_mass (k : PairFn (Slice R)) (u v) :
    costMass (twoEnds k u v) = costMass k := by rw [twoEnds,omitFirst_mass,all_mass]

theorem pair_total (hk : StrictAmp k) (v : List (Edge R)) (e : Edge R)
    {s : List (Edge R)} (hs : ∀ f, f ∈ s)
    (h : ∀ u f w, s = u ++ f :: w → pairCost f e (twoEnds k u v) ≤ d) :
    linkCost k v e ≤ s.length * d := by
  let q := omitFirst s (hideAll v k)
  have hv := hide_positive v hk
  have hq := omitFirst_pos s hv
  have hg := omitFirst_final hs (hideAll v k)
  have hh := pair_prefix_bound s e hv hq hg h
  have hz : linkInformation e q q = 0 := by simp [linkInformation,logDist]
  rw [show omitFirst s (hideAll v k) = q from rfl,hz,add_zero] at hh
  exact (link_minimal e hv (hide_positive v (last_pos (marginal_pos hk))) hq
    (hide_end v (marginal_end k)) (hide_final v (fun _ _ => rfl)) hg).trans hh

theorem pair_le_link (hk : StrictAmp k) (u v : List (Edge R)) (f e : Edge R) :
    pairCost f e (twoEnds k u v) ≤ linkCost k v e := by
  let q := hideAll v (lastWeight (marginal k))
  have hq := hide_positive v (last_pos (marginal_pos hk))
  have hg : finalOnly q := hide_final v (fun _ _ => rfl)
  have he (s : List (Edge R)) {p : PairFn (Slice R)} (hp : StrictAmp p) :
      linkInformation e (omitFirst s p) q ≤ linkInformation e p q := by
    induction s generalizing p with
    | nil => exact le_rfl
    | cons g s ih =>
      rw [pair_step g e hp hq hg]
      exact (ih (front_pos g hp)).trans (le_add_of_nonneg_left (pair_nonneg g e hp))
  have hp := twoEnds_pos hk u v
  refine le_trans ?_ (he u (hide_positive v hk))
  change _ ≤ linkInformation e (twoEnds k u v) (hideAll v (lastWeight (marginal k)))
  rw [pair_step f e hp hq hg]
  exact le_add_of_nonneg_right (link_nonneg e (front_pos f hp) hq)

def FitsPair (k : PairFn (Slice R)) (f e : Edge R) (d : ℝ) :=
  ∃ (hk : StrictAmp k) (a b : PairFn (Slice R)), FixedAt e a ∧ FirstFixed f b ∧
    errorEnergy k (recoupled f e k hk) hk (a+b) ≤ d * costMass k

theorem fits_cost {f e : Edge R} (h : FitsPair k f e d) :
    pairCost f e k ≤ d * costMass k := by
  obtain ⟨hk,a,b,ha,hb,hh⟩ := h
  exact (pair_energy f e hk ha hb).trans hh

#print axioms twoEnds_pos
#print axioms twoEnds_mass
#print axioms pair_total
#print axioms pair_le_link
#print axioms fits_cost
end
end GapChain.Thermal
