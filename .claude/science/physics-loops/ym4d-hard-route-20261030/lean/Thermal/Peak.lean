import Thermal.LinkSignal
import Thermal.BoundaryBelow

/-! A single number for a cylinder on the standard cube. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
open Wilson.Assembly Filter
variable {β r : ℝ} {t : ℕ}

def period (t : ℕ) := 2*(t+1)
def testCube (t : ℕ) := cube (2*period t)
def linkPeak (β : ℝ) (t : ℕ) := signal (cylinder β (testCube t) t)
def linkCount (t : ℕ) : ℝ := Fintype.card (Edge (testCube t))

theorem period_large : Tendsto period atTop atTop :=
  tendsto_atTop.2 fun n => (eventually_ge_atTop n).mono fun t ht => by unfold period; omega

theorem period_pos (t : ℕ) : (0:ℝ) < period t := by unfold period; positivity

theorem linkCount_eq (t : ℕ) : linkCount t = 24*(period t : ℝ)^3 := by
  unfold linkCount testCube
  rw [edge_cube]
  norm_cast

theorem linkCount_pos (t : ℕ) : 0 < linkCount t := by
  rw [linkCount_eq]
  have := period_pos t
  positivity

theorem peak_test (hb : 0 < β) (hn : 3 ≤ period t)
    (hs : 400 * linkCount t * linkPeak β t ≤ Real.exp (-r*period t)) :
    BoundaryTest β r := by
  let B := testCube t
  let k := cylinder β B t
  have hk := cylinder_strict β B t
  let s := (Finset.univ : Finset (Edge B)).toList
  have hl : (s.length : ℝ) = linkCount t := by simp [s,B,linkCount]
  refine ⟨t,hn,s,fun e => Finset.mem_toList.mpr (Finset.mem_univ e),marginal k,marginal_pos hk,?_⟩
  have hh := signal_controls hk (cylinder_stable hb.le t) s
  rw [hl] at hh
  change 400 * mutualCost s k ≤ Real.exp (-r*period t) * Z β (2*(t+1)) B
  rw [← cost_eq_Z hb]
  change 400 * linkCount t * signal k ≤ Real.exp (-r*period t) at hs
  linarith only [hh,mul_le_mul_of_nonneg_right hs (cost_pos hk).le]

theorem peak_lower (hb : 0 < β) (hn : 3 ≤ period t) (hd : best (torusData β hb) < r) :
    Real.exp (-r*period t) < 400 * linkCount t * linkPeak β t := by
  by_contra! h
  exact hd.not_ge (boundary_rate hb ((finite_rate hb).2.1.trans_lt hd) (peak_test hb hn h))

theorem peak_pos (hb : 0 < β) (hn : 3 ≤ period t) : 0 < linkPeak β t := by
  have hh := peak_lower hb hn (lt_add_one (best (torusData β hb)))
  exact pos_of_mul_pos_right ((Real.exp_pos _).trans hh) (by positivity [linkCount_pos t])

theorem peak_below (hb : 0 < β) (hr : 0 < r) (hd : r < best (torusData β hb)) :
    ∀ᶠ t in atTop, 400 * linkPeak β t ≤ Real.exp (-r*period t) := by
  filter_upwards [boundary_below hb hr hd] with t ht
  obtain ⟨x,hx⟩ := ht
  have hk := cylinder_strict β (testCube t) t
  suffices linkPeak β t ≤ Real.exp (-r*period t)/400 by linarith
  apply signal_row hk (u := rowAt (cylinder β (testCube t) t) x)
    (fun y => hk (x,y)) (by positivity)
  intro s
  rw [cost_eq_Z hb]
  unfold testCube period at *
  linarith only [hx s]

#print axioms period_large
#print axioms period_pos
#print axioms linkCount_eq
#print axioms linkCount_pos
#print axioms peak_test
#print axioms peak_lower
#print axioms peak_pos
#print axioms peak_below
end
end GapChain.Thermal
