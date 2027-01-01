import Thermal.RealMode
import Thermal.OddDecay

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {L : ℕ} {R : Box} {β l : ℝ}

theorem mode_form {f : C(Slice R, ℝ)} (h : realMode β l f) (g : C(Slice R, ℝ)) :
    form β g f = l * ∫ x, g x * f x ∂sliceHaar R := by
  unfold form
  rw [integral_prod _ (Continuous.integrable_of_hasCompactSupport
    (by fun_prop) (HasCompactSupport.of_compactSpace _)),← integral_const_mul]
  apply integral_congr_ae
  filter_upwards with x
  rw [mul_left_comm l,← h x,← integral_const_mul]
  exact integral_congr_ae (ae_of_all _ fun _ => by dsimp; ring)

theorem mode_nonzero {f : C(Slice R, ℝ)} (h : realMode β l f)
    (hl : 0 < l) (x : Slice R) (hx : f x ≠ 0) :
    0 < ‖trial f‖^2 := by
  by_contra! hn
  have he : trial f = 0 := norm_eq_zero.mp (sq_eq_zero_iff.mp
    (le_antisymm hn (sq_nonneg _)))
  have hf : ∀ᵐ y ∂sliceHaar R, f y = 0 := by
    filter_upwards [(trial_lp f).coeFn_toLp,Lp.coeFn_zero ℂ 2 (sliceHaar R)] with y hy hz
    change trial f y = (f y:ℂ) at hy
    rw [he,hz] at hy
    exact Complex.ofReal_eq_zero.mp hy.symm
  apply mul_ne_zero hl.ne' hx
  rw [← h]
  exact integral_eq_zero_of_ae (hf.mono fun y hy => by simp [hy])

theorem mode_difference {f : C(Slice R, ℝ)} (h : realMode β l f) (b : Bits) :
    ∃ g : C(Slice R, ℝ), realMode β l g ∧ (∀ x, g x = f x - f (seam R b * x)) ∧
      ∀ x, g (seam R b * x) = -g x := by
  let a := seam R b
  let g : C(Slice R, ℝ) := ⟨fun x => f x - f (a*x),by fun_prop⟩
  have ha : a*a = 1 := by
    unfold a
    rw [← seam_join]
    funext e
    simp [seam,joinBits]
  refine ⟨g,?_,fun _ => rfl,fun x => ?_⟩
  swap
  · change f (a*x) - f (a*(a*x)) = -(f x - f (a*x))
    rw [← mul_assoc,ha,one_mul,neg_sub]
  intro x
  have he := h (a*x)
  rw [← integral_mul_left_eq_self (μ := sliceHaar R)
    (fun y => transferKernel β R (a*x,y) * f y) a] at he
  simp only [a,seam_kernel] at he
  change (∫ y, transferKernel β R (x,y) * (f y - f (seam R b*y)) ∂sliceHaar R) =
    l * (f x - f (seam R b*x))
  simp_rw [mul_sub]
  rw [integral_sub,h,he]
  all_goals
    exact Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)

theorem mode_fixed (hb : 0 ≤ β) {f : C(Slice (cube L), ℝ)} (h : realMode β l f)
    (b : Bits) (hl : Real.exp (-layerRate β L b) * ‖transfer β (cube L)‖ < l)
    (x : Slice (cube L)) : f (seam (cube L) b * x) = f x := by
  obtain ⟨g,hg,he,hs⟩ := mode_difference h b
  by_contra hn
  have hp := mode_nonzero hg ((by positivity : 0 ≤ Real.exp (-layerRate β L b) *
    ‖transfer β (cube L)‖).trans_lt hl) x (by rw [he]; exact sub_ne_zero.mpr (Ne.symm hn))
  have hh := odd_decay hb b g hs
  rw [mode_form hg] at hh
  have hu : (∫ y, g y * g y ∂sliceHaar (cube L)) = ‖trial g‖^2 := by
    rw [trial_norm]
    simp only [sq]
  rw [hu] at hh
  exact (mul_lt_mul_of_pos_right hl hp).not_ge hh

def sheetRate (β : ℝ) (L : ℕ) := (L:ℝ) * Real.exp (-2*β*(L:ℝ)^2)

def axisFlip (i : Fin 3) : Bits := fun j => decide (j = i)

theorem mode_even (hb : 0 ≤ β) {f : C(Slice (cube L), ℝ)} (h : realMode β l f)
    (hl : Real.exp (-sheetRate β L) * ‖transfer β (cube L)‖ < l) (b : Bits)
    (x : Slice (cube L)) : f (seam (cube L) b * x) = f x := by
  have ha (i : Fin 3) : layerRate β L (axisFlip i) = sheetRate β L := by
    simp [layerRate,sheetRate,activeDirs,axisFlip]
  have hs (i : Fin 3) := mode_fixed hb h (axisFlip i) (by rw [ha]; exact hl)
  let B (i : Fin 3) : Bits := if b i then axisFlip i else fun _ => false
  have he (i : Fin 3) (y : Slice (cube L)) : f (seam (cube L) (B i) * y) = f y := by
    unfold B
    split
    · exact hs i y
    · rw [show seam (cube L) (fun _ => false) = 1 by funext e; simp [seam],one_mul]
  have ht : b = joinBits (B 0) (joinBits (B 1) (B 2)) := by
    funext i
    have hu (i j) : B i j = if j = i then b i else false := by
      by_cases h : j = i
      · subst j
        cases hi : b i <;> simp [B,hi,axisFlip]
      · unfold B
        split <;> simp [axisFlip,h]
    fin_cases i <;> simp [joinBits,hu]
  rw [ht,seam_join,seam_join,mul_assoc,mul_assoc,he,he,he]

#print axioms mode_fixed
#print axioms mode_form
#print axioms mode_nonzero
#print axioms mode_difference
#print axioms mode_even
end
end GapChain.Thermal
