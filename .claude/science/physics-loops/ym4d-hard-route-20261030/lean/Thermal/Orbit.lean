import Thermal.Traces

/-! If all eight centre translates of a slice were gauge equivalent
to one slice, the witnessing gauges at the origin would be eight
independent complex two by two matrices. -/

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {R : Box}

theorem trace_step {u v : Slice R} {b c : Bits} {g h : Gauges R}
    (hg : gaugeAction R (v,g) = seam R b * u) (hh : gaugeAction R (v,h) = seam R c * u)
    (x : Vertex R) (i : Fin 3) (hi : b i ≠ c i) :
    tr2 (g x * (h x)⁻¹) =
      if (x i).val = 0 then -tr2 (g (spatialStep x i) * (h (spatialStep x i))⁻¹)
      else tr2 (g (spatialStep x i) * (h (spatialStep x i))⁻¹) := by
  let y := spatialStep x i
  let e : Edge R := (x,i)
  have hg' : g x * v e = seam R b e * u e * g y :=
    mul_inv_eq_iff_eq_mul.mp (congrFun hg e)
  have hh' : h x * v e = seam R c e * u e * h y :=
    mul_inv_eq_iff_eq_mul.mp (congrFun hh e)
  have ht : g x * (h x)⁻¹ = (g x * v e) * (h x * v e)⁻¹ := by group
  rw [ht,hg',hh',mul_inv_rev,mul_inv_rev,← mul_assoc,← mul_assoc,
    tr_cycle _ (seam R c e)⁻¹]
  have hd : tr2 (u e * g y * (h y)⁻¹ * (u e)⁻¹) = tr2 (g y * (h y)⁻¹) := by
    rw [tr_cycle _ (u e)⁻¹,← mul_assoc,← mul_assoc,inv_mul_cancel,one_mul]
  change _ = if (x i).val = 0 then -tr2 (g y * (h y)⁻¹) else _
  by_cases hz : (x i).val = 0
  · rw [if_pos hz]
    cases hb : b i <;> cases hc : c i
    · exact (hi (hb.trans hc.symm)).elim
    · simp only [seam,e,hb,hc,hz,Bool.false_eq_true,false_and,true_and,if_true,if_false,
        flip_inv,one_mul,tr_flip]
      exact congrArg Neg.neg hd
    · simp only [seam,e,hb,hc,hz,Bool.false_eq_true,false_and,true_and,if_true,if_false,
        inv_one,one_mul,mul_assoc,tr_flip]
      simpa only [e,mul_assoc] using congrArg Neg.neg hd
    · exact (hi (hb.trans hc.symm)).elim
  · simpa only [seam,e,hz,and_false,if_false,one_mul,inv_one] using hd

theorem different_traces {u v : Slice R} {b c : Bits} {g h : Gauges R}
    (hg : gaugeAction R (v,g) = seam R b * u) (hh : gaugeAction R (v,h) = seam R c * u)
    (hbc : b ≠ c) (o : Vertex R) (ho : ∀ j, (o j).val = 0) :
    tr2 (g o * (h o)⁻¹) = 0 := by
  obtain ⟨i,hi⟩ := Function.ne_iff.mp hbc
  let x : Fin (spatialSides R i) → Vertex R := Function.update o i
  have hx (k) : x k i = k := Function.update_self _ _ _
  have hs (k) : spatialStep (x k) i = x (finRotate _ k) := by
    funext j
    by_cases he : j = i
    · subst j
      simp [spatialStep,hx]
    · simp [spatialStep,he,x]
  have hz := cut_trace (fun k => tr2 (g (x k) * (h (x k))⁻¹)) (o i) (ho i)
    (fun k => by simpa only [hx,hs] using trace_step hg hh (x k) i hi)
  simpa [x] using hz

theorem missing_orbit (hR : R.Valid) (u v : Slice R) :
    ∃ b : Bits, ∀ g : Gauges R, gaugeAction R (v,g) ≠ seam R b * u := by
  by_contra! hf
  choose g hg using hf
  have hp (j : Fin 3) : 0 < spatialSides R j := by
    obtain ⟨h₀,h₁,h₂⟩ := hR
    fin_cases j
    · exact lt_of_lt_of_le (by decide : 0 < 3) h₀
    · exact lt_of_lt_of_le (by decide : 0 < 3) h₁
    · exact lt_of_lt_of_le (by decide : 0 < 3) h₂
  let o : Vertex R := fun j => ⟨0,hp j⟩
  exact tr_dimension (fun b => g b o) (fun b c hbc =>
    different_traces (hg b) (hg c) hbc o (fun _ => rfl))

#print axioms trace_step
#print axioms different_traces
#print axioms missing_orbit
end
end GapChain.Thermal
