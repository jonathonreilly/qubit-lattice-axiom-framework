import Thermal.RoomSwap
import Thermal.RibbonMean

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides}

def roomIntegral (β : ℝ) (E : Finset (Link N)) (f : Config N → ℝ) (U : Config N) :=
  ∫ Y, density β (roomFill E U Y) * f (roomFill E U Y) ∂haar N

def roomMass (β : ℝ) (E : Finset (Link N)) (U : Config N) :=
  ∫ Y, density β (roomFill E U Y) ∂haar N

def roomMean (β : ℝ) (E : Finset (Link N)) (f : Config N → ℝ) (U : Config N) :=
  roomIntegral β E f U / roomMass β E U

theorem roomFill_fibre_cont (E : Finset (Link N)) (U : Config N) :
    Continuous (roomFill E U) := (roomFill_cont E).comp (continuous_const.prodMk continuous_id)

theorem room_pos (β : ℝ) (E : Finset (Link N)) (U : Config N) :
    0 < roomMass β E U := by
  have hc := (ribbon_density_cont β).comp (roomFill_fibre_cont E U)
  exact integral_pos_of_integrable_nonneg_nonzero (x := U) hc (ribbon_int hc)
    (fun _ => (Real.exp_pos _).le) (Real.exp_pos _).ne'

theorem room_integral_cont (β : ℝ) (E : Finset (Link N)) {f : Config N → ℝ}
    (hf : Continuous f) : Continuous (roomIntegral β E f) := by
  have hc := ((ribbon_density_cont β).mul hf).comp (roomFill_cont E)
  unfold roomIntegral
  simpa only [Measure.restrict_univ] using
    continuous_parametric_integral_of_continuous (μ := haar N)
      (f := fun U Y => density β (roomFill E U Y) * f (roomFill E U Y))
      hc (isCompact_univ : IsCompact (Set.univ : Set (Config N)))

theorem room_mean_cont (β : ℝ) (E : Finset (Link N)) {f : Config N → ℝ}
    (hf : Continuous f) : Continuous (roomMean β E f) := by
  have hm : Continuous (roomMass β E) := by
    have h := room_integral_cont β E (continuous_const (y := (1:ℝ)))
    unfold roomIntegral at h
    unfold roomMass
    simpa only [mul_one] using h
  exact (room_integral_cont β E hf).div hm fun U => (room_pos β E U).ne'

theorem room_mean_roomFill (β : ℝ) (E : Finset (Link N)) (f : Config N → ℝ) (U V : Config N) :
    roomMean β E f (roomFill E U V) = roomMean β E f U := by
  have h (Y) : roomFill E (roomFill E U V) Y = roomFill E U Y := by
    funext e
    simp only [roomFill]
    split <;> rfl
  simp only [roomMean,roomIntegral,roomMass,h]

theorem room_marginal (β : ℝ) (E : Finset (Link N)) {f : Config N → ℝ}
    (hf : Continuous f) :
    (∫ U, roomIntegral β E f U ∂haar N) = ∫ U, density β U * f U ∂haar N := by
  let F (z : Config N × Config N) := density β z.1 * f z.1
  have hc : Continuous F := ((ribbon_density_cont β).mul hf).comp continuous_fst
  have h := roomSwap_integral E hc
  have hc' : Continuous (fun z => F (roomSwap E z)) := hc.comp (roomSwap_cont E)
  unfold twinHaar at h
  rw [integral_prod _ (ribbon_int hc'),
      integral_prod _ (ribbon_int hc)] at h
  simpa only [F,roomSwap,integral_const,probReal_univ,one_smul,roomIntegral] using h

theorem room_project (β : ℝ) (E : Finset (Link N)) {f : Config N → ℝ}
    (hf : Continuous f) : wilsonMean β (roomMean β E f) = wilsonMean β f := by
  unfold wilsonMean
  rw [← room_marginal β E (room_mean_cont β E hf),← room_marginal β E hf]
  congr 1
  apply integral_congr_ae
  refine ae_of_all _ fun U => ?_
  unfold roomIntegral
  simp only [room_mean_roomFill,integral_mul_const]
  exact mul_div_cancel₀ _ (room_pos β E U).ne'

#print axioms roomFill_fibre_cont
#print axioms room_pos
#print axioms room_integral_cont
#print axioms room_mean_cont
#print axioms room_mean_roomFill
#print axioms room_marginal
#print axioms room_project
end
end GapChain.Thermal
