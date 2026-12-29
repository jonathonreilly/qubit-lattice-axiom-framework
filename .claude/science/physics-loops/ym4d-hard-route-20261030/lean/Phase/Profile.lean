import Series
import Peak
import Dissipation

/-! A single preparation detects the optimal exponential factor. Both
the component and the approximant may be chosen after the lag. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {A : DecompositionData} {S : CumulantFamily} {q r : ℝ}

theorem propagate {a : ℕ → ℝ} (hr : 0 < r) (ht : Curvature a r)
    {B : ℝ} (ha : a 0 ≤ B) {k : ℕ} (hk : B * r^k < a k) :
    ∀ j ≥ k, B * r^j < a j := by
  intro j hj
  induction j, hj using Nat.le_induction with
  | base => exact hk
  | succ j _ ih =>
    have he : r * a 0 < r * (a j / r^j) :=
      mul_lt_mul_of_pos_left (ha.trans_lt ((lt_div_iff₀ (pow_pos hr j)).mpr ih)) hr
    have hd : 0 < (j:ℝ) * slope r a j := by linarith only [he,secant hr ht j]
    have hp := pos_of_mul_pos_right hd (Nat.cast_nonneg j)
    unfold slope at hp
    have hf := (lt_div_iff₀ (pow_pos hr j)).mp hp
    rw [pow_succ,← mul_assoc,mul_comm _ r]
    linarith only [hf,mul_lt_mul_of_pos_left ih hr]

def Occurs (A : DecompositionData) (Z : ℕ → PositiveSpan) (r : ℝ) : Prop :=
  ∃ B : ℝ, ∀ K : ℕ, ∃ k ≥ K, ∀ I : ℕ, ∃ i ≥ I, ∃ ξ, obs (A.comp ξ) (Z i) k ≤ B * r^k

theorem upper (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ)) (hq : Best A q)
    (hu : q ≤ r) {Z : ℕ → PositiveSpan} (hz : Prepared A Z) : Occurs A Z r := by
  obtain ⟨ξ,hξ⟩ := hq.2.2.1
  refine ⟨1,fun k => ⟨k,le_rfl,fun i => ⟨i,le_rfl,ξ,?_⟩⟩⟩
  induction k with
  | zero => simpa using initial hs hz i ξ
  | succ k ih =>
    obtain ⟨W,hW⟩ := age q k (Z i)
    have hv := hξ W
    rw [hW _ (hs ξ)] at hv
    have hn : 0 ≤ obs (A.comp ξ) (Z i) k := by rw [← square (hs ξ)]; exact sq_nonneg _
    rw [pow_succ,← mul_assoc,mul_comm _ r]
    exact (sub_nonpos.mp hv).trans ((mul_le_mul_of_nonneg_right hu hn).trans
      (mul_le_mul_of_nonneg_left ih (hq.1.le.trans hu)))

