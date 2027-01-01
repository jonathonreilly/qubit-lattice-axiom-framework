import Thermal.LiftBlockLocal

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {N : Sides} {β : ℝ} {k : ℕ} {A : Plaquettes N} {f : C(Config N,ℝ)}

theorem compare_paste {U V : Config N} {T S : Config N → Config N}
    (hs : ∀ X, T (S X) = X)
    (ht : ∀ e : Link N, ∀ X Y : Config N, X e = Y e → T X e = T Y e)
    (h : ∀ e ∈ blockLinks k A, U e = T V e)
    (hi : ∀ X, upperBlock β k A f (T X) = upperBlock β k A f X) :
    localBlock β k A f V ≤ localBlock β k A f U := by
  refine local_block_ge (sub_le_self _ (norm_nonneg _)) fun W => ?_
  rw [paste_change hs ht h,hi]
  exact local_block_le β k A f V (S W)

theorem local_block_eq {U V : Config N} {z : BitLink N}
    (h : ∀ e ∈ blockLinks k A, U e = liftBy z V e) (β : ℝ) (f : C(Config N,ℝ)) :
    localBlock β k A f U = localBlock β k A f V := by
  have ht (e : Link N) (X Y : Config N) (he : X e = Y e) :
      liftBy z X e = liftBy z Y e := by simp only [liftBy,he]
  have hi (X : Config N) : upperBlock β k A f (liftBy z X) = upperBlock β k A f X := by
    simp only [upperBlock,blockBound,lift_mean_invariant]
  refine le_antisymm (compare_paste (lift_undo z) ht ?_ hi)
    (compare_paste (lift_undo z) ht h hi)
  intro e he
  exact (congrFun (lift_undo z V) e).symm.trans (ht e _ _ (h e he).symm)

theorem upper_block_gauge (β : ℝ) (k : ℕ) (hf : seesBlock A f)
    (g : Site N → SU2) (U : Config N) :
    upperBlock β k A f (siteGauge g U) = upperBlock β k A f U := by
  have he (X : Config N) : f (siteGauge g X) = f X := hf _ _ (fun _ _ => site_trace ..)
  simp only [upperBlock,blockBound,liftMean,liftMass,site_lift,site_density,he,
    blockPenalty,defectPenalty,scorePatch,totalLoss,site_trace]

theorem local_block_gauge (β : ℝ) (k : ℕ) (hf : seesBlock A f)
    (g : Site N → SU2) (U : Config N) :
    localBlock β k A f (siteGauge g U) = localBlock β k A f U := by
  have ht (h : Site N → SU2) (X : Config N) :
      localBlock β k A f X ≤ localBlock β k A f (siteGauge h X) :=
    compare_paste (site_inverse h) (fun e Y Z he => by simp only [siteGauge,he])
      (fun _ _ => rfl) (upper_block_gauge β k hf h)
  refine le_antisymm ?_ (ht g U)
  have hi := ht g⁻¹ (siteGauge g U)
  have he := site_inverse g⁻¹ U
  rw [inv_inv] at he
  rwa [he] at hi

#print axioms compare_paste
#print axioms local_block_eq
#print axioms upper_block_gauge
#print axioms local_block_gauge
end
end GapChain.Thermal
