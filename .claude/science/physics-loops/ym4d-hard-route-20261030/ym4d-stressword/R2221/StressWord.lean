import GapChain.Stage2
import GapChain.Stage3b

/-!
# FINISH row 2221: the traceless stress difference T₁₁ − T₂₂ as gap-chain words

The release is by Ethan Sussman and Levent Alpoge, with Claude and Codex as
authors of its text. The gap chain (Stage 0, 2, 3, 3b) is the committed
`lean/gapchain` source of the lane. This file adds:

1. the plane signs of T₁₁ − T₂₂ and their finite symmetry checks;
2. a labelled smeared field (scalar or stress difference) on the unit lattice,
   its layer marks, and a `WordFamily` for every centred labelled product,
   with a norm budget fixed before the cube;
3. the two-window periodic covariance bound for mixed labelled words;
4. the prefactor-free odd-time ratio on the good calibrated cutoffs, uniform
   over all positive-time vectors, and its passage to any limit of moving
   vectors.

Lean indices 0, 1, 2 are the spatial axes 1, 2, 3; index 3 is
`TimeAxis.timeIdx` (physical direction 4).
-/

set_option autoImplicit false
set_option Elab.async false
noncomputable section

open Filter MeasureTheory
open scoped BigOperators Topology
open YangMills YangMills.Construction
open TransferOperators SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction LimitTheorem
open GapChain.Stage3
open TheStatementsProvedTogether InfiniteLattice Matrices HilbertSpaceBasics

namespace GapChain.R2221

local notation "μt" => TimeAxis.timeIdx

/-! ## 1. Plane signs -/

/-- `L = diag(1, -1, 0, 0)`: the traceless matrix with `tr(L T) = T₁₁ − T₂₂`. -/
def diagL (i : Fin 4) : ℤ := if i = 0 then 1 else if i = 1 then -1 else 0

/-- Coefficient of `F_{ij}²` in `T₁₁ − T₂₂`: `d_{ij} = L_{ii} + L_{jj}`. -/
def planeSign (i j : Fin 4) : ℤ := diagL i + diagL j

theorem time_is_three : (TimeAxis.timeIdx : Fin 4) = 3 := rfl

/-- The table: planes 13 and 14 carry +1, planes 23 and 24 carry −1, planes 12 and 34 carry 0
(physical labels). -/
theorem planeSign_table :
    planeSign 0 1 = 0 ∧ planeSign 0 2 = 1 ∧ planeSign 0 3 = 1 ∧
    planeSign 1 2 = -1 ∧ planeSign 1 3 = -1 ∧ planeSign 2 3 = 0 := by decide

/-- Exchanging axes 1 and 2 flips the sign of every plane coefficient. -/
theorem planeSign_swap : ∀ i j : Fin 4,
    planeSign (Equiv.swap (0 : Fin 4) 1 i) (Equiv.swap (0 : Fin 4) 1 j) = -planeSign i j := by decide

/-- Each coefficient is symmetric in its two axes, so it is a function of the plane. -/
theorem planeSign_comm : ∀ i j : Fin 4, planeSign i j = planeSign j i := by decide

/-- The six coefficients sum to zero: a constant plaquette energy gives zero. -/
theorem planeSign_sum :
    planeSign 0 1 + planeSign 0 2 + planeSign 0 3 + planeSign 1 2 + planeSign 1 3 + planeSign 2 3 = 0 := by
  decide

/-- The two temporal planes (with axis 3) carry the same signs as the two spatial planes with axis 2. -/
theorem planeSign_temporal_eq_spatial :
    planeSign 0 3 = planeSign 0 2 ∧ planeSign 1 3 = planeSign 1 2 := by decide

theorem planeSign_bound : ∀ i j : Fin 4, i < j → -1 ≤ planeSign i j ∧ planeSign i j ≤ 1 := by decide

/-! ## 2. The labelled field -/

