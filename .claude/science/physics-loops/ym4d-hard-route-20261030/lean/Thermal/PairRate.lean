import Thermal.PairFit
import Thermal.Prefix

/-! At each of two ordered links, use a separate additive
approximation after integrating the two earlier lists. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
open Wilson.Assembly Filter
variable {β d r : ℝ} {t : ℕ}

def PairTest (β r : ℝ) (t : ℕ) :=
  ∃ s l : List (Edge (testCube t)), FullOrder s ∧ FullOrder l ∧
    ∀ u f w, s = u ++ f :: w → ∀ v e z, l = v ++ e :: z →
      FitsPair (twoEnds (cylinder β (testCube t) t) u v) f e
        (Real.exp (-r*period t) / (400*linkCount t^2))

theorem pair_test (hb : 0 < β) (hn : 3 ≤ period t)
    (h : PairTest β r t) : BoundaryTest β r := by
  obtain ⟨s,l,hs,hl,h⟩ := h
  apply prefix_test hb hn hl
  intro v e z hz
  let k := cylinder β (testCube t) t
  let d := Real.exp (-r*period t)/(400*linkCount t^2)
  have hp : ∀ u f w, s = u ++ f :: w → pairCost f e (twoEnds k u v) ≤ d * costMass k := by
    intro u f w hw
    have hh := fits_cost (h u f w hw v e z hz)
    rw [twoEnds_mass] at hh
    exact hh
  have hh := pair_total (cylinder_strict β (testCube t) t) v e hs.1 hp
  have hc := linkCount_pos t
  have he : (s.length:ℝ) = linkCount t := by rw [hs.2]; rfl
  rw [he] at hh
  refine (mul_le_mul_of_nonneg_left hh (by positivity : 0 ≤ 400 * linkCount t)).trans_eq ?_
  unfold d k
  field_simp

theorem pair_all (hb : 0 < β) (u v : List (Edge (testCube t)))
    (f e : Edge (testCube t)) (h : 4*(1+12*β)^2 * linkPeak β t ≤ d) :
    FitsPair (twoEnds (cylinder β (testCube t) t) u v) f e d := by
  let k := cylinder β (testCube t) t
  have hk := cylinder_strict β (testCube t) t
  have hs := cylinder_stable (R := testCube t) hb.le t
  have hp := twoEnds_pos hk u v
  have hi : pairCost f e (twoEnds k u v) ≤ linkPeak β t * costMass (twoEnds k u v) := by
    rw [twoEnds_mass]
    refine (pair_le_link hk u v f e).trans ?_
    exact (div_le_iff₀ (cost_pos hk)).mp (le_csSup (signal_bdd hk hs)
      (show linkCost k v e / costMass k ∈ linkValues k from Or.inr ⟨v,e,rfl⟩))
  obtain ⟨hp',a,b,ha,hb',hu⟩ := cost_fits hb hp (twoEnds_stable hk hs u v) hi
  exact ⟨hp',a,b,ha,hb',hu.trans (mul_le_mul_of_nonneg_right h (cost_pos hp).le)⟩

theorem pair_below (hb : 0 < β) (hr : 0 < r) (hd : r < best (torusData β hb)) :
    ∀ᶠ t in atTop, PairTest β r t := by
  obtain ⟨a,ha,ha'⟩ := exists_between hd
  let C := 4*(1+12*β)^2*24^2
  filter_upwards [peak_below hb (hr.trans ha) ha',period_large.eventually
    (absorb (sub_pos.mpr ha) C 6)] with t ht hu
  let s := (Finset.univ : Finset (Edge (testCube t))).toList
  have hs : FullOrder s := ⟨fun f => Finset.mem_toList.mpr (Finset.mem_univ f),by simp [s]⟩
  refine ⟨s,s,hs,hs,fun u f _ _ v e _ _ => pair_all hb u v f e ?_⟩
  have hp := linkCount_pos t
  rw [le_div_iff₀ (by positivity)]
  have hc : 0 ≤ C * (period t:ℝ)^6 := by unfold C; positivity
  have he : C * (period t:ℝ)^6 * Real.exp (-a*period t) ≤ Real.exp (-r*period t) := by
    rw [show -a*(period t:ℝ) = -(a-r)*period t + -r*period t by ring,Real.exp_add,← mul_assoc]
    exact mul_le_of_le_one_left (Real.exp_pos _).le (by
      linarith only [hu,mul_nonneg hc (Real.exp_pos (-(a-r)*period t)).le])
  rw [linkCount_eq]
  have hw := (mul_le_mul_of_nonneg_left ht hc).trans he
  unfold C at hw
  linarith only [hw]

theorem pair_iff (hb : 0 < β) (hr : 0 < r) :
    r < best (torusData β hb) ↔ ∃ d t, r < d ∧ 3 ≤ period t ∧ PairTest β d t := by
  constructor
  · intro hd
    obtain ⟨a,ha,ha'⟩ := exists_between hd
    obtain ⟨t,ht,hn⟩ := ((pair_below hb (hr.trans ha) ha').and
      (period_large.eventually (eventually_ge_atTop 3))).exists
    exact ⟨a,t,ha,hn,ht⟩
  · rintro ⟨a,t,ha,hn,ht⟩
    exact ha.trans_le (boundary_rate hb (hr.trans ha) (pair_test hb hn ht))

#print axioms pair_test
#print axioms pair_all
#print axioms pair_below
#print axioms pair_iff
end
end GapChain.Thermal
