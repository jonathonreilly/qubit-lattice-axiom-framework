import Thermal.Aspect
import Thermal.Extremum

/-! For the cube spectrum this is 1+N(E) ≤ exp(s E) for all E ≥ 0.
The extra one is essential even for a single excited state. -/

namespace GapChain.Thermal
open Filter ShortSteps
noncomputable section

def RankBound (B : BoxSpectrum) (s : ℕ) : Prop :=
  ∀ I : Finset ℕ, ∀ x : ℝ, 0 ≤ x → x ≤ 1 →
    (∀ i ∈ I, x ≤ B.ratio i) → (I.card + 1 : ℝ) * x^s ≤ 1

theorem rank_of_half {B : BoxSpectrum} {s : ℕ} (hs : 3 ≤ s)
    (h : B.thermal s ≤ 1/2) : RankBound B s := by
  intro I x hx hu hi
  by_cases hn : I.Nonempty
  · obtain ⟨j,hj⟩ := hn
    have hsum := Finset.sum_le_sum (s := I)
      (fun i h' => pow_le_pow_left₀ hx (hi i h') s)
    rw [Finset.sum_const,nsmul_eq_mul] at hsum
    have hb := hsum.trans ((B.summable hs).sum_le_tsum I
      (fun i _ => pow_nonneg (B.nonneg i) _))
    change I.card * x ^ s ≤ B.thermal s at hb
    linarith [(pow_le_pow_left₀ hx (hi j hj) s).trans (B.member_le hs j)]
  · rw [Finset.not_nonempty_iff_eq_empty.mp hn]
    simpa using pow_le_one₀ (n := s) hx hu

theorem rank_single {B : BoxSpectrum} {s : ℕ} (h : RankBound B s) (i : ℕ) :
    B.ratio i ^ s ≤ 1/2 := by
  have hi := h {i} _ (B.nonneg i) (B.le_one i) (by simp)
  simp only [Finset.card_singleton,Nat.cast_one] at hi
  linarith

theorem rank_sum {B : BoxSpectrum} {s : ℕ} (h : RankBound B s) (I : Finset ℕ) :
    (I.card + 1 : ℝ) * (∑ i ∈ I, (B.ratio i ^ s)^2) ≤ I.card := by
  induction I using Finset.strongInductionOn with
  | _ I ih =>
    by_cases hn : I.Nonempty
    · obtain ⟨i,hi,hmin⟩ := Finset.exists_min_image I B.ratio hn
      have hrec := ih (I.erase i) (Finset.erase_ssubset hi)
      have hd : (I.card:ℝ) = ↑(I.erase i).card + 1 := by
        exact_mod_cast (Finset.card_erase_add_one hi).symm
      have ha := h I _ (B.nonneg i) (B.le_one i) hmin
      rw [hd] at ha
      have hh := pow_le_one₀ (n := 2) (by positivity [B.nonneg i]) ha
      rw [← Finset.sum_erase_add _ _ hi, hd]
      apply le_of_mul_le_mul_left _ (by positivity : 0 < (↑(I.erase i).card:ℝ)+1)
      have hu := mul_le_mul_of_nonneg_left hrec
        (by positivity : 0 ≤ (↑(I.erase i).card:ℝ)+1+1)
      have hp := mul_nonneg (by positivity : 0 ≤ (↑(I.erase i).card:ℝ)+1+1)
        (sq_nonneg (B.ratio i ^ s))
      linarith only [hh,hu,hp]
    · simp [Finset.not_nonempty_iff_eq_empty.mp hn]

theorem rank_trace {B : BoxSpectrum} {s : ℕ} (hs : 0 < s) (h : RankBound B s) :
    B.thermal (18*s) ≤ 1/65536 := by
  apply (B.summable (by omega : 3 ≤ 18*s)).tsum_le_of_sum_le
  intro I
  have hh : (∑ i ∈ I, (B.ratio i ^ s)^2) ≤ 1 := by
    apply le_of_mul_le_mul_left _ (by positivity : 0 < (I.card+1:ℝ))
    linarith [rank_sum h I]
  have he := mul_le_mul_of_nonneg_right hh (by norm_num : (0:ℝ) ≤ 1/65536)
  rw [one_mul] at he
  refine le_trans ?_ he
  rw [Finset.sum_mul]
  refine Finset.sum_le_sum ?_
  intro i _
  rw [mul_comm 18 s,pow_mul,show 18 = 2+16 by decide,pow_add]
  exact mul_le_mul_of_nonneg_left ((pow_le_pow_left₀
    (pow_nonneg (B.nonneg i) s) (rank_single h i) 16).trans_eq (by norm_num)) (sq_nonneg _)

#print axioms rank_of_half
#print axioms rank_single
#print axioms rank_sum
#print axioms rank_trace
end
end GapChain.Thermal
