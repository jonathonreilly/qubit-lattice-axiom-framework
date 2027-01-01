import Thermal.TurnAxis

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

variable {hv : R.Valid} {m : ℕ} {d : Fin 3} {g : SU2} {a : Gauges R}

def axisFrame (hv : R.Valid) (d : Fin 3) (m : ℕ) (g : SU2) (a : Gauges R) :=
  a (highSite hv) = 1 ∧ ∀ x i, (x,i) ∉ faceOrder hv →
    a x * turnLine (axisSet R d m) g (x,i) = a (spatialStep x i)

theorem axis_frame (hv : R.Valid) (d : Fin 3) (m : ℕ) (g : SU2) :
    ∃ a, axisFrame hv d m g a := by
  obtain ⟨a,ha⟩ := forest_gauge (face_down hv) (turnLine (axisSet R d m) g)
  refine ⟨fun x => (a (highSite hv))⁻¹ * a x,inv_mul_cancel _,?_⟩
  intro x i h
  have hh := ha (x,i) h
  change a x * turnLine (axisSet R d m) g (x,i) * (a (spatialStep x i))⁻¹ = 1 at hh
  rw [mul_assoc,mul_inv_eq_one.mp hh]

theorem axis_power (hm : m < spatialSides R d) (hf : axisFrame hv d m g a)
    (i : Fin 3) (x : Vertex R) (hx : onAxis x i) :
    (a x)⁻¹ = if i = d then g^(m - (x i).val) else 1 := by
  suffices he : ∀ n : ℕ, ∀ z : Vertex R, onAxis z i → spatialSides R i ≤ (z i).val + n →
      (a z)⁻¹ = if i = d then g^(m - (z i).val) else 1 from
    he (spatialSides R i) x hx (by omega)
  intro n
  induction n with
  | zero =>
    intro z _ h
    have := (z i).isLt
    omega
  | succ n ih =>
    intro z hz h
    by_cases ht : z = highSite hv
    · subst z
      rw [hf.1,inv_one]
      split
      · subst i
        have := top_val hv d
        rw [Nat.sub_eq_zero_of_le (by omega),pow_zero]
      · rfl
    have hu : (z i).val + 1 < spatialSides R i := by
      by_contra hn
      apply ht
      funext j
      have := top_val hv j
      apply Fin.ext
      by_cases hj : j = i
      · subst j; have := (z i).isLt; omega
      have := hz j hj
      omega
    have hstep : (spatialStep z i i).val = (z i).val+1 := by
      let : NeZero (spatialSides R i) := ⟨by omega⟩
      rw [show spatialStep z i i = z i + 1 by simp [spatialStep,finRotate_apply],
        Fin.val_add,show (1 : Fin (spatialSides R i)).val = 1 % spatialSides R i from rfl,
        Nat.add_mod_mod,Nat.mod_eq_of_lt hu]
    have hw := ih (spatialStep z i) (fun j hj => by simpa [spatialStep,hj] using hz j hj)
      (by omega)
    rw [hstep,← hf.2 z i (axis_tree hv hz ht),mul_inv_rev,inv_mul_eq_iff_eq_mul] at hw
    rw [hw]
    by_cases hi : i = d
    · subst i
      by_cases hl : (z d).val < m
      · rw [show m - (z d).val = (m - ((z d).val + 1)) + 1 by omega,pow_succ']
        simp [turnLine,axis_mem,hz,hl]
      simp [turnLine,axis_mem,hl,show m - (z d).val = 0 by omega,
        show m - ((z d).val+1) = 0 by omega]
    simp [turnLine,axis_mem,hi]

#print axioms axis_frame
#print axioms axis_power
end
end GapChain.Thermal