theorem profile (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hq : Best A q) :
    ∃ Z, Prepared A Z ∧ ∀ r : ℝ, 0 < r → (Occurs A Z r ↔ q ≤ r) := by
  have hs := Excitation.unique h A ha
  obtain ⟨Z,hz,hw⟩ := sequence h ha hq
  refine ⟨Z,hz,fun r hr => ⟨?_,fun hu => upper hs hq hu hz⟩⟩
  rintro ⟨B,hb⟩
  by_contra! hu
  obtain ⟨n,hn⟩ := exists_nat_gt (max B (q / (q-r)))
  have hp : 0 < (n:ℝ)+2 := by positivity
  have hl : r < target q n := by
    have he := (div_lt_iff₀ (sub_pos.mpr hu)).mp (lt_of_le_of_lt (le_max_right _ _) hn)
    unfold target
    rw [lt_sub_comm,div_lt_iff₀ hp]
    linarith only [hu,he]
  obtain ⟨k,hk⟩ := hw n
  obtain ⟨j,hj,hj'⟩ := hb k
  obtain ⟨i,hi,ξ,hξ⟩ := hj' (n+1)
  have ht := obs_curved (hs ξ) (Z i) (target q n)
  have hn' : 1 ≤ (n:ℝ)+2 := by linarith only [Nat.cast_nonneg (α := ℝ) n]
  have he := propagate (hr.trans hl) ht ((initial hs hz i ξ).trans hn') (hk i hi ξ) j hj
  have hB : B ≤ (n:ℝ)+2 := by linarith only [lt_of_le_of_lt (le_max_left _ _) hn]
  exact he.not_ge (hξ.trans (mul_le_mul hB (pow_le_pow_left₀ hr.le hl.le j)
    (pow_pos hr _).le hp.le))

def Pointwise (A : DecompositionData) : Prop :=
  ∀ Z, Prepared A Z → ∃ r : ℝ, 0 < r ∧ r < 1 ∧ Occurs A Z r

theorem pointwise_iff (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hq : Best A q) :
    Pointwise A ↔ ∃ m : ℝ, 0 < m ∧ ∃ ξ, HasMassGap (A.comp ξ) m := by
  rw [positive_iff h ha hq]
  constructor
  · intro hp
    obtain ⟨Z,hz,he⟩ := profile h ha hq
    obtain ⟨r,hr,hu,hr'⟩ := hp Z hz
    exact ((he r hr).mp hr').trans_lt hu
  · intro hu Z hz
    exact ⟨q,hq.1,hu,upper (Excitation.unique h A ha) hq le_rfl hz⟩

def Result (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    ∃ (A : DecompositionData) (D : SystemsWithFiveBounds.LimitConstants) (q : ℝ),
      A.IsCanonical (centredOf S) ∧ D.Valid ∧ Best A q ∧
      (∀ ξ, Moving (A.comp ξ) ∧ ∃ T : ConfigSpace.FlatSequence,
        SystemsWithFiveBounds.HasSchwingerSequence (A.comp ξ) T ∧
        SystemsWithFiveBounds.OSAxioms D T) ∧
      ((∃ m : ℝ, 0 < m ∧ ∃ ξ, HasMassGap (A.comp ξ) m) ↔ q < 1) ∧
      (∀ m : ℝ, 0 < m →
        (Trial (centredOf S) m ↔ q ≤ Real.exp (-m)^2) ∧
        (Trial (centredOf S) m ↔ ∃ ξ, HasMassGap (A.comp ξ) m) ∧
        ((∃ ξ, HasMassGap (A.comp ξ) m) ↔
          ∀ Z, ∃ ξ, defect (A.comp ξ) (Real.exp (-m)^2) Z 0 ≤ 0)) ∧
      (∀ r : ℝ, 0 < r → r < q → Slow A (values L M g₀ K v) r) ∧
      (∀ Z, ∃ B : ℝ, 0 ≤ B ∧ Weighted A Z B) ∧
      (∀ Z B, Weighted A Z B → ∀ ξ k,
        obs (A.comp ξ) Z k ^ 5 ≤ 32 * B^2 * (obs (A.comp ξ) Z k - obs (A.comp ξ) Z (k+1))^4) ∧
      (∀ Z B, Weighted A Z B → ∀ ξ r, 0 < defect (A.comp ξ) r Z 0 →
        obs (A.comp ξ) Z 0 ≤ 32 * B^2 * (1-r)^4) ∧
      (∃ Z, Prepared A Z ∧ ∀ r : ℝ, 0 < r → (Occurs A Z r ↔ q ≤ r)) ∧
      ((∃ N, Peaks A N) ↔ ∃ m : ℝ, 0 < m ∧ ∃ ξ, HasMassGap (A.comp ξ) m) ∧
      (∀ N, Peaks A N → ∃ ξ, HasMassGap (A.comp ξ) (mass N)) ∧
      (Pointwise A ↔ ∃ m : ℝ, 0 < m ∧ ∃ ξ, HasMassGap (A.comp ξ) m)

theorem su2 : FixedObservableLimit Result := by
  obtain ⟨L₀,h⟩ := Excitation.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,_,_,Z,_,_,_,hallA⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,?_⟩
  have hcopy := hw
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,A,D,hD,hA,hseq,_⟩ := hcopy
  obtain ⟨all,_,_⟩ := hallA A hA
  obtain ⟨q,hq⟩ := optimum hA (fun x => (all x).1) (fun x => (all x).2.1)
  obtain ⟨_,_,hc⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  exact ⟨A,D,q,hA,hD,hq,fun ξ => ⟨moving (all ξ).1 (all ξ).2.1,hseq ξ⟩,
    positive_iff hs hA hq,fun m hm => ⟨best_rates hs hA hq hm,trial_iff hs hA hm,select hs hA hm⟩,
    (fun r hr hu => uniform hw hs hA hq hr hu),
    bounded hA (fun ξ => (all ξ).1) (fun ξ => (hp A hA ξ).clustering),
    (fun _ _ => dissipation (fun ξ => (all ξ).1)),
    (fun _ _ hw' ξ _ => small_initial (fun x => (all x).1) hw' ξ),profile hs hA hq,
    peaks_iff hs hA,(fun _ => from_peaks hs hA),pointwise_iff hs hA hq⟩

#print axioms propagate
#print axioms upper
#print axioms profile
#print axioms pointwise_iff
#print axioms su2
end
end Phase
