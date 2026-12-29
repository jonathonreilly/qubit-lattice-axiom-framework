import Signal

/-! A spatial difference through a nonzero lattice displacement leaves
the asymptotic squared contraction threshold of each test unchanged. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}
    {C : SystemsWithFiveBounds.LimitConstants} {r : ℝ} {N : ℕ} {Z : PositiveSpan}

/-- A prefactor is immaterial for the threshold. -/
theorem bound_iff (hs : HasUniqueVacuum σ) (hr : 0 < r) :
    (∀ k, Phase.defect σ r Z k ≤ 0) ↔
      ∃ b : ℝ, ∀ k, obs σ Z k ≤ b * r^k := by
  constructor
  · intro h
    refine ⟨obs σ Z 0,fun k => ?_⟩
    induction k with
    | zero => simp
    | succ k ih =>
      exact (sub_nonpos.mp (h k)).trans
        ((mul_le_mul_of_nonneg_left ih hr.le).trans_eq (by rw [pow_succ]; ring))
  · rintro ⟨b,hb⟩ k
    let f (i) := obs σ Z i / r^i
    have hv (i : ℕ) : 2 * f (i+1) ≤ f i + f (i+2) := by
      unfold f
      rw [pow_succ r (i+1),pow_succ r i]
      field_simp
      linarith only [Phase.obs_curved hs Z r i]
    have h := bounded_drop hv (c := b) (fun i => (div_le_iff₀ (pow_pos hr _)).mpr (hb i)) k
    unfold f at h
    rw [pow_succ,← div_div,div_right_comm] at h
    have he := (div_le_div_iff_of_pos_right (pow_pos hr k)).mp h
    exact sub_nonpos.mpr ((div_le_iff₀ hr).mp he |>.trans_eq (mul_comm _ _))

theorem spread (hr : HasReconstruction σ p) (X : PositiveSpan) (N j k : ℕ) :
    obs σ (iter (j*N) X 1) k ≤ (j:ℝ)^2 * obs σ (iter N X 1) k := by
  let x := Phase.pulse σ p X k
  let U (i) := spaceShift σ p (space (i*N))
  have he (a) : obs σ (iter a X 1) k = ‖x - spaceShift σ p (space a) x‖^2 := by
    rw [readout hr]
    exact congrArg (fun w => ‖w‖^2) (pulse_iter hr a X 0 k)
  have h (m : ℕ) : ‖x - U m x‖ ≤ m * ‖x - spaceShift σ p (space N) x‖ := by
    induction m with
    | zero =>
      have hz : space (0*N) = 0 := by ext i; fin_cases i <;> simp [space]
      simp only [U,hz,hr.2.2.1.2.2.2.1.map_zero,one_apply_eq_self]
      simp
    | succ m ih =>
      have hu : space ((m+1)*N) = space (m*N) + space N := by
        ext i
        fin_cases i <;> simp [space,Nat.succ_mul]
      have hh : U (m+1) x = U m (spaceShift σ p (space N) x) := by
        rw [show U (m+1) = _ from congrArg (spaceShift σ p) hu,
          hr.2.2.1.2.2.2.1.map_add,mul_apply_eq_comp]
      have hf : ‖U m x - U (m+1) x‖ = ‖x - spaceShift σ p (space N) x‖ := by
        rw [hh,← map_sub]
        exact shift_norm hr _ _
      rw [Nat.cast_succ,add_mul,one_mul]
      refine le_trans ?_ (add_le_add ih hf.le)
      simpa only [sub_add_sub_cancel] using norm_add_le (x - U m x) (U m x - U (m+1) x)
  rw [he,he,← mul_pow]
  exact pow_le_pow_left₀ (norm_nonneg _) (h j) 2

