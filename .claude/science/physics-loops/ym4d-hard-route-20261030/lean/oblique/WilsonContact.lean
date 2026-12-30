import WilsonThin
import WilsonWeakest

/-!
Test overlap with a retained odd function in the presence of an
even density. For two adjacent layers the test can be the exact
response. Products of local perturbations then give an exponential
bound under a density invariant under the perturbations.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave.Orbit
open Fold Overlap
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)] {K : ℕ → Bool} {b : ℕ}
  (h : Grid K b) (symm : SymmTrace G)

include h in
theorem weighted_test {g x : Obs G N} (kg : Kept d K g) (nn : 0 ≤ g) (kx : Kept d K x)
    (i j : ℕ) (ij : i ≤ 2*j+4)
    (even : ∀ U, g (flip d (i*b) U) = g U) (odd : ∀ U, x (flip d (i*b) U) = -x U) :
    let a := weakest d ct β symm K b (2*(j+2)+1)
    test (law G N β) g (a*a) ≤ test (law G N β) g ((1-x)*(1-x)) := by
  let μ := law G N β
  let a := weakest d ct β symm K b (2*(j+2)+1)
  let r : Obs G N := ⟨q d β K b i,q_cont d ct β symm K b i⟩
  have eq : test μ g x = test μ g (r*x) := by
    have k : Kept d K (x*g) := by
      intro U V
      simp only [ContinuousMap.mul_apply,kx U V,kg U V]
    have o (U) : (x*g) (flip d (i*b) U) = -(x*g) U := by
      simp only [ContinuousMap.mul_apply,odd,even,neg_mul]
    have e := fold_int d K ct symm β (x*g).continuous k (s := {i*b})
      (by simpa only [mem_singleton,forall_eq] using h.keep i)
      (by simpa only [mem_singleton,forall_eq] using o)
    change (∫ U, x U*g U ∂μ) = ∫ U, q d β K b i U * x U * g U ∂μ
    simp only [factors,prod_singleton,ContinuousMap.mul_apply] at e
    rw [e]
    apply integral_congr_ae
    filter_upwards with U
    unfold q
    ring
  have up : test μ g (a*a) ≤ test μ g ((1-x)*(1-x)+(2:ℝ) • (x-r*x)) := by
    apply integral_mono (mul_int μ _ _) (mul_int μ _ _)
    intro U
    apply mul_le_mul_of_nonneg_right _ (nn U)
    have l : a U ≤ 1 - (r U)^2 := margin_le d β K b _ U i (by omega)
    have p : 0 ≤ a U := (margin_pos d ct β symm K b _ U).le
    have v := mul_le_of_le_one_right p (l.trans (sub_le_self _ (sq_nonneg _)))
    change a U*a U ≤ (1-x U)*(1-x U)+2*(x U-r U*x U)
    linarith only [v,l,sq_nonneg (x U-r U)]
  rwa [map_add,map_smul,map_sub,eq,sub_self,smul_zero,add_zero] at up

def contact (symm : SymmTrace G) (r : ℕ) : Obs G N :=
  ⟨response d (screen r (r+1)) β r,(model d (screen r (r+1)) ct symm β).q_cont r⟩

omit [IsProbabilityMeasure (law G N β)] in
theorem contact_odd (r : ℕ) (U : Field G N) :
    contact d ct β symm r (flip d r U) = -contact d ct β symm r U := by
  change response d (screen r (r+1)) β r (flip d r U) =
    -response d (screen r (r+1)) β r U
  rw [adjacent d r ct symm β,adjacent d r ct symm β,Fold.flip_flip]
  rw [add_comm (weight β (flip d r U)),← neg_div,neg_sub]

omit [IsProbabilityMeasure (law G N β)] in
theorem contact_kept (r : ℕ) (hr : K r) (hs : K (r+1)) :
    Kept d K (contact d ct β symm r) := by
  have a := factors_keep (G := G) d (screen r (r+1)) β {r}
  have k : Kept d (screen r (r+1)) (contact d ct β symm r) := by
    intro U V
    change response d (screen r (r+1)) β r (sew d (screen r (r+1)) U V) =
      response d (screen r (r+1)) β r U
    simpa only [factors,prod_singleton] using a U V
  apply Kept.mono d k
  intro i hi
  simp only [screen,decide_eq_true_eq] at hi
  rcases hi with rfl|rfl <;> assumption

