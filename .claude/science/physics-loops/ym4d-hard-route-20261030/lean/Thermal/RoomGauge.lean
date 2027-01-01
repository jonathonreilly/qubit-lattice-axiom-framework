import Thermal.RoomTwo
import Thermal.LiftGauge
import Thermal.LinkFrame

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides}

theorem room_gauge_integral {F : Config N → ℝ} (cf : Continuous F) (g : Site N → SU2) :
    (∫ X, F (siteGauge g X) ∂haar N) = ∫ X, F X ∂haar N := by
  let a : Config N := fun e => g e.1
  let b : Config N := fun e => (g (step e.1 e.2))⁻¹
  change (∫ X, F (a*X*b) ∂haar N) = _
  rw [integral_mul_left_eq_self (μ := haar N) (fun X => F (X*b)) a, right_mean _ F cf b]

theorem room_fill_gauge (E : Finset (Link N)) (g : Site N → SU2) (U X : Config N) :
    roomFill E (siteGauge g U) (siteGauge g X) = siteGauge g (roomFill E U X) := by
  funext e
  simp only [roomFill,siteGauge]
  split <;> rfl

theorem room_integral_gauge (β : ℝ) (E : Finset (Link N)) {F : Config N → ℝ}
    (cf : Continuous F) (g : Site N → SU2) (hf : ∀ X, F (siteGauge g X) = F X) (U : Config N) :
    roomIntegral β E F (siteGauge g U) = roomIntegral β E F U := by
  have hc : Continuous (fun X => density β (roomFill E (siteGauge g U) X) *
      F (roomFill E (siteGauge g U) X)) :=
    ((ribbon_density_cont β).mul cf).comp (roomFill_fibre_cont E _)
  unfold roomIntegral
  rw [← room_gauge_integral hc g]
  simp only [room_fill_gauge,site_density,hf]

theorem room_mean_gauge (β : ℝ) (E : Finset (Link N)) {F : Config N → ℝ}
    (cf : Continuous F) (g : Site N → SU2) (hf : ∀ X, F (siteGauge g X) = F X) (U : Config N) :
    roomMean β E F (siteGauge g U) = roomMean β E F U := by
  have hm : roomMass β E (siteGauge g U) = roomMass β E U := by
    have h := room_integral_gauge β E (continuous_const (y := (1:ℝ))) g (fun _ => rfl) U
    simpa only [roomIntegral,roomMass,mul_one] using h
  rw [roomMean,roomMean,hm,room_integral_gauge β E cf g hf]

def roomInvariant (H : Config N × Config N → ℝ) :=
  ∀ (g h : Site N → SU2) (U V : Config N), H (siteGauge g U,siteGauge h V) = H (U,V)

theorem room_first_gauge (β : ℝ) (E : Finset (Link N))
    {H : Config N × Config N → ℝ} (hc : Continuous H) (hi : roomInvariant H) :
    roomInvariant (roomFirst β E H) := by
  have he (U : Config N) : siteGauge 1 U = U := by funext e; simp [siteGauge]
  intro g h U V
  have hh (X : Config N) : H (X,siteGauge h V) = H (X,V) := by
    simpa only [he] using hi 1 h X V
  have hg (X : Config N) : H (siteGauge g X,V) = H (X,V) := by
    simpa only [he] using hi g 1 X V
  simp only [roomFirst,hh]
  exact room_mean_gauge β E (hc.comp (continuous_id.prodMk continuous_const)) g hg U

theorem room_double_gauge {ι : Type} {k : ℕ} (C : Rooms N ι k) (β : ℝ)
    (o : Fin (N 0)) (r l d : ℕ) {H : Config N × Config N → ℝ} (hc : roomTest H)
    (hi : roomInvariant H) : roomInvariant (roomDouble C β o r l d H) := by
  let E := roomFree C o r d
  have ha := room_first_gauge β E hc.1 hi
  have hb : roomInvariant (roomFirst β E H ∘ Prod.swap) :=
    fun g h U V => ha h g V U
  have hh := room_first_gauge β (roomFree C o l d)
    ((room_first_test β E hc).1.comp continuous_swap) hb
  exact fun g h U V => hh h g V U

#print axioms room_gauge_integral
#print axioms room_fill_gauge
#print axioms room_integral_gauge
#print axioms room_mean_gauge
#print axioms room_first_gauge
#print axioms room_double_gauge
end
end GapChain.Thermal
