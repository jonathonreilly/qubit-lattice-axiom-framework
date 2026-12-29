import Signal

/-! An arbitrary contraction factor at a specified age. The spacings
of the product can depend on the age, factor and previous choices. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {S : CumulantFamily} {A : DecompositionData} {σ : TupleFunctional}

theorem positive_energy (hs : HasUniqueVacuum σ) (X : PositiveSpan) (k : ℕ) :
    0 ≤ Phase.energy σ X k := by
  obtain ⟨_,hr,_⟩ := hs
  rw [Phase.energy,pairing hr,orbit]
  exact sq_nonneg _

theorem product_rate (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (k : ℕ) (X Y : PositiveSpan) {a b : ℝ}
    (hx : ∀ x, Phase.energy (A.comp x) X (k+1) < a * Phase.energy (A.comp x) X k)
    (hy : ∀ x, Phase.energy (A.comp x) Y (k+1) < b * Phase.energy (A.comp x) Y k) :
    ∃ W : PositiveSpan, ∀ x, Phase.energy (A.comp x) W (k+1) <
      a*b * Phase.energy (A.comp x) W k := by
  have := ha.compact
  have := ha.metrizable
  obtain ⟨_,_,hb⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hb 1 ⟨zero_lt_one,le_rfl⟩
  have hu := Excitation.unique hs A ha
  choose p hr _ using fun x => hu x
  by_contra! bad
  choose y hbad using fun n => bad (Phase.times (space n) X Y)
  obtain ⟨u,_,m,hm,hy'⟩ := isCompact_univ.tendsto_subseq (x := y) (fun _ => Set.mem_univ _)
  have ht (i : ℕ) : Tendsto
      (fun j => Phase.energy (A.comp (y (m j))) (Phase.times (space (m j)) X Y) i)
      atTop (𝓝 (Phase.energy (A.comp u) X i * Phase.energy (A.comp u) Y i)) := by
    have h := Phase.product_seq (τ := fun j => A.comp (y (m j))) (b := fun j => p (y (m j)))
      (hr u) (fun j => hr (y (m j))) (fun j => ha.comp_permInvariant (y (m j)))
      (fun j => (hp A ha (y (m j))).clustering)
      (fun W => ((ha.continuous_comp W).tendsto u).comp hy') hm.tendsto_atTop (i+i) X Y X Y
    simp_rw [Phase.elem_square (hr u),fun j => Phase.elem_square (hr (y (m j))),← Complex.ofReal_mul] at h
    exact (Complex.continuous_re.tendsto _).comp h
  have he := le_of_tendsto_of_tendsto' ((ht k).const_mul (a*b)) (ht (k+1)) (fun j => hbad (m j))
  have hl := (positive_energy (hu u) X (k+1)).trans_lt (hx u)
  have h₁ := mul_le_mul_of_nonneg_right (hx u).le (positive_energy (hu u) Y (k+1))
  have h₂ := mul_lt_mul_of_pos_left (hy u) hl
  linarith only [he,h₁,h₂]

theorem multiply (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (k : ℕ)
    (X : PositiveSpan) {a : ℝ}
    (hx : ∀ x, Phase.energy (A.comp x) X (k+1) < a * Phase.energy (A.comp x) X k)
    (n : ℕ) :
    ∃ W : PositiveSpan, ∀ x, Phase.energy (A.comp x) W (k+1) <
      a^(n+1) * Phase.energy (A.comp x) W k := by
  induction n with
  | zero => exact ⟨X,by simpa using hx⟩
  | succ n ih =>
    obtain ⟨Y,hy⟩ := ih
    rw [pow_succ' a (n+1)]
    exact product_rate hs ha k X Y hx hy

theorem high_energy (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (k : ℕ) {b : ℝ} (hb : 0 < b) :
    ∃ W : PositiveSpan, ∀ x, Phase.energy (A.comp x) W (k+1) <
      b * Phase.energy (A.comp x) W k := by
  have := ha.compact
  have := inhabited ha
  obtain ⟨Z,hZ⟩ := common_test hs
  have h (x) := motion (Excitation.unique hs A ha x) (hZ A ha x)
  obtain ⟨δ,a,hd,ha₀,ha₁,hf⟩ := uniform_margin (average ha Z k).1 (average ha Z (k+1)).1
    (fun x => (h x (k+1)).1) (fun x => (h x k).2)
  obtain ⟨Y,hY⟩ := Phase.later_test (1+1) Z
  let X := Z + (-1:ℂ) • Y
  have he (x i) : Phase.energy (A.comp x) X i = obs (A.comp x) Z i := by
    obtain ⟨p,hr,_⟩ := Excitation.unique hs A ha x
    rw [Phase.energy,pairing hr,readout hr]
    unfold X
    rw [map_add,map_smul,neg_one_smul,hY _ _ hr,← sub_eq_add_neg]
    rfl
  have hx (x) : Phase.energy (A.comp x) X (k+1) < a * Phase.energy (A.comp x) X k := by
    rw [he,he]
    linarith only [(hf x).2,mul_pos ha₀ hd,hd]
  obtain ⟨n,hn⟩ := ((tendsto_pow_atTop_nhds_zero_of_lt_one ha₀.le ha₁).eventually_lt_const hb).exists
  obtain ⟨W,hw⟩ := multiply hs ha k X hx n
  refine ⟨W,fun x => (hw x).trans_le ?_⟩
  exact mul_le_mul_of_nonneg_right
    ((pow_le_pow_of_le_one ha₀.le ha₁.le (Nat.le_succ n)).trans hn.le)
    (positive_energy (Excitation.unique hs A ha x) _ _)

theorem upper_pulse (hs : HasUniqueVacuum σ) (X : PositiveSpan) (k : ℕ) :
    obs σ X (k+1) ≤ Phase.energy σ X (k+1) ∧
      Phase.energy σ X k - 2 * Phase.energy σ X (k+1) ≤ obs σ X k := by
  obtain ⟨p,hr,_⟩ := id hs
  have hf (i) : Phase.energy σ X (i+1) ≤ Phase.energy σ X i := by
    rw [Phase.energy,Phase.energy,pairing hr,pairing hr,orbit,orbit,advance (dynamics hr)]
    exact pow_le_pow_left₀ (norm_nonneg _) ((dynamics hr).contraction 1 _) _
  have he (i) : obs σ X i =
      Phase.energy σ X i - 2 * Phase.energy σ X (i+1) + Phase.energy σ X (i+2) := by
    simp only [obs,stencil,map_add,map_sub,Complex.add_re,Complex.sub_re,Phase.energy,two_mul]
  rw [he,he k]
  constructor
  · linarith only [hf (k+1+1),positive_energy hs X (k+1+1)]
  · exact le_add_of_nonneg_right (positive_energy hs _ _)

theorem arbitrary (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    {a : ℝ} (ha₀ : 0 < a) (H : ℕ) :
    ∃ W, ∀ i : Fin H, ∀ x, Phase.defect (A.comp x) a W (i.val+1) < 0 := by
  have hp : 0 < 1+2*a := by positivity
  obtain ⟨W,hw⟩ := high_energy hs ha H (div_pos ha₀ hp)
  refine ⟨W,fun i x => ?_⟩
  have hx := Excitation.unique hs A ha x
  have he := hw x
  rw [div_mul_eq_mul_div,lt_div_iff₀ hp] at he
  have hl := upper_pulse hx W H
  have ht : Phase.defect (A.comp x) a W H < 0 := by
    unfold Phase.defect
    linarith only [he,hl.1,mul_le_mul_of_nonneg_left hl.2 ha₀.le]
  by_contra! bad
  have h₀ : 0 ≤ Phase.slope a (obs (A.comp x) W) (i.val+1) :=
    div_nonneg bad (pow_pos ha₀ _).le
  have h₁ := h₀.trans (Phase.increasing ha₀ (Phase.obs_curved hx W a) i.isLt)
  have h₂ := (le_div_iff₀ (pow_pos ha₀ H)).mp h₁
  rw [zero_mul] at h₂
  exact ht.not_ge h₂

#print axioms positive_energy
#print axioms product_rate
#print axioms multiply
#print axioms high_energy
#print axioms upper_pulse
#print axioms arbitrary
end
end SpatialRank
