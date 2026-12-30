import Width
import GapChain.Stage2
import GapChain.Stage3b

namespace GapChain.ShortSteps
open Filter Stage3 Wilson.Assembly
open YangMills YangMills.Construction TransferOperators SeparatedTuples LimitTheorem
noncomputable section

/-- The only two volumes in the ordinary Wilson test. -/
def ordinary (β : ℝ) (n : ℕ) : Prop :=
  Wilson.Z β n (cube (2*n)) ^ 2 ≤ (23/22) * Wilson.Z β (2*n) (cube (2*n))

/-- Alternative using the Pfaffian sum at the same two volumes. -/
def signedTest (β : ℝ) (n : ℕ) : Prop :=
  kappaWeight β (boxSides (cube (2*n)) n) ^ 2 ≤
    (23/22) * kappaWeight β (boxSides (cube (2*n)) (2*n))

theorem ordinary_wide {β : ℝ} (hβ : 0 < β) {n u : ℕ} (hn : 800 ≤ n)
    (ht : ordinary β n) (hu : 512*n ≤ u) :
    ((torusData β hβ).spectrum (cube (512*u))).thermal u ≤ 1/2 := by
  have hv : (cube (2*n)).Valid := by unfold Box.Valid cube; dsimp; omega
  apply wide _ (by omega)
  apply propagate _ hn _ hu
  unfold passes
  rw [torusData_weight _ _ _ hv (by omega), torusData_weight _ _ _ hv (by omega),
    show (1:ℝ)+1/22 = 23/22 by norm_num]
  exact ht

theorem signed_cube (Γ : CubicPeriodSublattice) {β : ℝ} (hβ : 0 < β)
    {n b : ℕ} (hn : 800 ≤ n) (ht : signedTest β n)
    (hb : 512*n ≤ b) (he : 2*b = Γ.side) : KappaSeedOnCube Γ β := by
  obtain ⟨T,hT,_⟩ := rectangularTorusData hβ
  have hv : (cube (2*n)).Valid := by unfold Box.Valid cube; dsimp; omega
  have test : passes (T.spectrum (cube (2*n))) n (1/22) := by
    unfold passes
    rw [hT.weight _ hv _ (by omega), hT.weight _ hv _ (by omega),
      show (1:ℝ)+1/22 = 23/22 by norm_num]
    exact ht
  have hs := propagate T hn test hb
  rw [seed_eq_thermal β T hT Γ (by omega) he] at hs
  refine ⟨Stage4.periodicTransfer_norm_pos Γ hβ, ?_⟩
  rw [show Γ.side / 2 = b by omega]
  exact hs.trans (by norm_num)

/-- A uniform physical upper bound. For a given test, the size n
may vary along the unbounded set of indices. -/
def Occurs (test : ℝ → ℕ → Prop) (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (A : ℕ) : Prop :=
  ∃ᶠ j in atTop, ∃ n, 800 ≤ n ∧ n ≤ A * L^(K j : ℕ) ∧ test (betaAt L M (K j) g₀) n

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem from_ordinary (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {A : ℕ} (ha : 0 < A)
    (ho : Occurs ordinary L M g₀ K A) :
    KappaSeedAlong L M g₀ (262144*A) K := by
  have hmono : StrictMono fun j => (K j : ℕ) := fun _ _ hij => h.strictMono hij
  have hlate := hmono.tendsto_atTop (eventually_ge_atTop 70)
  have hd : 4 ∣ 262144*A := dvd_mul_of_dvd_left (by decide) _
  unfold Occurs at ho
  refine ⟨by positivity, hd, (ho.and_eventually hlate).mono ?_⟩
  rintro j ⟨⟨n,hn,hb,ht⟩,hj⟩ Γ hΓ
  have hlarge : 2^70 ≤ Γ.side := calc
    (2:ℕ)^70 ≤ 2^(K j : ℕ) := Nat.pow_le_pow_right (by decide) hj
    _ ≤ L^(K j : ℕ) := Nat.pow_le_pow_left (by have := hL.2; omega) _
    _ ≤ (262144*A)*L^(K j : ℕ) := Nat.le_mul_of_pos_left _ (by positivity)
    _ = Γ.side := hΓ.symm
  have hf : 4 ∣ Γ.side := hΓ ▸ dvd_mul_of_dvd_left hd _
  let u := 512*(A*L^(K j : ℕ))
  have hu : 512*n ≤ u := Nat.mul_le_mul_left _ hb
  have he : 512*u = Γ.side := by rw [hΓ]; unfold u; ring
  apply Stage4.kappaSeed_of_neutralPhysicalSeed Γ (h.beta_pos j) hf hlarge
  exact neutral_of_wide Γ (h.beta_pos j) (by omega) he
    (ordinary_wide (h.beta_pos j) hn ht hu)

theorem from_signed (h : Inputs L M g₀ K ν S) {A : ℕ} (ha : 0 < A)
    (ho : Occurs signedTest L M g₀ K A) :
    KappaSeedAlong L M g₀ (1024*A) K := by
  unfold Occurs at ho
  refine ⟨by positivity, dvd_mul_of_dvd_left (by decide) _, ho.mono ?_⟩
  rintro j ⟨n,hn,hb,ht⟩ Γ hΓ
  apply signed_cube Γ (h.beta_pos j) hn ht (Nat.mul_le_mul_left 512 hb)
  rw [hΓ]
  ring

def Gapped (S : CumulantFamily) (ℓ : ℕ) : Prop :=
  0 < gapRate ℓ ∧ HasMassGap (centredOf S) (gapRate ℓ) ∧ HasUniqueVacuum (centredOf S)

theorem conclude (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {ℓ : ℕ} (hs : KappaSeedAlong L M g₀ ℓ K) :
    Gapped S ℓ := by
  have hm := gapRate_pos hs.1
  have hg := Stage2.massGap_of_expClusters hL h hm (Stage3b.expClusters_of_kappaSeed hL h hs)
  exact ⟨hm,hg,hg.uniqueVacuum hm⟩

/-- The witnesses precede all the size bounds. -/
def Result (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    ∀ A : ℕ, 0 < A →
      (Occurs ordinary L M g₀ K A → Gapped S (262144*A)) ∧
      (Occurs signedTest L M g₀ K A → Gapped S (1024*A))

theorem su2 : FixedObservableLimit Result := by
  obtain ⟨L₀,h⟩ := YangMills.su2_fixed_observable_continuum_limit
  refine ⟨max L₀ 13, fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  have hadm : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd,(le_max_right ..).trans hL⟩
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg₀ => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw⟩ := (fixedObservableContinuum_iff L M g₀).mp (hlim g₀ hg₀)
  exact ⟨K,v,ν,S,X₂,X₄,hw,fun _ ha =>
    ⟨fun ht => conclude hadm hw.inputs (from_ordinary hadm hw.inputs ha ht),
     fun ht => conclude hadm hw.inputs (from_signed hw.inputs ha ht)⟩⟩

#print axioms ordinary_wide
#print axioms signed_cube
#print axioms from_ordinary
#print axioms from_signed
#print axioms conclude
#print axioms su2
end
end GapChain.ShortSteps
