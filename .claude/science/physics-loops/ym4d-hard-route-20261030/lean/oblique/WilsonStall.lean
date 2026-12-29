import WilsonPerturb
import WilsonAdjacent

/-!
Consecutive layers. If there are many disjoint perturbations with a
bounded cost for the true law and a definite mismatch for the
exchanged law, the bound paidAt approaches the earlier power.
-/
noncomputable section
open Finset MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Overlap
variable {X S : Type*} [TopologicalSpace X] [CompactSpace X] [MeasurableSpace X]
  [BorelSpace X] (μ : Measure X) [IsFiniteMeasure μ] [Fintype S] [Nonempty S]

/-- Use a finite family of measure preserving changes. The family
need not be closed under composition. -/
theorem average (F : X → ℝ) (hf : Continuous F) (T : X → X)
    (ht : Continuous T) (inv : ∀ g : X → ℝ, (∫ x, g (T x) ∂μ) = ∫ x, g x ∂μ)
    (p : S → X → X) (cp : ∀ s, Continuous (p s))
    (keep : ∀ s, ∀ g : X → ℝ, (∫ x, g (p s x) ∂μ) = ∫ x, g x ∂μ)
    (test : ∀ x, ∑ s, (F (p s x) + F (T (p s x))) ≤ 0) :
    (∫ x, F x ∂μ) ≤ 0 := by
  let g := fun x => F x + F (T x)
  have c : Continuous g := hf.add (hf.comp ht)
  have j (s : S) : Integrable (fun x => g (p s x)) μ :=
    (c.comp (cp s)).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have h : (∫ x, ∑ s, g (p s x) ∂μ) ≤ 0 := integral_nonpos test
  rw [integral_finsetSum _ (fun s _ => j s)] at h
  simp only [keep,sum_const,card_univ,nsmul_eq_mul] at h
  have z : (∫ x, g x ∂μ) ≤ 0 :=
    nonpos_of_mul_nonpos_right h (by exact_mod_cast Fintype.card_pos (α := S))
  unfold g at z
  have j₁ : Integrable F μ := hf.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have j₂ : Integrable (fun x => F (T x)) μ :=
    (hf.comp ht).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  rw [integral_add j₁ j₂,inv] at z
  linarith only [z]

open Fold
variable {A I : Type*} [Fintype I] [DecidableEq I] [Fintype A] [Nonempty A]
  {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (d : Depth N) (r : ℕ) (β : ℝ)

structure Tests (p : (I → A) → Field G N → Field G N) : Prop where
  cont : ∀ s, Continuous (p s)
  pres : ∀ s, ∀ f : Field G N → ℝ,
    (∫ U, f (p s U) ∂base G N) = ∫ U, f U ∂base G N
  fixed : ∀ s U, predict d β r (p s U) = predict d β r U
  localCost : ∀ U, ∃ (x y : ℝ) (f g : I → A → ℝ),
    (∀ l i j, f l i ≤ f l j + 6) ∧
    (∀ l, ∃ i j, (g l j - f l j) + 1/2 ≤ (g l i - f l i)) ∧
    (∀ s, -β * action G (p s U) = x + ∑ i, f i (s i)) ∧
    (∀ s, -β * action G (flip d r (p s U)) = y + ∑ i, g i (s i))

variable (ct : Continuous G.normalizedRealTrace) (symm : SymmTrace G)
  (hr : 2 < r) {p : (I → A) → Field G N → Field G N}
include ct symm hr

theorem stall (h : Tests d r β p) :
    (1 - factor (floorAmp A) ^ Fintype.card I) * powerAt d β G r ≤ paidAt d β G r (r+1) := by
  let D := factor (floorAmp A) ^ Fintype.card I
  let X := predict (G := G) d β r
  let Q := response (G := G) d (screen r (r+1)) β r
  let T := flip (G := G) d r
  let F := fun U => weight β U * ((1-D) * X U ^ 2 - (X U * Q U)^2)
  have cx : Continuous X := predict_cont d ct β r
  have cq : Continuous Q := (model d (screen r (r+1)) ct symm β).q_cont r
  have cf : Continuous F := (weight_cont ct β).mul
    ((continuous_const.mul (cx.pow 2)).sub ((cx.mul cq).pow 2))
  have inv (g : Field G N → ℝ) : (∫ U, g (T U) ∂base G N) = ∫ U, g U ∂base G N := by
    have b : MeasurePreserving T (base G N) (base G N) := flip_pres _ _
    let e : Field G N ≃ᵐ Field G N :=
      ⟨⟨T,T,flip_flip _ _,flip_flip _ _⟩,b.measurable,b.measurable⟩
    have a : MeasurePreserving e (base G N) (base G N) := b
    exact a.integral_comp' g
  have t (U : Field G N) : X (T U) = - X U := by
    have e : X (T U) = X (turn U) :=
      predict_layer d ct β hr (fun _ hx => if_pos hx.le)
    exact e.trans (predict_turn d symm β r U)
  have a (U : Field G N) : Q U = (weight β U - weight β (T U))/(weight β U + weight β (T U)) :=
    adjacent d r ct symm β U
  have b (U : Field G N) : Q (T U) = - Q U := by
    rw [a,a,show T (T U) = U from flip_flip _ _ _,add_comm (weight β (T U)),← neg_div,neg_sub]
  have sum (U : Field G N) : F U + F (T U) =
      X U ^ 2 * (cost (weight β U) (weight β (T U)) - D*(weight β U + weight β (T U))) := by
    unfold F
    rw [t,b,a,cost]
    ring
  have bound : (∫ U, F U ∂base G N) ≤ 0 := by
    refine average _ F cf T (flip_cont d r) inv p h.cont h.pres ?_
    intro U
    obtain ⟨x,y,f,g,u,v,h₁,h₂⟩ := h.localCost U
    have s : Separated (floorAmp A) (fun i => weight β (p i U))
        (fun i => weight β (T (p i U))) := by
      simp only [weight,T,h₁,h₂]
      exact patches x y f g u v
    have fixed (i : I → A) : X (p i U) = X U := h.fixed i U
    simp only [sum,fixed,← mul_sum,sum_sub_distrib]
    exact mul_nonpos_of_nonneg_of_nonpos (sq_nonneg _) (sub_nonpos.mpr (product floor_pos s))
  have h₁ : Integrable (fun U => weight β U * (X U)^2) (base G N) :=
    ((weight_cont ct β).mul (cx.pow 2)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have h₂ : Integrable (fun U => weight β U * (X U * Q U)^2) (base G N) :=
    ((weight_cont ct β).mul ((cx.mul cq).pow 2)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have e (U : Field G N) : F U =
      (1-D)*(weight β U * X U ^ 2) - weight β U * (X U * Q U)^2 := by unfold F; ring
  simp_rw [e] at bound
  rw [integral_sub (h₁.const_mul _) h₂,integral_const_mul,sub_nonpos] at bound
  rw [powerAt,paidAt,law_int ct,law_int ct,← mul_div_assoc]
  exact div_le_div_of_nonneg_right bound (integral_nonneg fun _ => (Real.exp_pos _).le)

#print axioms average
#print axioms stall
end ObliqueWilson.Overlap
