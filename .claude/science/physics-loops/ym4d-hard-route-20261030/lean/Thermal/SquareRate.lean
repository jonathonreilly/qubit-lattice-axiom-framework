import Thermal.SquareGap
import Thermal.SquareReverse
import Thermal.TreeOrder

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
noncomputable section

variable {β r : ℝ} {t : ℕ}

theorem square_rate (hb : 0 < β) (hr : 0 < r) (hn : 800 ≤ period t)
    (hh : squareTestAt β (slack r (period t)) t) : r ≤ best (torusData β hb) := by
  obtain ⟨s,l,hs,hl,he⟩ := hh
  have hw : 3 ≤ 2*period t := by omega
  have hv : (testCube t).Valid := ⟨hw,hw,hw⟩
  have ht : 42 * (torusData β hb).seed (period t) ≤ slack r (period t) :=
    square_trace hb hv (by omega) hs hl (Real.exp_pos _).le (slack_le hr _) he
  by_contra! hh
  obtain ⟨a,ha,hb'⟩ := exists_between hh
  obtain ⟨n,⟨hn',hu⟩,hf⟩ := ((arbitrarily_large _ hr hn ht).and_eventually (factor hb')).exists
  have hs' : slack r n ≤ Real.exp (-r*n) := Real.exp_le_exp.mpr (by linarith)
  have ha' := (finite_rate hb).2.1.trans_lt ha
  exact ha.not_ge (le_csSup (finite_rate hb).1 (show a ∈ rates (torusData β hb) from
    Or.inr ⟨ha',n,hn',by linarith only [hu,hs',hf,Real.exp_pos (-r*n)]⟩))

theorem square_below (hb : 0 < β) (hr : 0 < r) (hd : r < best (torusData β hb)) :
    ∀ᶠ t in atTop, ∀ s l : List (Edge (testCube t)), pointsDown s →
      700 * squareSum s l _ (cylinder_strict β (testCube t) t) ≤
        slack r (period t) * Z β (period t) (testCube t) := by
  obtain ⟨a,ha,ha'⟩ := exists_between hd
  filter_upwards [boundary_below hb (hr.trans ha) ha',period_large.eventually
    (absorb (sub_pos.mpr ha) (Real.exp (4*r)) 0)] with t ht hu
  rw [pow_zero,mul_one] at hu
  have he : 4 * Real.exp (-a*period t) ≤ slack r (period t) := by
    have hw : 4*(Real.exp (4*r)*Real.exp (-(a-r)*period t)) ≤ 1 := by
      linarith only [hu,mul_pos (Real.exp_pos (4*r)) (Real.exp_pos (-(a-r)*period t))]
    refine le_trans ?_ (mul_le_of_le_one_left (Real.exp_pos (-r*((period t:ℝ)+4))).le hw)
    rw [slack,mul_assoc (4:ℝ),← Real.exp_add,← Real.exp_add]
    exact le_of_eq (by congr 2; ring)
  intro s l hs
  obtain ⟨x,hx⟩ := ht
  let k := cylinder β (testCube t) t
  have hk := cylinder_strict β (testCube t) t
  have hh : 400 * chainCost l k (lastWeight (rowAt k x)) ≤
      Real.exp (-a*period t) * Z β (period t) (testCube t) := hx _
  have hi := mutual_le l hk (u := rowAt k x) (fun y => hk (x,y))
  have hm : 0 < Z β (period t) (testCube t) := by
    rw [period,← cost_eq_Z hb]
    exact cost_pos hk
  change 700 * squareSum s l k hk ≤ _
  linarith only [hh,hi,square_upper hs l hk (gauge_front _ _ _),
    mul_le_mul_of_nonneg_right he hm.le,mul_pos (Real.exp_pos (-a*period t)) hm]

theorem square_iff (hb : 0 < β) (hr : 0 < r) :
    r < best (torusData β hb) ↔ ∃ a, r < a ∧
      ∃ t, 800 ≤ period t ∧ squareTestAt β (slack a (period t)) t := by
  constructor
  · intro hd
    obtain ⟨a,ha,ha'⟩ := exists_between hd
    obtain ⟨t,ht,hn⟩ := ((square_below hb (hr.trans ha) ha').and
      (period_large.eventually (eventually_ge_atTop 800))).exists
    have hw : 3 ≤ 2*period t := by omega
    have hv : (testCube t).Valid := ⟨hw,hw,hw⟩
    exact ⟨a,ha,t,hn,_,_,chord_down hv,chord_down hv,ht _ _ (chord_down hv)⟩
  · rintro ⟨a,ha,t,hn,ht⟩
    exact ha.trans_le (square_rate hb (hr.trans ha) hn ht)

#print axioms square_rate
#print axioms square_below
#print axioms square_iff
end
end GapChain.Thermal
