import Thermal.GaugeUpper

/-! A square with one minus sign has a uniform cost. Work directly
in the real and imaginary matrix entries of four unitary matrices. -/

namespace GapChain.Thermal
open Wilson
noncomputable section

theorem align_self (x : SU2) : halfTrace (x*x⁻¹) = 1 := by
  rw [mul_inv_cancel]
  change (1 : Matrix (Fin 2) (Fin 2) ℂ).trace.re / 2 = 1
  norm_num

def loss (x y : SU2) := 1 - halfTrace (x*y⁻¹)

theorem loss_cont : Continuous (fun p : SU2 × SU2 => loss p.1 p.2) :=
  continuous_const.sub (continuous_halfTrace.comp
    (show Continuous (fun p : SU2 × SU2 => p.1 * p.2⁻¹) by fun_prop))

theorem entry_square (a b c d : ℝ) :
    4 * (b*a + d*c + c*a - d*b) ≤ 4*a*a + 2*b*b + 2*c*c + 4*d*d := by
  linarith only [sq_nonneg (2*a-b-c),sq_nonneg (2*d+b-c)]

theorem frustrated (a b c d : SU2) :
    1 ≤ loss a b + loss c d + loss a c + (2-loss b d) := by
  have ha := align_self a
  have hb := align_self b
  have hc := align_self c
  have hd := align_self d
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ =>
    Finset.sum_le_sum (s := Finset.univ) (fun j _ =>
      add_le_add (entry_square (a.val i j).re (b.val i j).re (c.val i j).re (d.val i j).re)
        (entry_square (a.val i j).im (b.val i j).im (c.val i j).im (d.val i j).im)))
  simp only [loss,halfTrace_mul_inv_entries,Fin.sum_univ_two] at *
  linarith only [ha,hb,hc,hd,h]

#print axioms align_self
#print axioms loss_cont
#print axioms entry_square
#print axioms frustrated
end
end GapChain.Thermal
