import StapleThreeGap

/-! Permit a common probability of error on the Wilson law.
The pin decision may depend on the question and threshold. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

def Cuts (A B H : Region N) (K δ : ℝ) : Prop :=
  ∀ (x y : Obs G N), A.reads x → B.reads y → ∀ i : ℕ,
    ∃ z : Obs G N, H.reads z ∧
      err β (flag x i) (flag z i) ≤ K * err β (flag x i) (flag y i) + δ

variable {A B H : Region N} {K δ : ℝ}

theorem exact_cuts (h : Decisions β A B H K) : Cuts β A B H K 0 := by
  simpa only [Cuts,Decisions,add_zero] using h

theorem reverse (h : Cuts β A B H K δ) : Cuts β B A H (K+1) δ := by
  intro x y hx hy i
  obtain ⟨z,hz,v⟩ := h y x hy hx i
  refine ⟨z,hz,?_⟩
  have a := bit_int β x i
  have b := bit_int β y i
  have c := bit_int β z i
  have l := integral_mono ((a.sub' c).abs) (((a.sub' b).abs).add ((b.sub' c).abs))
    (fun U => abs_sub_le (flag x i U) (flag y i U) (flag z i U))
  simp only [Pi.add_apply] at l
  rw [integral_add (a.sub' b).abs (b.sub' c).abs] at l
  have e : err β (flag y i) (flag x i) = err β (flag x i) (flag y i) := by
    simp only [err,abs_sub_comm (flag y i _)]
  rw [e] at v
  unfold err at v ⊢
  linarith only [l,v]

theorem enlarge (h : Cuts β A B H K δ) {k : ℝ} (hk : K ≤ k) :
    Cuts β A B H k δ := by
  intro x y r t i
  obtain ⟨z,l,b⟩ := h x y r t i
  have v : 0 ≤ err β (flag x i) (flag y i) := integral_nonneg (fun _ => abs_nonneg _)
  exact ⟨z,l,b.trans (add_le_add (mul_le_mul_of_nonneg_right hk v) le_rfl)⟩

theorem coarse (h : Cuts β A B H K δ) (p : 0 ≤ K)
    {x y : Obs G N} (r : A.reads x) (t : B.reads y)
    {n : ℕ} (b : fits x n) (c : fits y n) :
    ∃ z : Obs G N, H.reads z ∧ err β x z ≤ K*err β x y + n*δ + (K+2) := by
  let ε : ℝ := 1/(n+1:ℝ)
  have e : 0 < ε := by unfold ε; positivity
  have a (i : ℕ) : ∃ v : Obs G N, H.reads v ∧
      err β (flag x i) v ≤ K*err β (flag x i) (flag y i) + δ + ε := by
    obtain ⟨z,l,d⟩ := h x y r t i
    obtain ⟨m,u⟩ := ((approximate β z i).eventually (gt_mem_nhds e)).exists
    let v := smooth z i m
    refine ⟨v,fun U V => congrArg (soft i m) (l U V),?_⟩
    have g := bit_int β x i
    have j := bit_int β z i
    have w := integrable (law G N β) v.continuous
    have f := integral_mono ((g.sub' w).abs) (((g.sub' j).abs).add ((j.sub' w).abs))
      (fun U => abs_sub_le (flag x i U) (flag z i U) (v U))
    simp only [Pi.add_apply] at f
    rw [integral_add (g.sub' j).abs (j.sub' w).abs] at f
    exact f.trans (add_le_add d u.le)
  choose v kv dv using a
  refine ⟨∑ i ∈ range n, v i,?_,?_⟩
  · intro U V
    simp only [ContinuousMap.sum_apply,show ∀ i, v i (sew H.d H.k U V) = v i U from fun i => kv i U V]
  have j := sum_le_sum (s:=range n) fun i _ => dv i
  rw [sum_add_distrib,sum_add_distrib,← mul_sum,sum_const,sum_const,card_range,
    nsmul_eq_mul,nsmul_eq_mul] at j
  have d : ((n:ℝ)+1)*ε = 1 := mul_div_cancel₀ _ (by positivity)
  linarith only [total β x v n b,j,mul_le_mul_of_nonneg_left (cost β x y n b c) p,d,e]

#print axioms exact_cuts
#print axioms reverse
#print axioms enlarge
#print axioms coarse
end ObliqueWilson.Time.Staple.Radius