/-- Weight of a plaquette in the labelled field: `1` for the scalar (`false`),
the plane sign for the stress difference (`true`). It depends only on the two axes. -/
def planeWeight {a : ℝ} (b : Bool) (p : ElementaryPlaquette a) : ℝ :=
  if b then (planeSign p.lowAxis p.highAxis : ℝ) else 1

theorem abs_planeWeight_le {a : ℝ} (b : Bool) (p : ElementaryPlaquette a) : |planeWeight b p| ≤ 1 := by
  unfold planeWeight
  cases b
  · simp
  · have h := planeSign_bound p.lowAxis p.highAxis p.lowAxis_lt_highAxis
    rw [if_pos rfl, abs_le]
    exact ⟨by exact_mod_cast h.1, by exact_mod_cast h.2⟩

/-- `labelledEnergy false f` is the release's smeared energy; `labelledEnergy true f` is the
lattice stress difference `Σ_p d_p E_p f(x_p)` with the same barycentres `x_p`. -/
def labelledEnergy {a : ℝ} (b : Bool) (f : RealValued) (U : GaugeField a) : ℝ :=
  ∑ᶠ p : ElementaryPlaquette a, faceEnergy U p * (planeWeight b p * f p.center)

theorem labelledEnergy_false {a : ℝ} (f : RealValued) (U : GaugeField a) :
    labelledEnergy false f U = smearedEnergy f U := by
  simp only [labelledEnergy, planeWeight, smearedEnergy, smul_eq_mul, one_mul, Bool.false_eq_true,
    if_false]

/-- If a test `g` takes the value `d_p f(x_p)` at every barycentre, its smeared energy is the
stress difference of `f`. At a fixed spacing the stress field is therefore a release scalar
field with a spacing-dependent test. -/
theorem smearedEnergy_eq_stress_of_interpolates {a : ℝ} (f g : RealValued)
    (hg : ∀ p : ElementaryPlaquette a, g p.center = planeWeight true p * f p.center) (U : GaugeField a) :
    smearedEnergy g U = labelledEnergy true f U := by
  unfold smearedEnergy labelledEnergy
  congr 1
  funext p
  rw [smul_eq_mul, hg]

/-- One layer mark per plaquette, as for the scalar field; only the coefficient changes. -/
theorem translated_labelledEnergy_layerMarks (b : Bool) (f : RealValued) (hf : HasCompactSupport f) :
    ∃ P : Finset (ElementaryPlaquette 1), ∀ Γ : CubicPeriodSublattice,
      ∃ F : ElementaryPlaquette 1 → C((RectSlice (fun _ => Γ.side) × RectSlice (fun _ => Γ.side)) ×
          RectGauges (fun _ => Γ.side),ℂ),
        (∀ q, CentreBlind (F q) ∧ ‖F q‖ ≤ 2) ∧ ∀ (k : ℤ) (z : ReleasePairs Γ),
        ((labelledEnergy b (translatedUnitTest k f) (Γ.lattice.lift (fieldOfPairs Γ z)) : ℝ) : ℂ) =
          ∑ q ∈ P, ((planeWeight b q * f q.center : ℝ) : ℂ) *
            F q (physicalWindow Γ z (Γ.levelClass (level μt q.corner+k))) := by
  classical
  let P := (FaceEnergyBounds.finite_setOf_center_mem (a := 1) (by norm_num) hf.isBounded).toFinset
  refine ⟨P,fun Γ => ?_⟩
  choose F hblind hnorm hread using faceEnergy_translated_layerMark Γ
  refine ⟨F,fun q => ⟨hblind q,hnorm q⟩,fun k z => ?_⟩
  let U := Γ.lattice.lift (fieldOfPairs Γ z)
  let G (p : ElementaryPlaquette 1) := faceEnergy U p * (planeWeight b p * translatedUnitTest k f p.center)
  have hw (q : ElementaryPlaquette 1) : planeWeight b (translateUnitFace k q) = planeWeight b q := rfl
  have he (q : ElementaryPlaquette 1) : G (translateUnitFace k q) =
      faceEnergy U (translateUnitFace k q) * (planeWeight b q * f q.center) := by
    change faceEnergy U (translateUnitFace k q) * (planeWeight b (translateUnitFace k q) *
      translatedUnitTest k f ((translateUnitFace k q).center)) = _
    rw [translatedUnitTest_center, hw]
  have hs : labelledEnergy b (translatedUnitTest k f) U =
      ∑ q ∈ P, faceEnergy U (translateUnitFace k q) * (planeWeight b q * f q.center) := by
    change (∑ᶠ p, G p) = _
    rw [← finsum_comp_equiv (translateUnitFace k) (f := G)]
    simp_rw [he]
    apply finsum_eq_sum_of_support_subset
    intro q hq
    apply (Set.Finite.mem_toFinset _).2
    apply subset_tsupport
    intro hh
    exact hq (by simp [hh])
  rw [hs,Complex.ofReal_sum]
  apply Finset.sum_congr rfl
  intro q _
  rw [Complex.ofReal_mul]
  change (faceEnergy _ (CutoffLattice.translateFace q (k • axisStep 1 μt)) : ℂ) * _ = _
  rw [hread,mul_comm]

