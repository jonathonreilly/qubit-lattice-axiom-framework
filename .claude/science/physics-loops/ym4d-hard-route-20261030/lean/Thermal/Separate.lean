import Thermal.Neutral

/-! Adapted from GapChain.Stage3 and GapChain.Stage3b. In the periodic
means we retain their Pfaffian gap as an auxiliary rate. Only the
vacuum covariance needs the requested rate. -/

namespace GapChain.Thermal
open Filter MeasureTheory Stage3 Stage3b ShortSteps Wilson.Assembly
open scoped BigOperators Topology InnerProductSpace ComplexConjugate
open YangMills YangMills.Construction TransferOperators SeparatedTuples
open ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction LimitTheorem
open InfiniteLattice
noncomputable section


variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

theorem neutral_covariance {B : BoxSpectrum} {β : ℝ} {R : Box} (A : DiagonalTraces β R)
    (S : H →L[ℂ] H)
    (Q : SectorResolution S B (fun i => A.value (zeroFlux,i)))
    (T : H →L[ℂ] H) (hT : T = ((B.top⁻¹ : ℝ) : ℂ) • S) (hs : T.IsSymmetric)
    {r : ℝ} (hr : ∀ j : ℕ, j ≠ 0 → A.value (zeroFlux,j) / B.top ≤ Real.exp (-r)) (F G : H →L[ℂ] H) (d : ℕ) :
    let u := Q.basis Q.vacuum
    ‖⟪u,F ((T ^ d) (G u))⟫_ℂ - ⟪u,F u⟫_ℂ * ⟪u,G u⟫_ℂ‖ ≤
      2 * ‖F‖ * ‖G‖ * Real.exp (-r * d) := by
  let u := Q.basis Q.vacuum
  let z := ⟪u,G u⟫_ℂ
  let g := G u - z • u
  have unit : ‖u‖ = 1 := Q.basis.orthonormal.norm_eq_one _
  have uu : ⟪u,u⟫_ℂ = 1 := inner_self_eq_one_of_norm_eq_one unit
  have gu : ⟪u,g⟫_ℂ = 0 := by simp only [g,z,inner_sub_right,inner_smul_right,uu,mul_one,sub_self]
  have hG : ‖G u‖ ≤ ‖G‖ := by simpa only [unit,mul_one] using G.le_opNorm u
  have hz : ‖z‖ ≤ ‖G‖ := (norm_inner_le_norm _ _).trans (by simpa only [unit,one_mul] using hG)
  have hg : ‖g‖ ≤ 2 * ‖G‖ := calc
    _ ≤ ‖G u‖ + ‖z • u‖ := norm_sub_le _ _
    _ = ‖G u‖ + ‖z‖ := by rw [norm_smul,unit,mul_one]
    _ ≤ _ := by linarith
  have eig (i) : T (Q.basis i) = (Q.eigen i : ℂ) • Q.basis i := hT ▸ Q.acts i
  have fix : T u = u := by simpa only [u,Q.vacuum_one,Complex.ofReal_one,one_smul] using eig Q.vacuum
  have pfix (n : ℕ) : (T ^ n) u = u := by
    induction n with
    | zero => rfl
    | succ n ih => rw [pow_succ',mul_apply_eq_comp,ih,fix]
  have bounds (i : Q.labels) (hi : i ≠ Q.vacuum) : Q.eigen i ≤ Real.exp (-r) := by
    rcases Q.slots i hi with h|⟨j,hj,h⟩
    · rw [h]; exact (Real.exp_pos _).le
    · rw [h]
      exact hr j hj
  have decay := vacuumComplement_power_le T hs Q.basis Q.vacuum Q.eigen eig Q.nonneg
    (Real.exp_pos _).le bounds g gu d
  have eqn : ⟪u,F ((T ^ d) (G u))⟫_ℂ - ⟪u,F u⟫_ℂ * z = ⟪u,F ((T ^ d) g)⟫_ℂ := by
    simp only [g,map_sub,map_smul,inner_sub_right,inner_smul_right,pfix]
    ring
  change ‖⟪u,F ((T ^ d) (G u))⟫_ℂ - ⟪u,F u⟫_ℂ * z‖ ≤ _
  rw [eqn]
  calc
    _ ≤ ‖u‖ * ‖F ((T ^ d) g)‖ := norm_inner_le_norm _ _
    _ ≤ ‖F‖ * (Real.exp (-r) ^ d * ‖g‖) := by
      rw [unit,one_mul]
      exact (F.le_opNorm _).trans (mul_le_mul_of_nonneg_left decay (norm_nonneg F))
    _ ≤ ‖F‖ * (Real.exp (-r) ^ d * (2 * ‖G‖)) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hg (pow_nonneg (Real.exp_pos _).le _)) (norm_nonneg F)
    _ = _ := by rw [← Real.exp_nat_mul,mul_comm (d : ℝ)]; ring

