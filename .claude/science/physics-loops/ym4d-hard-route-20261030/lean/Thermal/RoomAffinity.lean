import Thermal.RoomLaw

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic Wilson.Assembly ShortSteps
variable {R : Box} {β : ℝ} {t : ℕ} {k : PairFn (Slice R)}

/-- A single bounded statistic. There is no uniform lower bound on
either amplitude needed in the estimate. -/
def roomFraction (k : PairFn (Slice R)) (hk : StrictAmp k) : PairFn (Slice R) :=
  ⟨fun z => k z / (k z + pinRef k z),
    k.continuous.div (k.continuous.add (pinRef k).continuous)
      fun z => (add_pos (hk z) (pin_ref_pos hk z)).ne'⟩

def roomProbe (β : ℝ) (R : Box) (t : ℕ) :=
  roomLift t (roomFraction (cylinder β R t) (cylinder_strict β R t))

theorem room_probe_test (β : ℝ) (R : Box) (t : ℕ) : roomTest (roomProbe β R t) := by
  have hc := pin_ends_cont t R
  have hk := cylinder_strict β R t
  constructor
  · exact (roomFraction _ hk).continuous.comp
      ((hc.comp continuous_fst).fst.prodMk (hc.comp continuous_snd).snd)
  intro z
  let w := ((pinEnds t R z.1).1,(pinEnds t R z.2).2)
  have hp := add_pos (hk w) (pin_ref_pos hk w)
  exact ⟨(div_pos (hk w) hp).le,(div_le_one hp).mpr (le_add_of_nonneg_right (pin_ref_pos hk w).le)⟩

theorem room_overlap_identity (hk : StrictAmp k) :
    weighted k (roomFraction k hk) - weighted (pinRef k) (roomFraction k hk) =
      costMass k - pairingMass k (lastWeight (marginal k)) (firstWeight (pinRoot k)) := by
  unfold weighted costMass mass2 pairingMass
  rw [← integral_sub (ribbon_int (by fun_prop)) (ribbon_int (by fun_prop)),
    ← integral_sub (ribbon_int (by fun_prop)) (ribbon_int (by fun_prop))]
  refine integral_congr_ae (ae_of_all _ fun z => ?_)
  change k z ^ 2 * (k z / (k z + pinRef k z)) - pinRef k z ^ 2 * (k z / (k z + pinRef k z)) =
    k z ^ 2 - k z * pinRef k z
  have hn := (add_pos (hk z) (pin_ref_pos hk z)).ne'
  field_simp
  ring

theorem room_overlap_mass (hk : StrictAmp k) :
    ‖trial (pinRoot k)‖^2 * ‖trial (marginal k)‖^2 = costMass k := by
  rw [← weighted_split]
  exact pin_root_mass hk

theorem room_thermal (hb : 0 < β) (hv : R.Valid) (hn : 3 ≤ period t) :
    Real.sqrt (1 + ((torusData β hb).spectrum R).thermal (period t)) *
      (1 - roomBias β (roomProbe β R t)) ≤ 1 := by
  let K := cylinder β R t
  have hk := cylinder_strict β R t
  rw [roomProbe,room_bias_law hb,room_overlap_identity]
  rw [one_sub_div (cost_pos hk).ne',sub_sub_cancel,← mul_div_assoc,div_le_one (cost_pos hk)]
  exact thermal_overlap hb hv hn (room_overlap_mass hk)

#print axioms room_probe_test
#print axioms room_overlap_identity
#print axioms room_overlap_mass
#print axioms room_thermal
end
end GapChain.Thermal