/-- Expansion of a centred labelled product into marked layers. All choices precede the cube. -/
theorem translated_labelledProduct_layerExpansion {J : Type} [Fintype J] (b : J → Bool)
    (f : J → RealValued) (hf : ∀ i, HasCompactSupport (f i)) (center : J → ℝ) :
    ∃ (I : Type) (_ : Fintype I) (weight : I → ℂ) (times : I → J → ℤ),
      ∀ Γ : CubicPeriodSublattice, ∃ K : I → ZMod Γ.side → WindowTest Γ,
        (∀ i c, CentreBlind (K i c)) ∧
        (∀ i c, c ∉ Set.range (Γ.levelClass ∘ times i) → K i c = 1) ∧
        (∀ i, (∏ c, ‖K i c‖) ≤ 2 ^ Fintype.card J) ∧ ∀ (k : ℤ) (z : ReleasePairs Γ),
          (∏ j, ((labelledEnergy (b j) (translatedUnitTest k (f j)) (Γ.lattice.lift (fieldOfPairs Γ z)) -
              center j : ℝ) : ℂ)) =
            ∑ i, weight i * ∏ c, K i c (physicalWindow Γ z (c+Γ.levelClass k)) := by
  classical
  choose P hP using fun j => translated_labelledEnergy_layerMarks (b j) (f j) (hf j)
  let I := (j : J) → Option ↥(P j)
  let w (j : J) : Option ↥(P j) → ℂ := fun q =>
    q.elim (-(center j : ℂ)) (fun q => ((planeWeight (b j) q.val * f j q.val.center : ℝ) : ℂ))
  let t (j : J) : Option ↥(P j) → ℤ := fun q => q.elim 0 (fun q => level μt q.val.corner)
  let times (i : I) (j : J) := t j (i j)
  let weight (i : I) := ∏ j, w j (i j)
  refine ⟨I,inferInstance,weight,times,fun Γ => ?_⟩
  choose F hF he using fun j => hP j Γ
  let mark (j : J) : Option ↥(P j) → WindowTest Γ := fun q => q.elim 1 (fun q => F j q.val)
  let K (i : I) := combineTests Γ (times i) (fun j => mark j (i j))
  have blind (j : J) (a : Option ↥(P j)) : CentreBlind (mark j a) := by
    cases a with
    | none => exact fun _ _ _ _ => rfl
    | some q => exact (hF j q.val).1
  have bound (j : J) (a : Option ↥(P j)) : ‖mark j a‖ ≤ 2 := by
    cases a with
    | none => norm_num [mark]
    | some q => exact (hF j q.val).2
  refine ⟨K,fun i c => combineTests_blind Γ _ _ (fun j => blind j _) c,
    fun i c hc => combineTests_off Γ _ _ c hc,fun i => ?_,fun k z => ?_⟩
  · exact (combineTests_norm Γ _ _).trans ((Finset.prod_le_prod (fun _ _ => norm_nonneg _)
      (fun j _ => bound j (i j))).trans_eq (by simp))
  · let Z (j : J) (a : Option ↥(P j)) :=
      mark j a (physicalWindow Γ z (Γ.levelClass (t j a) + Γ.levelClass k))
    have each (j : J) : ((labelledEnergy (b j) (translatedUnitTest k (f j))
        (Γ.lattice.lift (fieldOfPairs Γ z)) - center j : ℝ) : ℂ) =
        ∑ a : Option ↥(P j), w j a * Z j a := by
      rw [Complex.ofReal_sub,he j k z,Fintype.sum_option]
      simp only [Z,mark,w,t,Option.elim_none,Option.elim_some,ContinuousMap.one_apply,mul_one,
        Finset.sum_coe_sort]
      rw [← Finset.sum_coe_sort (P j) (fun q => ((planeWeight (b j) q * f j q.center : ℝ) : ℂ) *
        F j q (physicalWindow Γ z (Γ.levelClass (level μt q.corner + k))))]
      simp only [CubicPeriodSublattice.levelClass,Int.cast_add]
      ring
    simp_rw [each]
    rw [Fintype.prod_sum]
    apply Finset.sum_congr rfl
    intro i _
    rw [Finset.prod_mul_distrib,combineTests_values]