section Words
variable {β : ℝ} {hβ : 0 < β} {Γ : CubicPeriodSublattice} {A : DiagonalTraces β (cube Γ.side)}

set_option maxHeartbeats 900000 in
theorem neutral_vacuum (Q : CubeResolution hβ Γ A)
    {J K : Type} [Fintype J] [Fintype K] {V u w : ℕ}
    (F : WordFamily (fun _ => Γ.side) V J u) (G : WordFamily (fun _ => Γ.side) V K w)
    (x : J → ℂ) (y : K → ℂ) (g : ℕ) (fits : u+g+w ≤ V)
    {r : ℝ} (hr : Slots hβ Γ r) :
    ‖vacuumValue Q (F.separated G g) (fun p => x p.1*y p.2) -
      vacuumValue Q F x * vacuumValue Q G y‖ ≤
      F.cost x * G.cost y * (2 * Real.exp (-r*g)) := by
  let B := spectrum hβ Γ
  let n : spatialAxis → ℕ := fun _ => Γ.side
  let S := rectSector n β zeroFlux zeroFlux
  let T := ((B.top⁻¹ : ℝ) : ℂ) • S
  let M := slabProduct n β B.top zeroFlux
  have hn : ‖rectSymOperator n β zeroFlux‖ = B.top :=
    ((rectSymOperator_cube_norm Γ hβ zeroFlux).trans (congrArg norm (magneticTransfer_zero Γ hβ))).trans
      ((rectangularTorusData hβ).choose_spec.1.top Γ).symm
  have hs : T.IsSymmetric := by
    apply ContinuousLinearMap.isSelfAdjoint_iff_isSymmetric.mp
    change star (((B.top⁻¹ : ℝ) : ℂ) • S) = _
    rw [star_smul,show star ((B.top⁻¹ : ℝ) : ℂ) = ((B.top⁻¹ : ℝ) : ℂ) from Complex.conj_ofReal _,
      show star S = S from (rectSector_positive _ hβ.le zeroFlux zeroFlux).isSelfAdjoint.star_eq]
  let o := Q.basis Q.vacuum
  let vac (l : List (LayerMark n)) := ⟪o,M l o⟫_ℂ
  let normWord (l : List (LayerMark n)) := (l.map fun f => ‖f‖).prod
  apply weighted_window_pair_bound x y (fun j k => vac ((F.separated G g).word (j,k)))
    (fun j => vac (F.word j)) (fun k => vac (G.word k)) (fun j => normWord (F.word j))
    (fun k => normWord (G.word k)) (2*Real.exp (-r*g))
  intro j k
  rw [WordFamily.separated_word _ _ _ fits]
  have hm : M (F.word j ++ List.replicate g 1 ++ G.word k) = (M (F.word j) * T^g) * M (G.word k) := by
    simp only [M,slabProduct,List.map_append,List.prod_append,List.map_replicate,List.prod_replicate,projectedLayer_one]
    rfl
  change ‖⟪_, M _ _⟫_ℂ - _‖ ≤ _
  rw [hm]
  have cov := neutral_covariance A S Q T rfl hs (hr A) (M (F.word j)) (M (G.word k)) g
  apply cov.trans
  have h := mul_le_mul (slabProduct_bound β zeroFlux B.top_pos hn (F.word j))
    (slabProduct_bound β zeroFlux B.top_pos hn (G.word k)) (norm_nonneg _) (by
      rw [WordFamily.word_norm_product]; positivity)
  nlinarith only [mul_le_mul_of_nonneg_right h (Real.exp_pos (-r*g)).le]