private theorem scalar_error (p q d x : ℝ) (hp : 0 < p) (hq : 0 < q) :
    let z := (p-q)/(p+q)
    p * (((1-z)*(1-z))*x - d*x) + q * (((1- -z)*(1- -z))*x - d*x) =
      x * (Overlap.cost p q - d*(p+q)) := by
  dsimp only [Overlap.cost]
  field_simp
  ring

theorem contact_bound {r : ℕ} (p : Patches d β G r)
    {g : Obs G N} (nn : 0 ≤ g) (even : ∀ U, g (flip d r U) = g U)
    (keep : ∀ s U, g (vary (p.rotate s) (p.frame s) U) = g U) :
    let x := contact d ct β symm r
    test (law G N β) g ((1-x)*(1-x)) ≤ rho^r * test (law G N β) g 1 := by
  let x := contact d ct β symm r
  let T := flip (G := G) d r
  let D := rho^r
  let F := fun U => weight β U * (((1-x U)*(1-x U))*g U - D*g U)
  let v := fun s => vary (p.rotate s) (p.frame s)
  have cf : Continuous F := (weight_cont ct β).mul
    ((((continuous_const.sub x.continuous).mul (continuous_const.sub x.continuous)).mul
      g.continuous).sub (continuous_const.mul g.continuous))
  have inv (z : Field G N → ℝ) : (∫ U, z (T U) ∂base G N) = ∫ U, z U ∂base G N := by
    have b : MeasurePreserving T (base G N) (base G N) := flip_pres _ _
    let e : Field G N ≃ᵐ Field G N :=
      ⟨⟨T,T,flip_flip _ _,flip_flip _ _⟩,b.measurable,b.measurable⟩
    have a : MeasurePreserving e (base G N) (base G N) := b
    exact a.integral_comp' z
  have sum (U : Field G N) : F U + F (T U) =
      g U * (Overlap.cost (weight β U) (weight β (T U)) - D*(weight β U + weight β (T U))) := by
    have t : x (T U) = - x U := contact_odd d ct β symm _ _
    have a : x U = (weight β U - weight β (T U))/(weight β U + weight β (T U)) :=
      adjacent d r ct symm β U
    unfold F
    rw [t,show g (T U) = g U from even U,a]
    exact scalar_error _ _ _ _ (Real.exp_pos _) (Real.exp_pos _)
  have bound : (∫ U, F U ∂base G N) ≤ 0 := by
    refine Overlap.average _ F cf T (flip_cont d r) inv v (fun s => vary_cont _ _)
      (fun s => vary_int _ _) ?_
    intro U
    obtain ⟨x₀,y₀,f,l,u,w,h₁,h₂⟩ := p.profiles U
    have s : Separated (floorAmp Moves) (fun i => weight β (v i U))
        (fun i => weight β (T (v i U))) := by
      simp only [weight,T,v,h₁,h₂]
      exact patches x₀ y₀ f l u (fun i => chord (w i))
    have e : Overlap.factor (floorAmp Moves) = rho := by
      have t : Fintype.card Moves = 16 := by simp [Moves]
      have a : (Real.exp (-3))^2 = Real.exp (-6) := by rw [sq,← Real.exp_add]; norm_num
      rw [Overlap.factor,floorAmp,t,div_pow,a,Real.sq_sqrt (by positivity),rho]
      push_cast
      ring
    have l := product floor_pos s
    rw [e,Fintype.card_fin] at l
    have fixed (i) : g (v i U) = g U := keep i U
    simp only [sum,fixed,← mul_sum,sum_sub_distrib]
    exact mul_nonpos_of_nonneg_of_nonpos (nn U) (sub_nonpos.mpr l)
  let μ := law G N β
  let y := (1-x)*(1-x)
  have m : test μ g (y-D • (1 : Obs G N)) ≤ 0 := by
    change (∫ U, (y U-D*1)*g U ∂μ) ≤ 0
    rw [law_int ct]
    apply div_nonpos_of_nonpos_of_nonneg _ (integral_nonneg fun _ => (Real.exp_pos _).le)
    simpa only [F,y,ContinuousMap.mul_apply,ContinuousMap.sub_apply,ContinuousMap.one_apply,
      mul_one,sub_mul] using bound
  rwa [map_sub,map_smul,smul_eq_mul,sub_nonpos] at m

#print axioms weighted_test
#print axioms contact_bound
end ObliqueWilson.Wave.Orbit
