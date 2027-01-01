import Thermal.ChainThermal
import Thermal.BoundaryRate

/-! At fixed positive β the strict rates detected by boundary
conditional entropies exhaust the thermal rates. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
open Filter Wilson.Assembly ShortSteps
variable {β r a : ℝ}

theorem edge_cube (n : ℕ) : Fintype.card (Edge (cube (2*n))) = 24*n^3 := by
  unfold Edge Vertex
  rw [Fintype.card_prod,Fintype.card_pi]
  simp only [Fintype.card_fin,Fin.prod_univ_three]
  change (2*n)*(2*n)*(2*n)*3 = _
  ring

theorem loss_absorb (β : ℝ) (hr : r < a) :
    ∀ᶠ n : ℕ in atTop, 400 * edgeLoss β (cube (2*n)) * Real.exp (-a*n) ≤
      Real.exp (-r*n) := by
  have hp := sub_pos.mpr hr
  obtain ⟨N,hN⟩ := exists_nat_gt (400*(768*β+12)*24/(a-r)^4)
  filter_upwards [eventually_ge_atTop N,eventually_ge_atTop 1] with n hn hn'
  have hx := (div_lt_iff₀ (by positivity : 0 < (a-r)^4)).mp
    (hN.trans_le (show (N:ℝ) ≤ n by exact_mod_cast hn))
  have ht := mul_le_mul_of_nonneg_right hx.le (pow_nonneg (Nat.cast_nonneg (α := ℝ) n) 3)
  have hu : 400 * edgeLoss β (cube (2*n)) ≤ Real.exp ((a-r)*n) := by
    refine le_trans ?_ (Real.pow_div_factorial_le_exp ((a-r)*n) (by positivity) 4)
    rw [edgeLoss,edge_cube,show Nat.factorial 4 = 24 by decide]
    push_cast
    linarith only [ht,one_le_pow₀ (show (1:ℝ) ≤ n by exact_mod_cast hn') (n := 3)]
  refine (mul_le_mul_of_nonneg_right hu (Real.exp_pos _).le).trans_eq ?_
  rw [← Real.exp_add]
  congr 1
  ring

theorem boundary_below (hb : 0 < β) (hr : 0 < r) (hd : r < best (torusData β hb)) :
    ∀ᶠ t : ℕ in atTop, ∃ x, ∀ s,
      400 * chainCost s (cylinder β (cube (2*(2*(t+1)))) t)
        (lastWeight (rowAt (cylinder β (cube (2*(2*(t+1)))) t) x)) ≤
      Real.exp (-r * (↑(2*(t+1) : ℕ) : ℝ)) * Z β (2*(t+1)) (cube (2*(2*(t+1)))) := by
  obtain ⟨a,ha,ha'⟩ := exists_between hd
  have h₀ := hr.trans ha
  obtain ⟨N,hN⟩ := eventually_atTop.mp
    ((propagate_rate h₀ (fit_below h₀ ha')).and (loss_absorb β ha))
  filter_upwards [eventually_ge_atTop (N+3)] with t ht
  let n := 2*(t+1)
  let B := cube (2*n)
  have hn : 3 ≤ n := by unfold n; omega
  have hv : B.Valid := by
    have hp : 3 ≤ 2*n := by omega
    exact ⟨hp,hp,hp⟩
  obtain ⟨x,hx⟩ := chain_thermal hb hv hn
  refine ⟨x,fun s => (mul_le_mul_of_nonneg_left (hx s) (by norm_num : (0:ℝ) ≤ 400)).trans ?_⟩
  have hh := hN n (by unfold n; omega)
  have hs : (torusData β hb).seed n ≤ Real.exp (-a*n) :=
    by linarith only [hh.1.2,Real.exp_pos (-a*n)]
  have hm := cost_pos (cylinder_strict β B t)
  rw [cost_eq_Z hb] at hm
  have hl : 400 * edgeLoss β B * (torusData β hb).seed n ≤ Real.exp (-r*n) :=
    (mul_le_mul_of_nonneg_left hs (by unfold edgeLoss; positivity)).trans hh.2
  change 400 * (edgeLoss β B * (torusData β hb).seed n * Z β n B) ≤ Real.exp (-r*n) * Z β n B
  linarith only [mul_le_mul_of_nonneg_right hl hm.le]

theorem boundary_test_of_lt (hb : 0 < β) (hr : 0 < r) (hd : r < best (torusData β hb)) :
    BoundaryTest β r := by
  obtain ⟨t,⟨x,hx⟩,ht⟩ := ((boundary_below hb hr hd).and (eventually_ge_atTop 1)).exists
  exact ⟨t,by omega,Finset.univ.toList,by simp,_,fun y => cylinder_strict β _ t (x,y),hx _⟩

theorem boundary_iff (hb : 0 < β) (hr : 0 < r) :
    r < best (torusData β hb) ↔ ∃ a, r < a ∧ BoundaryTest β a := by
  constructor
  · intro h
    obtain ⟨a,ha,ha'⟩ := exists_between h
    exact ⟨a,ha,boundary_test_of_lt hb (hr.trans ha) ha'⟩
  · rintro ⟨a,ha,h⟩
    exact ha.trans_le (boundary_rate hb (hr.trans ha) h)

#print axioms edge_cube
#print axioms loss_absorb
#print axioms boundary_below
#print axioms boundary_test_of_lt
#print axioms boundary_iff
end
end GapChain.Thermal