end Words

theorem mixed_covariance {β : ℝ} (hβ : 0 < β) (Γ : CubicPeriodSublattice)
    {I J : Type} [Fintype I] [Fintype J] {u w : ℕ}
    (F : WordFamily (fun _ => Γ.side) Γ.side I u) (H : WordFamily (fun _ => Γ.side) Γ.side J w)
    (x : I → ℂ) (y : J → ℂ) (s : ZMod Γ.side) (g : ℕ)
    (G P : JointSlice (fun _ => Γ.side) (Fin Γ.side) → ℝ)
    (hf : ∀ z, (G z : ℂ) = F.value x s z)
    (hh : ∀ z, (P z : ℂ) = H.value y (s+((u+g : ℕ) : ZMod Γ.side)) z)
    {r K M : ℝ} (fc : F.cost x ≤ K) (hc : H.cost y ≤ M)
    (slots : Slots hβ Γ r) {z : ℝ} (hr : 0 < z) (gap : (z : EReal) ≤ (spectrum hβ Γ).gap)
    (size : 4*(u+g+w+1)+6 ≤ Γ.side) (small : (spectrum hβ Γ).thermal (Γ.side/2) ≤ 1) :
    ‖periodicMean Γ β (fun z => G z * P z) - periodicMean Γ β G * periodicMean Γ β P‖ ≤
      K*M*(2*Real.exp (-r*g)) + covarianceError K M u w g z *
        Real.sqrt (1/(Γ.side : ℝ)+(spectrum hβ Γ).thermal (Γ.side/2)) := by
  obtain ⟨A,Q,_,trace⟩ := common_resolution hβ Γ
  let S := F.separated H g
  let v := fun p : I × J => x p.1*y p.2
  have hfg (z) : ((G z * P z : ℝ) : ℂ) = S.value v s z := by
    rw [Complex.ofReal_mul,hf,hh,WordFamily.separated_value]
  have fg : F.cost x * H.cost y ≤ K*M :=
    mul_le_mul fc hc (H.cost_nonneg y) ((F.cost_nonneg x).trans fc)
  have sc : S.cost v ≤ K*M := (F.separated_cost H x y g (by omega)).trans_le fg
  have eFG := polynomial_periodic Q trace S v s _ hfg sc hr gap size small
  have eF := polynomial_periodic Q trace F x s G hf fc hr gap (by omega) small
  have eH := polynomial_periodic Q trace H y _ P hh hc hr gap (by omega) small
  have vac := neutral_vacuum Q F H x y g (by omega) slots
  obtain ⟨E,_,hE⟩ := anchoredCubeTimeIndex Γ 0
  simp only [zero_add] at hE
  have Gbound (z) : ‖G z‖ ≤ K := by
    rw [← Complex.norm_real,hf]; exact (F.norm_value_le x s (by omega) E hE z).trans fc
  apply periodic_covariance_of_three_means _ _ _ _ _ _ (norm_periodicMean_le Γ β (by omega) G Gbound)
    ((norm_vacuumValue_le Q H y).trans hc) eFG eF eH
  exact vac.trans (mul_le_mul_of_nonneg_right fg (by positivity))

#print axioms neutral_covariance
#print axioms neutral_vacuum
#print axioms mixed_covariance
end
end GapChain.Thermal