/-! ## 3. Word families and the two-window bound -/

/-- A centred labelled product read in one joint-coordinate chart, displaced by `d` time steps. -/
def labelledMonomial (Γ : CubicPeriodSublattice) (E : Fin Γ.side ≃ ZMod Γ.side) {J : Type} [Fintype J]
    (b : J → Bool) (f : J → RealValued) (center : J → ℝ) (d : ℤ)
    (z : JointSlice (fun _ => Γ.side) (Fin Γ.side)) : ℝ :=
  ∏ j, (labelledEnergy (b j) (translatedUnitTest d (f j))
    (Γ.lattice.lift (fieldOfPairs Γ ((physicalJointCoordinates Γ E).symm z))) - center j)

/-- Every centred labelled product is the value of one `WordFamily`. The labels, coefficients,
anchor, width and norm budget `K` are fixed before the cube; the budget does not grow with the
spatial volume. -/
theorem labelled_word_family {J : Type} [Fintype J] (b : J → Bool) (f : J → RealValued)
    (hf : ∀ i, HasCompactSupport (f i)) (center : J → ℝ) :
    ∃ (I : Type) (_ : Fintype I) (x : I → ℂ) (o : ℤ) (w : ℕ) (K : ℝ), 0 ≤ K ∧
      ∀ Γ : CubicPeriodSublattice, ∃ F : Stage3b.WordFamily (fun _ => Γ.side) Γ.side I w,
        (w ≤ Γ.side → F.cost x ≤ K) ∧ ∀ (E : Fin Γ.side ≃ ZMod Γ.side),
        (∀ t, E (finRotate _ t) = E t+1) → (∀ t, E t = (t.val : ZMod Γ.side)) →
        ∀ (d : ℕ) z, (labelledMonomial Γ E b f center d z : ℂ) =
          F.value x ((o : ZMod Γ.side)+(d : ZMod Γ.side)) z := by
  obtain ⟨I,fi,x,t,h⟩ := translated_labelledProduct_layerExpansion b f hf center
  obtain ⟨o,width,_,ho'⟩ := finite_time_word t
  let K := ∑ i, ‖x i‖ * (2:ℝ) ^ Fintype.card J
  refine ⟨I,fi,x,o,width,K,by positivity,fun Γ => ?_⟩
  obtain ⟨P,hb,ho,hn,he⟩ := h Γ
  have word (i : I) := word_residue_support (V := Γ.side) (P i) (t i) o (ho' i) (ho i)
  let F : Stage3b.WordFamily (fun _ => Γ.side) Γ.side I width := {
    mark := fun i c => P i ((o : ZMod Γ.side)+c)
    blind := fun i c => hb _ _
    support := fun i c hc => word _ _ (by rintro ⟨j,hj⟩; exact hc ⟨j,add_left_cancel hj⟩) }
  refine ⟨F,fun fit => Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left ?_ (norm_nonneg _)),
    fun E next origin d z => ?_⟩
  · rw [Stage3b.WordFamily.word_norm_product]
    change (∏ j : Fin width, ‖P i ((o : ZMod Γ.side)+(j.val : ZMod Γ.side))‖) ≤ _
    rw [residue_word_product fit (o : ZMod Γ.side) (fun c => ‖P i c‖)
      (fun c hc => by rw [word i c hc,norm_one])]
    exact hn i
  · let p := (physicalJointCoordinates Γ E).symm z
    have eqn := he d p
    unfold labelledMonomial
    rw [Complex.ofReal_prod]
    refine eqn.trans ?_
    unfold Stage3b.WordFamily.value
    apply Finset.sum_congr rfl
    intro i _
    rw [physical_shifted_jointMark Γ E next,show physicalJointCoordinates Γ E p = z from
      (physicalJointCoordinates Γ E).apply_symm_apply z]
    simp only [origin,CubicPeriodSublattice.levelClass,Int.cast_natCast]
    congr 2
    funext c
    change P i _ = P i _
    congr 1
    abel

