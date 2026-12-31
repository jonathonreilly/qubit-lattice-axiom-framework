import Thermal.Travel

/-! A finite cover of the link group. Quantize the eight real
components of a unitary matrix. Only the size of a cell matters,
so the grid points themselves need not be unitary. -/

namespace GapChain.Thermal
open Wilson
open scoped Matrix
noncomputable section

abbrev bins (β : ℝ) := Fin (2*⌈β⌉₊+1)

def cell (β x : ℝ) : bins β :=
  ⟨min ⌊(x+1)*β⌋₊ (2*⌈β⌉₊),Nat.lt_succ_of_le (min_le_right _ _)⟩

theorem cell_exact {β x : ℝ} (hβ : 1 ≤ β) (hx : |x| ≤ 1) :
    (cell β x).val = ⌊(x+1)*β⌋₊ := by
  apply min_eq_left
  have hp : 0 ≤ (x+1)*β := mul_nonneg (by linarith [(abs_le.mp hx).1]) (by linarith)
  have ht := (Nat.floor_le hp).trans (mul_le_mul (show x+1 ≤ 2 by linarith [(abs_le.mp hx).2])
    (Nat.le_ceil β) (by linarith) (by norm_num))
  exact_mod_cast ht

theorem cell_diameter {β x y : ℝ} (hβ : 1 ≤ β) (hx : |x| ≤ 1) (hy : |y| ≤ 1)
    (hc : cell β x = cell β y) : β * (x-y)^2 ≤ 1 := by
  have he := congrArg Fin.val hc
  rw [cell_exact hβ hx,cell_exact hβ hy] at he
  have hp (z : ℝ) (hz : |z| ≤ 1) : 0 ≤ (z+1)*β :=
    mul_nonneg (by linarith [(abs_le.mp hz).1]) (by linarith)
  have hu := Nat.floor_le (hp x hx)
  have hv := Nat.lt_floor_add_one ((x+1)*β)
  rw [he] at hu hv
  have hm : |β*(x-y)| ≤ 1 := by
    rw [abs_le]
    constructor <;> linarith only [hu,hv,Nat.floor_le (hp y hy),Nat.lt_floor_add_one ((y+1)*β)]
  have hs := pow_le_pow_left₀ (abs_nonneg _) hm 2
  rw [sq_abs,mul_pow,one_pow] at hs
  exact (mul_le_mul_of_nonneg_right (by nlinarith : β ≤ β^2) (sq_nonneg _)).trans hs

abbrev cells (β : ℝ) := Fin 2 → Fin 2 → bins β × bins β

def entryCode (β : ℝ) (x : SU2) : cells β := fun i j =>
  (cell β (x.val i j).re,cell β (x.val i j).im)

theorem pair_loss {β : ℝ} (hβ : 1 ≤ β) {x y : SU2} (he : entryCode β x = entryCode β y) :
    β * loss x y ≤ 2 := by
  have hn (g : SU2) (i j : Fin 2) : ‖g.val i j‖ ≤ 1 :=
    entry_norm_bound_of_unitary g.property.1 i j
  have h (i j : Fin 2) := congrFun (congrFun he i) j
  have hb := Finset.sum_le_sum (s := Finset.univ) (fun i _ =>
    Finset.sum_le_sum (s := Finset.univ) (fun j _ =>
      add_le_add (cell_diameter hβ ((Complex.abs_re_le_norm _).trans (hn x i j))
        ((Complex.abs_re_le_norm _).trans (hn y i j)) (congrArg Prod.fst (h i j)))
      (cell_diameter hβ ((Complex.abs_im_le_norm _).trans (hn x i j))
        ((Complex.abs_im_le_norm _).trans (hn y i j)) (congrArg Prod.snd (h i j)))))
  have hx := congrArg (fun t => β*t) (align_self x)
  have hy := congrArg (fun t => β*t) (align_self y)
  simp only [loss,halfTrace_mul_inv_entries,Fin.sum_univ_two] at hb hx hy ⊢
  linarith only [hb,hx,hy]

#print axioms cell_exact
#print axioms cell_diameter
#print axioms pair_loss
end
end GapChain.Thermal
