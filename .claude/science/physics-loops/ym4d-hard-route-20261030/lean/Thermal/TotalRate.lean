import Thermal.TotalError
import Thermal.PairRate

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
open Wilson.Assembly Filter
variable {β r : ℝ} {t : ℕ}

def TotalTest (β r : ℝ) (t : ℕ) :=
  ∃ (s l : List (Edge (testCube t))) (H : AdditiveFits (testCube t)), FullOrder s ∧ FullOrder l ∧
    AllowedAt s l H ∧ 400 * energySum s l (cylinder_strict β (testCube t) t) H ≤
      Real.exp (-r*period t) * Z β (period t) (testCube t)

theorem total_test (hn : 3 ≤ period t) (h : TotalTest β r t) : BoundaryTest β r := by
  obtain ⟨s,l,H,hs,hl,hh,hb⟩ := h
  have hk := cylinder_strict β (testCube t) t
  exact ⟨t,hn,l,hl.1,_,marginal_pos hk,
    (mul_le_mul_of_nonneg_left (total_lower hs.1 hk hh) (by norm_num : (0:ℝ) ≤ 400)).trans hb⟩

theorem independent_below (hb : 0 < β) (hr : 0 < r) (hd : r < best (torusData β hb)) :
    ∀ᶠ t in atTop, ∀ s l : List (Edge (testCube t)), FullOrder s →
      400 * energySum s l (cylinder_strict β (testCube t) t)
        (independentFit (cylinder_strict β (testCube t) t)) ≤
          Real.exp (-r*period t) * Z β (period t) (testCube t) := by
  obtain ⟨a,ha,ha'⟩ := exists_between hd
  let C := 4*(1+12*β)^2
  have hc : 0 < C := by unfold C; positivity
  filter_upwards [boundary_below hb (hr.trans ha) ha',period_large.eventually
    (absorb (sub_pos.mpr ha) C 0)] with t ht hu
  rw [pow_zero,mul_one] at hu
  intro s l hs
  obtain ⟨x,hx⟩ := ht
  let k := cylinder β (testCube t) t
  have hk := cylinder_strict β (testCube t) t
  have he : C * Real.exp (-a*period t) ≤ Real.exp (-r*period t) := by
    rw [show -a*(period t:ℝ) = -(a-r)*period t + -r*period t by ring,Real.exp_add,← mul_assoc]
    exact mul_le_of_le_one_left (Real.exp_pos _).le (by
      linarith only [hu,mul_pos hc (Real.exp_pos (-(a-r)*period t))])
  have hi := (total_upper hs.1 l hb hk (cylinder_stable hb.le t)).trans
    (mul_le_mul_of_nonneg_left (mutual_le l hk (u := rowAt k x) (fun y => hk (x,y))) hc.le)
  have hh : 400 * chainCost l k (lastWeight (rowAt k x)) ≤
      Real.exp (-a*period t) * Z β (period t) (testCube t) := hx _
  have hm : 0 < Z β (period t) (testCube t) := by
    rw [period,← cost_eq_Z hb]
    exact cost_pos hk
  have hr' := mul_le_mul_of_nonneg_left hh hc.le
  have hl := mul_le_mul_of_nonneg_right he hm.le
  change 400 * energySum s l hk (independentFit hk) ≤ _
  change energySum s l hk (independentFit hk) ≤ C * chainCost l k (lastWeight (rowAt k x)) at hi
  linarith only [hi,hr',hl]

theorem total_below (hb : 0 < β) (hr : 0 < r) (hd : r < best (torusData β hb)) :
    ∀ᶠ t in atTop, TotalTest β r t := by
  filter_upwards [independent_below hb hr hd] with t ht
  let s := (Finset.univ : Finset (Edge (testCube t))).toList
  have hs : FullOrder s := ⟨fun f => Finset.mem_toList.mpr (Finset.mem_univ f),by simp [s]⟩
  exact ⟨s,s,_,hs,hs,independent_allowed s s _,ht s s hs⟩

#print axioms total_test
#print axioms independent_below
#print axioms total_below
end
end GapChain.Thermal