/-- The two-window theorem for mixed labelled words on one periodic cube. The first window may
hold reflected tests (a reflected test is another compactly supported test). Both budgets
`K, M` and both widths are fixed before the cube. -/
theorem labelled_two_window {JX JY : Type} [Fintype JX] [Fintype JY]
    (bX : JX → Bool) (fX : JX → RealValued) (hX : ∀ j, HasCompactSupport (fX j)) (cX : JX → ℝ)
    (bY : JY → Bool) (fY : JY → RealValued) (hY : ∀ j, HasCompactSupport (fY j)) (cY : JY → ℝ) :
    ∃ (oX oY : ℤ) (u w : ℕ) (K M : ℝ), 0 ≤ K ∧ 0 ≤ M ∧
      ∀ {β : ℝ} (hβ : 0 < β) (Γ : CubicPeriodSublattice) (E : Fin Γ.side ≃ ZMod Γ.side),
        (∀ t, E (finRotate _ t) = E t+1) → (∀ t, E t = (t.val : ZMod Γ.side)) →
        ∀ (d g : ℕ), oY + (d : ℤ) = oX + ((u+g : ℕ) : ℤ) → ∀ {r : ℝ}, 0 < r →
        (r : EReal) ≤ (Stage3b.spectrum hβ Γ).gap → 4*(u+g+w+1)+6 ≤ Γ.side →
        (Stage3b.spectrum hβ Γ).thermal (Γ.side/2) ≤ 1 →
        ‖Stage3b.periodicMean Γ β (fun z => labelledMonomial Γ E bX fX cX 0 z *
            labelledMonomial Γ E bY fY cY d z) -
          Stage3b.periodicMean Γ β (labelledMonomial Γ E bX fX cX 0) *
            Stage3b.periodicMean Γ β (labelledMonomial Γ E bY fY cY d)‖ ≤
        K*M*(2*Real.exp (-r*g)) + Stage3b.covarianceError K M u w g r *
          Real.sqrt (1/(Γ.side : ℝ) + (Stage3b.spectrum hβ Γ).thermal (Γ.side/2)) := by
  obtain ⟨IX,fiX,x,oX,u,K,hK,famX⟩ := labelled_word_family bX fX hX cX
  obtain ⟨IY,fiY,y,oY,w,M,hM,famY⟩ := labelled_word_family bY fY hY cY
  refine ⟨oX,oY,u,w,K,M,hK,hM,fun {β} hβ Γ E next origin d g place {r} hr gap size small => ?_⟩
  obtain ⟨FX,costX,valX⟩ := famX Γ
  obtain ⟨FY,costY,valY⟩ := famY Γ
  have hf (z) : ((labelledMonomial Γ E bX fX cX 0 z : ℝ) : ℂ) = FX.value x (oX : ZMod Γ.side) z := by
    simpa only [Nat.cast_zero,add_zero] using valX E next origin 0 z
  have hplace : (oY : ZMod Γ.side)+(d : ZMod Γ.side) = (oX : ZMod Γ.side)+((u+g : ℕ) : ZMod Γ.side) := by
    have := congrArg (fun z : ℤ => (z : ZMod Γ.side)) place
    simpa only [Int.cast_add,Int.cast_natCast] using this
  have hh (z) : ((labelledMonomial Γ E bY fY cY d z : ℝ) : ℂ) =
      FY.value y ((oX : ZMod Γ.side)+((u+g : ℕ) : ZMod Γ.side)) z := by
    rw [← hplace]
    exact valY E next origin d z
  exact Stage3b.separated_periodic_covariance hβ Γ FX FY x y (oX : ZMod Γ.side) g _ _ hf hh
    (costX (by omega)) (costY (by omega)) hr gap size small

