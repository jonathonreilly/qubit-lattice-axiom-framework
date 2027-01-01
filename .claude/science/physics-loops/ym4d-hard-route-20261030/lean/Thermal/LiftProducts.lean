import Thermal.LiftReplace

/-! Separated plaquette moments of every order. The multiplier may
depend on the entire configuration modulo link signs. -/

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {N : Sides} {β : ℝ} {k : ℕ}

def scattered (k : ℕ) (s : Plaquettes N) :=
  ∀ p ∈ s, ∀ q ∈ s, p ≠ q → separatedFaces k p q

def signFree (f : Config N → ℝ) :=
  Continuous f ∧ (∀ U, |f U| ≤ 1) ∧ ∀ z U, f (liftBy z U) = f U

theorem free_insert {f g : Config N → ℝ} (hf : signFree f) (hg : signFree g) :
    signFree (fun U => f U * g U) := by
  refine ⟨hf.1.mul hg.1,fun U => ?_,fun z U => ?_⟩
  · rw [abs_mul]
    exact mul_le_one₀ (hf.2.1 U) (abs_nonneg _) (hg.2.1 U)
  dsimp only
  rw [hf.2.2,hg.2.2]

theorem remote_product {f : Config N → ℝ} (hf : signFree f)
    {s : Plaquettes N} {p : Site N × Plane} (hs : ∀ q ∈ s, separatedFaces k p q) :
    remoteTest p k (fun U => f U * ∏ q ∈ s, faceValue q U) := by
  intro z hz hp hk U
  dsimp only
  rw [hf.2.2]
  refine congrArg (f U * ·) (Finset.prod_congr rfl (fun q hq => ?_))
  have hn : q ∉ fluxSupport z := fun he => (not_le.mpr hk) (hs q hq _ hz hp he)
  exact (lift_value z U q).trans (if_neg hn)

theorem replace_products {F : Site N × Plane → Config N → ℝ} {E : ℝ}
    (hF : ∀ p, signFree (F p))
    (hr : ∀ (p : Site N × Plane) (g : Config N → ℝ), Continuous g → (∀ U, |g U| ≤ 1) →
      remoteTest p k g → |wilsonMean β (fun U => faceValue p U * g U) -
        wilsonMean β (fun U => F p U * g U)| ≤ E)
    (s : Plaquettes N) (hs : scattered k s) {f : Config N → ℝ} (hf : signFree f) :
    |wilsonMean β (fun U => f U * ∏ p ∈ s, faceValue p U) -
      wilsonMean β (fun U => f U * ∏ p ∈ s, F p U)| ≤ s.card * E := by
  induction s using Finset.induction_on generalizing f with
  | empty => simp
  | @insert p s hp ih =>
    have hs' : scattered k s := fun x hx y hy => hs _ (Finset.mem_insert_of_mem hx)
      _ (Finset.mem_insert_of_mem hy)
    have hd (q) (hq : q ∈ s) : separatedFaces k p q :=
      hs p (Finset.mem_insert_self ..) q (Finset.mem_insert_of_mem hq) (by rintro rfl; contradiction)
    let g (U : Config N) := f U * ∏ q ∈ s, faceValue q U
    have hg : Continuous g := hf.1.mul (continuous_finsetProd _ fun q _ => value_cont q)
    have hg' (U) : |g U| ≤ 1 := by
      unfold g
      rw [abs_mul,Finset.abs_prod]
      exact mul_le_one₀ (hf.2.1 U) (by positivity)
        (Finset.prod_le_one (fun _ _ => abs_nonneg _) (fun _ _ => value_bound _ _))
    have h₁ := hr p g hg hg' (remote_product hf hd)
    have h₂ := ih hs' (free_insert hf (hF p))
    have he (U) : faceValue p U * g U = f U * ∏ q ∈ insert p s, faceValue q U := by
      rw [Finset.prod_insert hp]
      unfold g
      ring
    have hu (U) : F p U * g U =
        f U * F p U * ∏ q ∈ s, faceValue q U := by unfold g; ring
    have hv (U) : f U * F p U * (∏ q ∈ s, F q U) =
        f U * ∏ q ∈ insert p s, F q U := by
      rw [Finset.prod_insert hp,mul_assoc]
    simp only [he,hu] at h₁
    simp only [hv] at h₂
    rw [Finset.card_insert_of_notMem hp,Nat.cast_add,Nat.cast_one,add_mul,one_mul,add_comm]
    exact (abs_sub_le _ _ _).trans (add_le_add h₁ h₂)

theorem lift_products (hb : 64 ≤ β)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j) (hn : ∀ i, k ≤ N i)
    (s : Plaquettes N) (hs : scattered k s) {f : Config N → ℝ} (hf : signFree f) :
    |wilsonMean β (fun U => f U * ∏ p ∈ s, faceValue p U) -
      wilsonMean β (fun U => f U * ∏ p ∈ s, liftMean β (faceValue p) U)| ≤
        s.card * (8 * Real.exp (-(β*k/4))) := by
  refine replace_products (k := k) (fun p => ?_) (fun p _ => replace_one hb hN hn) s hs hf
  exact ⟨lift_mean_cont β (value_cont p),lift_mean_bound β p,lift_mean_invariant β _⟩

theorem sign_moments (hb : 64 ≤ β)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j) (hn : ∀ i, k ≤ N i)
    (s : Plaquettes N) (hs : scattered k s) :
    |wilsonMean β (fun U => ∏ p ∈ s, faceValue p U) -
      wilsonMean β (fun U => ∏ p ∈ s, liftMean β (faceValue p) U)| ≤
        s.card * (8 * Real.exp (-(β*k/4))) := by
  have h : signFree (fun _ : Config N => (1:ℝ)) := ⟨continuous_const,by simp,fun _ _ => rfl⟩
  simpa only [one_mul] using lift_products hb hN hn s hs h

#print axioms free_insert
#print axioms remote_product
#print axioms replace_products
#print axioms lift_products
#print axioms sign_moments
end
end GapChain.Thermal
