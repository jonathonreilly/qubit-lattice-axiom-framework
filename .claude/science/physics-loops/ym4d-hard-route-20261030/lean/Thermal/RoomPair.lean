import Thermal.RoomTest
import Thermal.RoomCancel

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {β : ℝ} {E : Finset (Link N)}
variable {H : Config N × Config N → ℝ}

def roomDiff (β : ℝ) (E : Finset (Link N)) (H : Config N × Config N → ℝ)
    (U : Config N) (z : Config N × Config N) :=
  let X := roomFill E U z.1
  let Y := roomFill E U z.2
  density β X * density β Y * (H (X,X) - H (Y,X))

theorem room_diff_cont (β : ℝ) (E : Finset (Link N)) (U : Config N) (hc : Continuous H) :
    Continuous (roomDiff β E H U) := by
  have cx := (roomFill_fibre_cont E U).comp (continuous_fst (Y := Config N))
  have cy := (roomFill_fibre_cont E U).comp (continuous_snd (X := Config N))
  exact (((ribbon_density_cont β).comp cx).mul ((ribbon_density_cont β).comp cy)).mul
    ((hc.comp (cx.prodMk cx)).sub (hc.comp (cy.prodMk cx)))

theorem room_diff_integral (β : ℝ) (E : Finset (Link N)) (U : Config N) (h : roomTest H) :
    (∫ z, roomDiff β E H U z ∂twinHaar N) =
      (roomMean β E (fun X => H (X,X)) U -
        roomMean β E (fun X => roomFirst β E H (X,X)) U) * (roomMass β E U)^2 := by
  let M := roomMass β E U
  have hm : M ≠ 0 := (room_pos ..).ne'
  have he (X : Config N) :
      (∫ Y, roomDiff β E H U (X,Y) ∂haar N) =
        (density β (roomFill E U X) * H (roomFill E U X,roomFill E U X) -
        density β (roomFill E U X) * roomFirst β E H (roomFill E U X,roomFill E U X)) * M := by
    let W := roomFill E U X
    have hc := (ribbon_density_cont β).comp (roomFill_fibre_cont E U)
    have hk := h.1.comp ((roomFill_fibre_cont E U).prodMk (continuous_const (y := W)))
    have ht (Y : Config N) : roomDiff β E H U (X,Y) =
        density β W * (density β (roomFill E U Y) * H (W,W) -
          density β (roomFill E U Y) * H (roomFill E U Y,W)) := by
      unfold roomDiff W
      ring
    simp_rw [ht]
    rw [integral_const_mul,integral_sub (f := fun a => density β (roomFill E U a) * H (W,W))
      (g := fun a => density β (roomFill E U a) * H (roomFill E U a,W))
      (ribbon_int (hc.mul_const _)) (ribbon_int (hc.mul hk)),
      integral_mul_const,roomFirst,room_mean_roomFill]
    change density β W * (M * H (W,W) - roomIntegral β E (fun Y => H (Y,W)) U) =
      (density β W * H (W,W) - density β W * (roomIntegral β E (fun Y => H (Y,W)) U / M)) * M
    field_simp
  have cc := roomFill_fibre_cont E U
  have cd := (ribbon_density_cont β).comp cc
  rw [twinHaar,integral_prod _ (ribbon_int (room_diff_cont β E U h.1))]
  simp_rw [he]
  rw [integral_mul_const,integral_sub
    (f := fun a => density β (roomFill E U a) * H (roomFill E U a,roomFill E U a))
    (g := fun a => density β (roomFill E U a) * roomFirst β E H (roomFill E U a,roomFill E U a))
    (ribbon_int (cd.mul (h.1.comp (cc.prodMk cc))))
    (ribbon_int (cd.mul ((room_first_test β E h).1.comp (cc.prodMk cc))))]
  unfold roomMean roomIntegral
  rw [← sub_div, sq, ← mul_assoc, div_mul_cancel₀ _ (room_pos ..).ne']

theorem room_charge_integral (β : ℝ) (E : Finset (Link N)) (U : Config N)
    {A : Config N → ℝ} (ca : Continuous A) :
    (∫ z : Config N × Config N, density β (roomFill E U z.1) * density β (roomFill E U z.2) *
      (A (roomFill E U z.1) + A (roomFill E U z.2)) ∂twinHaar N) =
      2 * roomMean β E A U * (roomMass β E U)^2 := by
  let K (Y) := density β (roomFill E U Y)
  let F (Y) := K Y * A (roomFill E U Y)
  have ck : Continuous K := (ribbon_density_cont β).comp (roomFill_fibre_cont E U)
  have cf : Continuous F := ck.mul (ca.comp (roomFill_fibre_cont E U))
  have he (z : Config N × Config N) :
      density β (roomFill E U z.1) * density β (roomFill E U z.2) *
        (A (roomFill E U z.1) + A (roomFill E U z.2)) = F z.1 * K z.2 + K z.1 * F z.2 := by
    unfold F K
    ring
  simp_rw [he]
  rw [twinHaar,integral_add (f := fun z : Config N × Config N => F z.1 * K z.2)
    (g := fun z : Config N × Config N => K z.1 * F z.2)
    (ribbon_int ((cf.comp continuous_fst).mul (ck.comp continuous_snd)))
    (ribbon_int ((ck.comp continuous_fst).mul (cf.comp continuous_snd))),
    integral_prod_mul,integral_prod_mul]
  change roomIntegral β E A U * roomMass β E U + roomMass β E U * roomIntegral β E A U = _
  have hm := (room_pos β E U).ne'
  unfold roomMean
  field_simp
  ring

#print axioms room_diff_cont
#print axioms room_diff_integral
#print axioms room_charge_integral
end
end GapChain.Thermal