/-! ## 4. The consumer at the good cutoffs -/

section Consumer

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

open ReflectionPositivity.LatticeScalarProduct

/-- On the good calibrated cutoffs, every positive-time vector — including one chosen after the
cutoff — satisfies the odd-time ratio with the gap rate and no prefactor. The good cutoffs do not
depend on the vector. -/
theorem uniform_prefactor_free_ratio (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {ℓ : ℕ} (hs : KappaSeedAlong L M g₀ ℓ K) :
    ∃ᶠ j in atTop, ∀ (Z : PositiveSpan) (δ : ℝ), 0 < δ → SupportedAbove δ Z.val →
      Stage2.mesh L K j ≤ δ → ∀ s d : ℕ,
        latticeU (ν j) Z (Stage2.oddTime (Stage2.mesh L K j) (s + d)) ≤
          Real.exp (-gapRate ℓ * (Stage2.oddTime (Stage2.mesh L K j) (s + d) -
            Stage2.oddTime (Stage2.mesh L K j) s)) *
            latticeU (ν j) Z (Stage2.oddTime (Stage2.mesh L K j) s) := by
  refine hs.2.2.mono fun j hj Z δ hd hz ha s d => ?_
  let T := (rectangularTorusData (h.beta_pos j)).choose
  obtain ⟨N,hN,hside,ht⟩ := seed_at_calibrated_cutoff (K j) hL hs.1 hs.2.1 T
    (rectangularTorusData (h.beta_pos j)).choose_spec.1 hj
  have hL' := hL.2
  have hm : 0 < PeriodicLattice.meshSize L ((K j : ℕ) : ℤ) :=
    zpow_pos (by exact_mod_cast (show 0 < L by omega)) _
  have supply := Stage3b.pairWindowEstimate (K j) (ν j) hL (h.beta_pos j) (h.isLimit j) _
    (mul_pos (gapRate_pos hs.1) hm)
  obtain ⟨C,he⟩ := cutoff_bound_of_finiteTori hL hs.1 hN hside (h.beta_pos j) (h.isLimit j) T ht
    (slabEstimate_of_pairWindows hL (K j) (h.beta_pos j) (h.isLimit j) T _ supply) Z
  exact Stage2.cutoff_ratio (m := gapRate ℓ) (C := C) hL h j Z hd hz ha he s d

/-- Passage to the continuum for vectors that move with the cutoff. If the reflected connected
correlations of the moving vectors converge (the missing continuum input), the limit satisfies the
coarse-grid gap bound. -/
theorem moving_vector_grid_bound (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {ℓ : ℕ} (hs : KappaSeedAlong L M g₀ ℓ K)
    (Zs : ℕ → PositiveSpan) {δ : ℝ} (hd : 0 < δ) (hz : ∀ j, SupportedAbove δ (Zs j).val)
    (u : ℝ → ℝ) (hu : ∀ t, 0 ≤ t → Tendsto (fun j => latticeU (ν j) (Zs j) t) atTop (𝓝 (u t)))
    (k n : ℕ) :
    u (Stage2.oddTime (Stage2.scale L k) n) ≤
      Real.exp (-gapRate ℓ * (Stage2.oddTime (Stage2.scale L k) n - Stage2.scale L k)) *
        u (Stage2.scale L k) := by
  have hmono : StrictMono fun j => (K j : ℕ) := fun _ _ hij => h.strictMono hij
  have hsmall : ∀ᶠ j in atTop, Stage2.mesh L K j ≤ δ :=
    ((Stage2.scale_tendsto_zero hL).comp hmono.tendsto_atTop).eventually_le_const hd
  have hlate := hmono.tendsto_atTop (eventually_ge_atTop k)
  have hpos : 0 < Stage2.scale L k := zpow_pos
    (by exact_mod_cast (show 0 < L by have := hL.2; omega)) _
  apply le_of_tendsto_of_tendsto_of_frequently
    (hu (Stage2.oddTime (Stage2.scale L k) n) (mul_nonneg (by positivity) hpos.le))
    ((hu (Stage2.scale L k) hpos.le).const_mul _)
  refine ((uniform_prefactor_free_ratio hL h hs).and_eventually (hsmall.and hlate)).mono ?_
  rintro j ⟨hr, ha, hk⟩
  obtain ⟨r, e, hr0, ht⟩ := Stage2.refine_odd_times hL hk n
  change latticeU (ν j) (Zs j) (Stage2.oddTime (Stage2.scale L k) n) ≤
    Real.exp (-gapRate ℓ * (Stage2.oddTime (Stage2.scale L k) n - Stage2.scale L k)) *
      latticeU (ν j) (Zs j) (Stage2.scale L k)
  rw [ht, hr0]
  exact hr (Zs j) δ hd (hz j) ha r e

/-- With a continuous limit correlation, the bound holds at every nonnegative time. -/
theorem moving_vector_bound (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {ℓ : ℕ} (hs : KappaSeedAlong L M g₀ ℓ K)
    (Zs : ℕ → PositiveSpan) {δ : ℝ} (hd : 0 < δ) (hz : ∀ j, SupportedAbove δ (Zs j).val)
    (u : ℝ → ℝ) (hu : ∀ t, 0 ≤ t → Tendsto (fun j => latticeU (ν j) (Zs j) t) atTop (𝓝 (u t)))
    (hc : Continuous u) {t : ℝ} (ht : 0 ≤ t) :
    u t ≤ Real.exp (-gapRate ℓ * t) * u 0 :=
  Stage2.bound_all_times hL hc (gapRate ℓ) (moving_vector_grid_bound hL h hs Zs hd hz u hu) ht

end Consumer

end GapChain.R2221

#print axioms GapChain.R2221.planeSign_table
#print axioms GapChain.R2221.planeSign_swap
#print axioms GapChain.R2221.planeSign_comm
#print axioms GapChain.R2221.planeSign_sum
#print axioms GapChain.R2221.planeSign_temporal_eq_spatial
#print axioms GapChain.R2221.planeSign_bound
#print axioms GapChain.R2221.abs_planeWeight_le
#print axioms GapChain.R2221.labelledEnergy_false
#print axioms GapChain.R2221.smearedEnergy_eq_stress_of_interpolates
#print axioms GapChain.R2221.translated_labelledEnergy_layerMarks
#print axioms GapChain.R2221.translated_labelledProduct_layerExpansion
#print axioms GapChain.R2221.labelled_word_family
#print axioms GapChain.R2221.labelled_two_window
#print axioms GapChain.R2221.uniform_prefactor_free_ratio
#print axioms GapChain.R2221.moving_vector_grid_bound
#print axioms GapChain.R2221.moving_vector_bound
