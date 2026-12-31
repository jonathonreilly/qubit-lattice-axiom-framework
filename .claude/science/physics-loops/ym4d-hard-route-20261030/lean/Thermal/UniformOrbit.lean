import Thermal.Orbit

namespace GapChain.Thermal
open Wilson Set
noncomputable section

theorem aligned {x y : SU2} (h : halfTrace (x*y⁻¹) = 1) : x = y := by
  have hx := align_self x
  have hy := align_self y
  rw [halfTrace_mul_inv_entries] at h hx hy
  let D (i j : Fin 2) := ((x.val i j).re - (y.val i j).re)^2 +
    ((x.val i j).im - (y.val i j).im)^2
  have hD : (∑ i, ∑ j, D i j) = 0 := by
    simp only [D,Fin.sum_univ_two] at *
    linarith
  have hn (i j : Fin 2) : 0 ≤ D i j := add_nonneg (sq_nonneg _) (sq_nonneg _)
  apply Subtype.ext
  ext i j
  apply Complex.ext
  all_goals
    have hv : D i j ≤ 0 := calc
      _ ≤ ∑ k, D i k := Finset.single_le_sum (fun k _ => hn i k) (Finset.mem_univ j)
      _ ≤ ∑ k, ∑ l, D k l := Finset.single_le_sum
        (fun k _ => Finset.sum_nonneg (fun l _ => hn k l)) (Finset.mem_univ i)
      _ = _ := hD
    unfold D at hv
    have hz := (add_eq_zero_iff_of_nonneg (sq_nonneg _) (sq_nonneg _)).mp
      (le_antisymm hv (add_nonneg (sq_nonneg _) (sq_nonneg _)))
    first | exact sub_eq_zero.mp (sq_eq_zero_iff.mp hz.1)
          | exact sub_eq_zero.mp (sq_eq_zero_iff.mp hz.2)


variable {R : Box}

theorem temporal_nonneg (u v : Slice R) : 0 ≤ temporalAction (u,v) :=
  Finset.sum_nonneg fun _ _ => sub_nonneg.mpr (halfTrace_le_one _)

theorem temporal_zero {u v : Slice R} (h : temporalAction (u,v) ≤ 0) : v = u := by
  funext e
  have he : 1 - halfTrace (v e * (u e)⁻¹) ≤ 0 := le_trans
    (Finset.single_le_sum (f := fun j => 1 - halfTrace (v j * (u j)⁻¹))
      (fun _ _ => sub_nonneg.mpr (halfTrace_le_one _)) (Finset.mem_univ e)) h
  exact aligned (le_antisymm (halfTrace_le_one _) (sub_nonpos.mp he))

attribute [local fun_prop] continuous_halfTrace

theorem orbit_floor (hR : R.Valid) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ u v : Slice R, ∀ g : Bits → Gauges R,
      ∃ b, δ ≤ temporalAction (seam R b * u,gaugeAction R (v,g b)) := by
  let X := Slice R × Slice R × (Bits → Gauges R)
  let f (z : X) (b : Bits) :=
    temporalAction (seam R b * z.1,gaugeAction R (z.2.1,z.2.2 b))
  have hc : Continuous (fun z => ∑ b, f z b) := by
    unfold f temporalAction X
    fun_prop
  have hp (z : X) (_ : z ∈ univ) : 0 < ∑ b, f z b := by
    obtain ⟨b,hb⟩ := missing_orbit hR z.1 z.2.1
    exact Finset.sum_pos' (fun i _ => temporal_nonneg _ _)
      ⟨b,Finset.mem_univ _,lt_of_not_ge (fun h => hb _ (temporal_zero h))⟩
  obtain ⟨d,hd,hl⟩ := isCompact_univ.exists_forall_le' hc.continuousOn hp
  refine ⟨d/8,by positivity,?_⟩
  intro u v g
  by_contra! h
  have hh : (∑ b, f (u,v,g) b) < ∑ _ : Bits, d/8 :=
    Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty (fun b _ => h b)
  rw [Finset.sum_const,Finset.card_univ,nsmul_eq_mul,
    show Fintype.card Bits = 8 by simp [Bits]] at hh
  push_cast at hh
  linarith only [hh,hl (u,v,g) (mem_univ _)]

#print axioms aligned
#print axioms temporal_nonneg
#print axioms temporal_zero
#print axioms orbit_floor
end
end GapChain.Thermal
