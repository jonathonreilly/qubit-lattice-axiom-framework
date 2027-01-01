import Thermal.PatchLayer

/-! A patch may have different transverse directions. All plaquettes must
cross the same layer, each at most once. -/

namespace GapChain.Thermal
open Wilson Wilson.Periodic MeasureTheory
noncomputable section
variable {N : Sides} {I : Type*} [Fintype I] {β u : ℝ}

theorem time_moment (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1) (hN : ∀ i, 2 ≤ N i)
    (z : I → Site N) (d : I → Dir) (hd : ∀ k, 0 ≠ d k)
    (hf : Function.Injective (fun k => (z k,d k))) (t : Fin (N 0)) (hz : ∀ k, z k 0 = t) :
    (∫ U, density β U * layerTilt ((1-u)*β) 0 z d U ∂haar N) ≤
      (u^(2*Fintype.card I))⁻¹ * partition β N := by
  obtain ⟨n,B,rfl⟩ : ∃ (n : ℕ) (B : Box), N = sides (n+2) B := by
    refine ⟨N 0 - 2,⟨N 1,N 2,N 3⟩,?_⟩
    funext k
    fin_cases k
    · exact (Nat.sub_add_cancel (hN 0)).symm
    all_goals rfl
  let : ∀ k, NeZero (sides (n+2) B k) := fun k => ⟨by have := hN k; omega⟩
  let L : Fin (sides (n+2) B 0) := Fin.last (n+1)
  let v : Site (sides (n+2) B) := Function.update 0 0 (L-t)
  let x (k : I) := ((site (n+2) B).symm (v+z k)).2
  have hx (k : I) : site (n+2) B (Fin.last _,x k) = v + z k := by
    apply (site (n+2) B).symm.injective
    rw [Equiv.symm_apply_apply]
    refine Prod.ext ?_ rfl
    change L = v 0 + z k 0
    rw [hz,show v 0 = L-t from Function.update_self _ _ _,sub_add_cancel]
  choose j hj using fun k => Fin.exists_succ_eq_of_ne_zero (hd k).symm
  let f (k : I) : Edge B := (x k,j k)
  have hin : Function.Injective f := by
    intro k l h
    apply hf
    apply Prod.ext
    · apply add_left_cancel (a := v)
      rw [← hx,← hx,show x k = x l from congrArg Prod.fst h]
    · change d k = d l
      rw [← hj k,← hj l,show j k = j l from congrArg Prod.snd h]
  rw [← (translate_law v).integral_comp' (fun U => density β U * layerTilt ((1-u)*β) 0 z d U)]
  refine le_trans (le_of_eq ?_) (closing_indexed hb hu h1 n f hin)
  refine integral_congr_ae (ae_of_all _ fun U => ?_)
  simp only [translate_density,layerTilt,translate_transport,f,hx,hj]

theorem wilson_patch_moment (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1) (hN : ∀ i, 2 ≤ N i)
    (i : Dir) (z : I → Site N) (d : I → Dir) (hd : ∀ k, i ≠ d k)
    (hf : Function.Injective (fun k => (z k,d k))) (t : Fin (N i)) (hz : ∀ k, z k i = t) :
    (∫ U, density β U * layerTilt ((1-u)*β) i z d U ∂haar N) ≤
      (u^(2*Fintype.card I))⁻¹ * partition β N := by
  let σ := Equiv.swap (0:Dir) i
  have hi : σ 0 = i := Equiv.swap_apply_left _ _
  let x (k : I) := (siteEquiv N σ).symm (z k)
  let j (k : I) := σ.symm (d k)
  have hj (k : I) : 0 ≠ j k := by
    intro h
    have hh := congrArg σ h
    rw [hi,show σ (j k) = d k from σ.apply_symm_apply _] at hh
    exact hd k hh
  have hfi : Function.Injective (fun k => (x k,j k)) := by
    intro k l h
    exact hf (Prod.ext ((siteEquiv N σ).symm.injective (congrArg Prod.fst h))
      (σ.symm.injective (congrArg Prod.snd h)))
  obtain ⟨w,hw⟩ : ∃ w : Fin (N (σ 0)), ∀ k, z k (σ 0) = w := by
    rw [hi]
    exact ⟨t,hz⟩
  have hx (k : I) : x k 0 = w := hw k
  have h := time_moment (N := N ∘ σ) hb hu h1 (fun r => hN (σ r)) x j hj hfi w hx
  rw [partition_permute,← (measurePreserving_relabel N σ).integral_comp'
    (fun U => density β U * layerTilt ((1-u)*β) 0 x j U)] at h
  refine le_trans (le_of_eq ?_) h
  refine integral_congr_ae (ae_of_all _ fun U => ?_)
  have he (k : I) : halfTrace (transport (relabel N σ U) (x k) 0 (j k)) =
      halfTrace (transport U (siteEquiv N σ (x k)) (σ 0) (σ (j k))) :=
    faceTrace_relabel N σ U (x k,⟨(0,j k),hj k⟩)
  simp only [density,action_relabel,layerTilt,he,hi,
    show ∀ k, siteEquiv N σ (x k) = z k from fun _ => Equiv.apply_symm_apply _ _,
    show ∀ k, σ (j k) = d k from fun _ => Equiv.apply_symm_apply _ _]

#print axioms time_moment
#print axioms wilson_patch_moment
end
end GapChain.Thermal
