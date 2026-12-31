import WilsonPlaneLocalGrid

/-! The extra price of restricting the nonlinear trials to a
finite patch tends to zero with the volume limit taken first. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave ObliqueWilson.Time.Dyadic Curvature Response
open StressCharge Wave.Band.Transverse
attribute [local instance] Response.countable Response.prob

def localShortfall (c : Cutoff) (q m : ℕ) :=
  362880 * sample c G 4 + 72 * signal (sample c G) (2^m) -
    measured (probeAt c (patchTrials c q)) (2^m)

variable (c : Cutoff) (w : ℝ) (m : ℕ)

theorem price_bounds (q : ℕ) (h : room c (m+1)) :
    shortfall c ct m ≤ localShortfall c q m ∧
    localShortfall c q m ≤ shortfall c ct m + lossOnGrid c q m := by
  obtain ⟨a,b⟩ := loss_order c q m h
  unfold localShortfall shortfall
  unfold missed lossOnGrid at *
  constructor <;> linarith only [a,b]

theorem uniform_price (grow : 1 < c.L) (bp : 0 < c.beta) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ q : ℕ in atTop, ∀ᶠ j : ℕ in atTop,
    let u := enlarge c j
    0 ≤ w^2 * (localShortfall u q m - shortfall u ct m) ∧
    w^2 * (localShortfall u q m - shortfall u ct m) < ε := by
  filter_upwards [local_grid c m grow bp w ep] with q a
  filter_upwards [a,spacious c grow (m+1)] with j y t
  obtain ⟨u,v⟩ := price_bounds _ m q t
  exact ⟨mul_nonneg (sq_nonneg _) (sub_nonneg.mpr u),
    (mul_le_mul_of_nonneg_left (sub_le_iff_le_add'.mpr v) (sq_nonneg w)).trans_lt y⟩

variable {A : Axis} {d : ℕ} (P : Rotation A d)

def passes (P : Rotation A d) (c : Cutoff) (w : ℝ) (q m r : ℕ) :=
  room c (m+1) ∧ earlier P m r (scaledPair G c w) ∧
    1024^r * (Band.Transverse.factor 8 * (w^2 * localShortfall c q m)) ≤ floorW P

theorem suffices_for_list {q r : ℕ} (a : passes P c w q m r) :
    listTest P ct c w m r := by
  have u := (price_bounds c m q a.1).1
  have t := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left u (sq_nonneg w)) (factor_pos 8).le
  exact ⟨a.1,a.2.1,(mul_le_mul_of_nonneg_left t (by positivity : (0:ℝ) ≤ 1024^r)).trans a.2.2⟩

#print axioms price_bounds
#print axioms uniform_price
#print axioms suffices_for_list
end ObliqueWilson.Time.LocalTrial