theorem remote (hr : HasReconstruction σ p)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (X : PositiveSpan) (k : ℕ) :
    Tendsto (fun n => obs σ (iter n X 1) k) atTop (𝓝 (2 * obs σ X k)) := by
  let v := Phase.pulse σ p X k
  have ht : Tendsto (fun n => ⟪v,spaceShift σ p (space n) v⟫_ℂ) atTop (𝓝 0) :=
    Phase.pulse_mix (σ := fun _ => σ) (hp := fun _ => p) (fun _ => hr) (fun _ => hc) X X k
  have h := (tendsto_const_nhds (x := 2 * obs σ X k)).sub
    (((Complex.continuous_re.tendsto _).comp ht).const_mul 2)
  rw [Complex.zero_re,mul_zero,sub_zero] at h
  apply h.congr
  intro n
  have he : obs σ (iter n X 1) k = ‖v - spaceShift σ p (space n) v‖^2 := by
    rw [readout hr]
    exact congrArg (fun w => ‖w‖^2) (pulse_iter hr n X 0 k)
  rw [he,norm_sub_sq (𝕜 := ℂ),shift_norm hr,show obs σ X k = ‖v‖^2 from readout hr _ _]
  change 2 * ‖v‖^2 - 2 * (⟪v,spaceShift σ p (space n) v⟫_ℂ).re =
    ‖v‖^2 - 2 * (⟪v,spaceShift σ p (space n) v⟫_ℂ).re + ‖v‖^2
  ring

theorem unchanged (hs : HasUniqueVacuum σ)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (hr : 0 < r) (hn : 0 < N) (X : PositiveSpan) :
    (∀ k, Phase.defect σ r (iter N X 1) k ≤ 0) ↔ ∀ k, Phase.defect σ r X k ≤ 0 := by
  obtain ⟨p,hp,_⟩ := id hs
  constructor
  · intro h
    obtain ⟨b,hb⟩ := (bound_iff hs hr).mp h
    have he (j) : ∀ k, Phase.defect σ r (iter (j*N) X 1) k ≤ 0 := by
      apply (bound_iff hs hr).mpr
      refine ⟨(j:ℝ)^2 * b,fun k => ?_⟩
      rw [mul_assoc]
      exact (spread hp X N j k).trans (mul_le_mul_of_nonneg_left (hb k) (sq_nonneg _))
    have ht : Tendsto (fun j => j*N) atTop atTop :=
      tendsto_atTop_mono (fun j => Nat.le_mul_of_pos_right j hn) tendsto_id
    intro k
    have hd := ((remote hp hc X (k+1)).sub ((remote hp hc X k).const_mul r)).comp ht
    have hl := le_of_tendsto hd (Eventually.of_forall fun j => he j k)
    unfold Phase.defect
    linarith only [hl]
  · intro h
    obtain ⟨b,hb⟩ := (bound_iff hs hr).mp h
    apply (bound_iff hs hr).mpr
    refine ⟨4*b,fun k => ?_⟩
    let v := Phase.pulse σ p X k
    have he : obs σ (iter N X 1) k = ‖v - spaceShift σ p (space N) v‖^2 := by
      rw [readout hp]
      exact congrArg (fun w => ‖w‖^2) (pulse_iter hp N X 0 k)
    have hv : obs σ X k = ‖v‖^2 := readout hp _ _
    rw [he,mul_assoc]
    apply le_trans _ (mul_le_mul_of_nonneg_left (hb k) (by norm_num : (0:ℝ) ≤ 4))
    refine (pow_le_pow_left₀ (norm_nonneg _) (norm_sub_le _ _) 2).trans ?_
    rw [shift_norm hp,hv]
    exact le_of_eq (by ring)

theorem threshold (hs : HasUniqueVacuum σ)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (hr : 0 < r) (hn : 0 < N) (X : PositiveSpan) (m : ℕ) :
    (∀ k, Phase.defect σ r (iter N X m) k ≤ 0) ↔ ∀ k, Phase.defect σ r X k ≤ 0 := by
  induction m with
  | zero => rfl
  | succ m ih => exact (unchanged hs hc hr hn (iter N X m)).trans ih

#print axioms bound_iff
#print axioms spread
#print axioms remote
#print axioms unchanged
#print axioms threshold
end
end SpatialRank
