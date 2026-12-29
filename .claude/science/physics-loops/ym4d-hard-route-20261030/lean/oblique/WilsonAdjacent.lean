import WilsonStep

/-!
Keeping two consecutive layers gives exactly the full density ratio.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Fold
variable {N : ℕ} {G : GaugeModel} (d : Depth N) (r : ℕ) [NeZero N]

theorem seam (symm : SymmTrace G) {U V : Field G N}
    (same : ∀ y, d.r y = r ∨ d.r y = r+1 → U y = V y) :
    action G (flip d r U) + action G V = action G (flip d r V) + action G U := by
  let S := fun i : ℕ => i = r ∨ i = r+1
  have both {P Q : Field G N} (h : ∀ y, S (d.r y) → P y = Q y)
      (x : Site N) (a b : Fin 4) (hab : a < b)
      (hx : S (d.r x)) (ha : S (d.r (x+Pi.single a 1))) (hb : S (d.r (x+Pi.single b 1))) :
      block P ⟨(x,a,b),hab⟩ = block Q ⟨(x,a,b),hab⟩ := by
    have t (y : Site N) (hy : S (d.r y)) : turn P y = turn Q y := by
      funext c
      simp only [turn,h (mirror y) (by rwa [d.stable])]
    rw [block,block,block_same d S h x a b hab hx ha hb,block_same d S t x a b hab hx ha hb]
  have turned (y : Site N) (hy : S (d.r y)) : flip d r U y = flip d r V y := by
    funext c
    simp only [flip,turn,ite_apply,same _ hy,same (mirror y) (by rwa [d.stable])]
  have loc (p : Face N) : block (flip d r U) p + block V p =
      block (flip d r V) p + block U p := by
    by_cases h : uniform d r p
    · rw [block_uniform d _ _ h,block_uniform d _ _ h,add_comm]
    obtain ⟨⟨x,a,b⟩,hab⟩ := p
    dsimp only [uniform] at h
    have u := d.near x a
    have v := d.near x b
    have w := d.face x a b
    have z := d.face x b a
    have t : S (d.r x) ∧ S (d.r (x+Pi.single a 1)) ∧ S (d.r (x+Pi.single b 1)) := by
      unfold S
      omega
    rw [both turned x a b hab t.1 t.2.1 t.2.2,both same x a b hab t.1 t.2.1 t.2.2]
  have tot := Finset.sum_congr (show (Finset.univ : Finset (Face N)) = Finset.univ from rfl)
    (fun p _ => loc p)
  simp only [Finset.sum_add_distrib,action_block symm] at tot
  linarith

variable [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)
  (symm : SymmTrace G) (β : ℝ)
include ct symm

theorem adjacent (U : Field G N) :
    response d (screen r (r+1)) β r U =
      (weight β U - weight β (flip d r U)) / (weight β U + weight β (flip d r U)) := by
  let K := screen r (r+1)
  let T := shift (G := G) d K r
  have e : T = flip d r := by simp [T,shift,K,screen]
  let m := marginal d K (weight (G := G) β)
  have a : m (T U) * weight β U = m U * weight β (flip d r U) := by
    have t : (∫ V, weight β (sew d K (T U) (T V)) ∂base G N) = m (T U) := by
      let a : Field G N ≃ᵐ Field G N := ⟨⟨T,T,(model d K ct symm β).inv r,
        (model d K ct symm β).inv r⟩,((model d K ct symm β).pres r).measurable,
          ((model d K ct symm β).pres r).measurable⟩
      have h : MeasurePreserving a (base G N) (base G N) := (model d K ct symm β).pres r
      exact h.integral_comp' (fun V => weight β (sew d K (T U) V))
    rw [← t,← integral_mul_const]
    unfold m marginal
    rw [← integral_mul_const]
    apply integral_congr_ae
    filter_upwards with V
    have h : sew d K (T U) (T V) = flip d r (sew d K U V) :=
      (commute_sew d K r U V).symm.trans (congrFun e _)
    rw [h,weight,weight,weight,weight,← Real.exp_add,← Real.exp_add]
    have z := seam d r symm (U := sew d K U V) (V := U) (by
      intro y hy
      simp only [sew]
      exact if_pos (show K (d.r y) by simpa [K,screen] using hy))
    rw [← mul_add,← mul_add,z,add_comm (action G (flip d r U))]
  have b : 0 < m U := (model d K ct symm β).pos U
  have c : 0 < m (T U) := (model d K ct symm β).pos _
  have p : 0 < weight β U := Real.exp_pos _
  have q : 0 < weight β (flip d r U) := Real.exp_pos _
  change (m U - m (T U)) / (m U + m (T U)) = _
  rw [div_eq_div_iff (by positivity) (by positivity)]
  linarith only [a]

#print axioms seam
#print axioms adjacent
end ObliqueWilson.Fold
