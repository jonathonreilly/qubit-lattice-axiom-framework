import Thermal.RoomWindow

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic Wilson.Assembly ShortSteps Filter
variable {β r : ℝ} {p t k : ℕ}

theorem room_trace_upper (hb : 0 < β) (hs : best (torusData β hb) < roomSpeed k p)
    (hr : r < best (torusData β hb)) :
    ∀ᶠ t in atTop, roomTrace β k p t < Real.exp (-r * period (roomIndex p t)) := by
  obtain ⟨a,ha,hu⟩ := exists_between hr
  filter_upwards [(room_late p).eventually ((wilson_limit hb).eventually (lt_mem_nhds hu)),
    room_window_cost (hu.trans hs),(room_late p).eventually (factor ha)] with t ht hc hf
  let n := period (roomIndex p t)
  obtain ⟨_,h,hp⟩ := room_window hb p t k
  change a < -Real.log (pressure n β) / n at ht
  rw [lt_div_iff₀ (period_pos _)] at ht
  have he : pressure n β < Real.exp (-a*n) := (Real.log_lt_iff_lt_exp hp).mp (by linarith)
  linarith only [h,he,hc,hf,Real.exp_pos (-a*n)]

theorem room_trace_lower (hb : 0 < β) (hs : best (torusData β hb) < roomSpeed k p)
    (hr : best (torusData β hb) < r) :
    ∀ᶠ t in atTop, Real.exp (-r * period (roomIndex p t)) < roomTrace β k p t := by
  obtain ⟨a,ha,hu⟩ := exists_between (lt_min hr hs)
  obtain ⟨har,hak⟩ := lt_min_iff.mp hu
  have ha' := (finite_rate hb).2.1.trans_lt ha
  filter_upwards [(room_late p).eventually ((wilson_limit hb).eventually (gt_mem_nhds ha)),
    room_window_cost hak,(room_late p).eventually (factor har)] with t ht hc hf
  let n := period (roomIndex p t)
  obtain ⟨h,_,hp⟩ := room_window hb p t k
  change -Real.log (pressure n β) / n < a at ht
  rw [div_lt_iff₀ (period_pos _)] at ht
  have he : Real.exp (-a*n) < pressure n β := by
    rw [← Real.lt_log_iff_exp_lt hp]
    linarith only [ht]
  have hu' := room_exp_lower (Real.exp_pos _) (Real.exp_le_one_iff.mpr
    (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr ha'.le) (Nat.cast_nonneg _))) he.le
  linarith only [h,hu',hc,hf,Real.exp_pos (-a*n)]

/-- This exponent is for the uncorrected bias of the wall test.
The limit also applies when the thermal rate is zero. -/
theorem room_trace_limit (hb : 0 < β) (hs : best (torusData β hb) < roomSpeed k p) :
    (∀ᶠ t in atTop, 0 < roomTrace β k p t) ∧
    Tendsto (fun t => -Real.log (roomTrace β k p t) / period (roomIndex p t)) atTop
      (nhds (best (torusData β hb))) := by
  have hp : ∀ᶠ t in atTop, 0 < roomTrace β k p t :=
    (room_trace_lower hb hs (lt_add_one _)).mono fun _ ht => (Real.exp_pos _).trans ht
  refine ⟨hp,tendsto_order.mpr ⟨fun r hr => ?_,fun r hr => ?_⟩⟩
  · filter_upwards [hp,room_trace_upper hb hs hr] with t ht hu
    rw [lt_div_iff₀ (period_pos _)]
    linarith only [(Real.log_lt_iff_lt_exp ht).mpr hu]
  filter_upwards [hp,room_trace_lower hb hs hr] with t ht hu
  rw [div_lt_iff₀ (period_pos _)]
  linarith only [(Real.lt_log_iff_exp_lt ht).mpr hu]

#print axioms room_trace_upper
#print axioms room_trace_lower
#print axioms room_trace_limit
end
end GapChain.Thermal
