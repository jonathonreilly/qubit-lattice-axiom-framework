import Continuous
import Estimate

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {S : CumulantFamily} {A : DecompositionData}

theorem upper_factor (h : Rich S) (ha : A.IsCanonical (centredOf S)) (Y : Upper) :
    Multiplies A (fun ξ => A.comp ξ Y.val) := by
  have := ha.compact
  have := ha.isProb
  have hs := Excitation.unique h A ha
  obtain ⟨C,_,hc⟩ := h.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  apply extend_upper
  intro X ε he
  let F : C(A.space,ℝ) := ⟨fun ξ => A.comp ξ Y.val,ha.continuous_comp Y.val⟩
  let H : C(A.space,ℝ) := ⟨fun ξ => A.comp ξ (doublet X),ha.continuous_comp (doublet X)⟩
  let L := 1 + 2*‖F‖ + ‖H‖
  have hl : 0 < L := by unfold L; positivity
  let δ := ε^2 / L
  have hd : 0 < δ := div_pos (pow_pos he 2) hl
  obtain ⟨t,ht⟩ := late_cluster C Y hd
  let V := later Y t
  obtain ⟨n,hn,hb,ha'⟩ := ((far_cluster C X.val V.val hd).and
    ((far_cluster C (doublet X) V.val hd).and (far_cluster C (doublet X) (doublet V) hd))).exists
  let W := shifted V (space n)
  have ne : ∀ᵐ _ ∂A.law, True := Eventually.of_forall fun _ => trivial
  let z := ne.exists.choose
  have hj : X.val.Composable W.val := (hn _ (hp A ha z).clustering).1
  refine ⟨posTupleVec (attachTuple X W hj), fun ξ p => ?_⟩
  obtain ⟨_,hr,_⟩ := hs ξ
  have hξ := (hp A ha ξ).clustering
  have heq : A.comp ξ V.val = A.comp ξ Y.val :=
    (hp A ha ξ).symmetries.translate_inv _ Y.val
  have hb' := hb _ hξ
  rw [heq] at hb'
  have ha'' := ha' _ hξ
  rw [← doublet_shift] at ha''
  suffices hsquare : ‖posClass (A.comp ξ) p (posTupleVec (attachTuple X W hj)) -
      ((A.comp ξ Y.val : ℝ) : ℂ) • posClass (A.comp ξ) p (posTupleVec X)‖^2 < ε^2 from
    lt_of_pow_lt_pow_left₀ 2 he.le hsquare
  rw [norm_join hr (ha.comp_permInvariant ξ) X W hj ha''.1 hb'.1]
  have ub : |A.comp ξ Y.val| ≤ ‖F‖ := by rw [← Real.norm_eq_abs]; exact F.norm_coe_le_norm ξ
  have ua : |A.comp ξ (doublet X)| ≤ ‖H‖ := by rw [← Real.norm_eq_abs]; exact H.norm_coe_le_norm ξ
  exact (square_estimate ub ua ha''.2 hb'.2 (ht _ (hs ξ) hξ)).trans_eq
    (mul_div_cancel₀ _ hl.ne')

theorem localize (h : Rich S) (ha : A.IsCanonical (centredOf S))
    {g : A.space → ℝ} (hg : Continuous g) : Multiplies A g := by
  apply all_factors ha (Excitation.unique h A ha) _ hg
  intro Y
  obtain ⟨v,hv⟩ := translate_above Y
  obtain ⟨_,_,hc⟩ := h.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  have he : (fun ξ => A.comp ξ Y) = (fun ξ => A.comp ξ (push (SeparatedTuples.translate v) Y)) :=
    funext fun ξ => ((hp A ha ξ).symmetries.translate_inv v Y).symm
  rw [he]
  exact upper_factor h ha ⟨_,hv⟩

#print axioms upper_factor
#print axioms localize
end
end Phase
