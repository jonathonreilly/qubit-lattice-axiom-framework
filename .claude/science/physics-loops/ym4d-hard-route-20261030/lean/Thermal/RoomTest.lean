import Thermal.RoomMean
import Thermal.PinScore

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {β : ℝ} {E : Finset (Link N)}
variable {H : Config N × Config N → ℝ}

def roomFirst (β : ℝ) (E : Finset (Link N)) (H : Config N × Config N → ℝ)
    (z : Config N × Config N) := roomMean β E (fun X => H (X,z.2)) z.1

def roomBias (β : ℝ) (H : Config N × Config N → ℝ) :=
  wilsonMean β (fun X => H (X,X)) -
    wilsonMean β (fun Y => wilsonMean β (fun X => H (X,Y)))

def roomReads (A B : Link N → Prop) (H : Config N × Config N → ℝ) :=
  ∀ X Y V W : Config N, (∀ e, A e → X e = V e) → (∀ e, B e → Y e = W e) →
    H (X,Y) = H (V,W)

def roomTest (H : Config N × Config N → ℝ) :=
  Continuous H ∧ ∀ z, H z ∈ Set.Icc (0:ℝ) 1

theorem room_first_test (β : ℝ) (E : Finset (Link N)) (h : roomTest H) :
    roomTest (roomFirst β E H) := by
  have hm : Continuous (roomMass β E) := by
    have hc := room_integral_cont β E (continuous_const (y := (1:ℝ)))
    unfold roomIntegral at hc
    unfold roomMass
    simpa only [mul_one] using hc
  constructor
  · let F (z : Config N × Config N) (Y : Config N) :=
      density β (roomFill E z.1 Y) * H (roomFill E z.1 Y,z.2)
    have ca : Continuous (fun z : (Config N × Config N) × Config N =>
        roomFill E z.1.1 z.2) :=
      (roomFill_cont E).comp ((continuous_fst.comp continuous_fst).prodMk continuous_snd)
    have hc : Continuous (Function.uncurry F) :=
      ((ribbon_density_cont β).comp ca).mul
        (h.1.comp (ca.prodMk (continuous_snd.comp continuous_fst)))
    have hi : Continuous (fun z => ∫ Y, F z Y ∂haar N) := by
      simpa only [Measure.restrict_univ] using
        continuous_parametric_integral_of_continuous (μ := haar N) (f := F)
          hc (isCompact_univ : IsCompact (Set.univ : Set (Config N)))
    exact hi.div (hm.comp continuous_fst) fun z => (room_pos β E z.1).ne'
  intro z
  have hc := (ribbon_density_cont β).comp (roomFill_fibre_cont E z.1)
  have ht := h.1.comp ((roomFill_fibre_cont E z.1).prodMk (continuous_const (y := z.2)))
  refine ⟨div_nonneg (integral_nonneg fun Y => mul_nonneg (Real.exp_pos _).le
    (h.2 (_,z.2)).1) (room_pos ..).le,?_⟩
  apply (div_le_one (room_pos β E z.1)).mpr
  exact integral_mono (ribbon_int (hc.mul ht)) (ribbon_int hc) fun Y =>
    mul_le_of_le_one_right (Real.exp_pos _).le (h.2 (_,z.2)).2

theorem room_first_reads {A B : Link N → Prop} (β : ℝ) (E : Finset (Link N))
    (hr : roomReads A B H) :
    roomReads (fun e => e ∉ E) B (roomFirst β E H) := by
  intro X Y V W hx hy
  have he (Z) : roomFill E X Z = roomFill E V Z := by
    funext e
    unfold roomFill
    split
    · rfl
    exact hx _ ‹_›
  have hh (Z : Config N) : H (Z,Y) = H (Z,W) := hr _ _ _ _ (fun _ _ => rfl) hy
  simp only [roomFirst,roomMean,roomIntegral,roomMass,he,hh]

theorem room_bias_swap (β : ℝ) (hc : Continuous H) :
    roomBias β (H ∘ Prod.swap) = roomBias β H := by
  let F (X Y : Config N) := density β X * (density β Y * H (X,Y))
  have ha := ribbon_density_cont (N := N) β
  have hf : Continuous (Function.uncurry F) :=
    (ha.comp continuous_fst).mul ((ha.comp continuous_snd).mul hc)
  have he := integral_integral_swap (μ := haar N) (ν := haar N) (f := F) (ribbon_int hf)
  have hh (X Y : Config N) :
      density β Y * (density β X * H (X,Y)) = F X Y := mul_left_comm ..
  simp only [roomBias,Function.comp_apply,Prod.swap_prod_mk,wilsonMean,← mul_div_assoc,
    integral_div,← integral_const_mul,hh]
  rw [← he]

#print axioms room_first_test
#print axioms room_first_reads
#print axioms room_bias_swap
end
end GapChain.Thermal
