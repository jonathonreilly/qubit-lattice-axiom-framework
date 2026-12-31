import Thermal.Centre

namespace GapChain.Thermal
open Wilson
noncomputable section

def tr2 (g : SU2) : ℂ := g.val.trace

theorem tr_cycle (g h : SU2) : tr2 (g*h) = tr2 (h*g) :=
  Matrix.trace_mul_comm g.val h.val

theorem tr_flip (a : SU2) : tr2 (centerMinus*a) = -tr2 a := by
  change ((-1 : Matrix (Fin 2) (Fin 2) ℂ) * a.val).trace = -a.val.trace
  simp

theorem tr_dimension (g : Bits → SU2) (h : ∀ i j, i ≠ j → tr2 (g i * (g j)⁻¹) = 0) :
    False := by
  have hind : LinearIndependent ℂ (fun i => (g i).val) := by
    apply Fintype.linearIndependent_iff.mpr
    intro c hc j
    have ht := congrArg (fun A : Matrix (Fin 2) (Fin 2) ℂ => (A * ((g j)⁻¹).val).trace) hc
    simp only [Finset.sum_mul,Matrix.smul_mul,Matrix.trace_sum,Matrix.trace_smul,
      smul_eq_mul,zero_mul,Matrix.trace_zero] at ht
    change ∑ i, c i * tr2 (g i * (g j)⁻¹) = 0 at ht
    rw [Finset.sum_eq_single_of_mem j (Finset.mem_univ _) (fun i _ hij => by
        rw [h i j hij,mul_zero]),mul_inv_cancel] at ht
    have he : tr2 1 = 2 := by
      change (1 : Matrix (Fin 2) (Fin 2) ℂ).trace = 2
      norm_num
    rw [he] at ht
    exact (mul_eq_zero.mp ht).resolve_right (by norm_num)
  have := hind.fintype_card_le_finrank
  norm_num [Bits,Fintype.card_fun,Module.finrank_matrix] at this

theorem cut_trace {n : ℕ} (t : Fin n → ℂ) (z : Fin n) (hz : z.val = 0)
    (h : ∀ k, t k = if k.val = 0 then -t (finRotate n k) else t (finRotate n k)) :
    t z = 0 := by
  have ht : ∑ k, (t k - t (finRotate n k)) = 0 := by
    rw [Finset.sum_sub_distrib,Equiv.sum_comp (finRotate n) t,sub_self]
  rw [Finset.sum_eq_single_of_mem z (Finset.mem_univ _) (fun k _ hk => by
    have hn : k.val ≠ 0 := fun hh => hk (Fin.ext (hh.trans hz.symm))
    exact sub_eq_zero.mpr ((h k).trans (if_neg hn)))] at ht
  have hp := h z
  rw [if_pos hz,← sub_eq_zero.mp ht] at hp
  exact neg_eq_self.mp hp.symm

#print axioms tr_cycle
#print axioms tr_flip
#print axioms tr_dimension
#print axioms cut_trace
end
end GapChain.Thermal
