import FaceEdge

/-!
Pass signs between the unnormalised product and the calibrated spectral
law. The threshold comparison in the last result is a physical input.
-/
noncomputable section
open Filter Topology MeasureTheory Real FaceRay
namespace FaceEdge

variable {α ι : Type*} [MeasurableSpace α] (p : Data α)
  {c : ℝ} {l : Filter ι} {raw : ℕ → ι → ℝ}

/-- The ordered limit can be taken separately at every integer placement.
j = 0 and j = 1 need no matching because the geometry degenerates there. -/
def Matching (c : ℝ) (l : Filter ι) (raw : ℕ → ι → ℝ) : Prop :=
  ∃ scale : ℕ → ι → ℝ, ∀ j : ℕ, 2 ≤ j →
    Tendsto (fun i => scale j i ^ 2 * raw j i) l (𝓝 (reading p c j))

def Signs (l : Filter ι) (raw : ℕ → ι → ℝ) : Prop :=
  ∃ᶠ j in atTop, ∃ᶠ i in l, 0 ≤ raw j i

theorem sound (hc : 0 < c) (matchPair : Matching p c l raw) (test : Signs l raw) :
    Edge p c := by
  obtain ⟨w, hw⟩ := matchPair
  apply exclude p hc
  unfold Signs at test
  refine (test.and_eventually (eventually_ge_atTop 2)).mono ?_
  rintro j ⟨r,hj⟩
  by_contra! bad
  exact r (((hw j hj).eventually (gt_mem_nhds bad)).mono fun i neg pos =>
    (not_lt.mpr (mul_nonneg (sq_nonneg _) pos)) neg)

theorem strict_tail (hc : 0 < c) (matchPair : Matching p c l raw)
    {m : ℝ} (mc : c < m) (edge : Edge p m)
    (nz : ∀ t, 0 < t → 0 < (p.u t).V) :
    ∀ᶠ j in atTop, ∀ᶠ i in l, 0 < raw j i := by
  obtain ⟨w,hw⟩ := matchPair
  filter_upwards [positive p hc mc edge nz, eventually_ge_atTop 2] with j h hj
  filter_upwards [(hw j hj).eventually (lt_mem_nhds h)] with i sign
  exact pos_of_mul_pos_right sign (sq_nonneg _)

theorem negative_tail (hc : 0 < c) (matchPair : Matching p c l raw)
    (below : ¬ Edge p c) : ∀ᶠ j in atTop, ∀ᶠ i in l, raw j i < 0 := by
  have no : ¬ Signs l raw := fun h => below (sound p hc matchPair h)
  simpa only [Signs, not_frequently, not_le] using no

/-- Exact equivalence for existence of an edge, even if one can only
probe a sequence of positive calibrations tending to zero. -/
theorem criterion [l.NeBot] (cal : ℕ → ℝ) (law : ℕ → ℕ → ι → ℝ)
    (hp : ∀ d, 0 < cal d) (small : ∀ m : ℝ, 0 < m → ∃ d, cal d < m)
    (realizes : ∀ d, Matching p (cal d) l (law d))
    (nz : ∀ t, 0 < t → 0 < (p.u t).V) :
    (∃ d, Signs l (law d)) ↔ ∃ m : ℝ, 0 < m ∧ Edge p m := by
  constructor
  · rintro ⟨d,h⟩
    exact ⟨cal d, hp d, sound p (hp d) (realizes d) h⟩
  · rintro ⟨m,hm,edge⟩
    obtain ⟨d,hd⟩ := small m hm
    exact ⟨d, ((strict_tail p (hp d) (realizes d) hd edge nz).mono
      fun j hj => (hj.mono fun i hi => hi.le).frequently).frequently⟩

/-- Use absence of any V weight strictly below c. An independent
threshold theorem is needed to see the rest of the Hilbert space. -/
theorem gap (hc : 0 < c) (matchPair : Matching p c l raw) (test : Signs l raw)
    (A : StressCharge.Axis)
    (detect : ∀ e ∈ A.energy, 0 < e → ∀ b : ℝ, 2*e < b → ∃ᵐ z ∂p.law.μ, p.law.E z < b) :
    StressCharge.Gap A ∧ ∀ e ∈ A.energy, 0 < e → c/2 ≤ e := by
  have edge := sound p hc matchPair test
  have bound : ∀ e ∈ A.energy, 0 < e → c/2 ≤ e := by
    intro e he h
    by_contra! bad
    exact (detect e he h c (by linarith)) (edge.mono fun z hz => not_lt.mpr hz)
  exact ⟨⟨A.excited, c/2, by positivity, bound⟩, bound⟩

#print axioms sound
#print axioms strict_tail
#print axioms negative_tail
#print axioms criterion
#print axioms gap
end FaceEdge
