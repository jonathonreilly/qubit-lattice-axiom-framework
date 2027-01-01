import StapleBinary

/-! A version with actual binary answers on the pins.
Approximate a closed threshold from above, including its atoms. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Binary
open Filter Topology

def soft (i n : ℕ) (x : ℝ) := max 0 (min 1 (1 + (n:ℝ) * (x-((i:ℝ)+1))))

def smooth (z : Obs G N) (i n : ℕ) : Obs G N :=
  ⟨fun U => soft i n (z U), by unfold soft; fun_prop⟩

theorem exact_bit (x : ℝ) (i : ℕ) : ∀ᶠ n : ℕ in atTop, soft i n x = bit x i := by
  by_cases e : (i:ℝ)+1 ≤ x
  · refine .of_forall fun n => ?_
    have a := mul_nonneg (Nat.cast_nonneg (α:=ℝ) n) (sub_nonneg.mpr e)
    simp [soft,bit,e,min_eq_left (by linarith only [a] :
      1 ≤ 1+(n:ℝ)*(x-((i:ℝ)+1)))]
  have h : 0 < (i:ℝ)+1-x := sub_pos.mpr (not_le.mp e)
  filter_upwards [tendsto_natCast_atTop_atTop.eventually_ge_atTop (1/((i:ℝ)+1-x))] with n b
  have a : 1+(n:ℝ)*(x-((i:ℝ)+1)) ≤ 0 := by linarith only [(div_le_iff₀ h).mp b]
  rw [bit,if_neg e,soft,max_eq_left ((min_le_right _ _).trans a)]

theorem approximate (z : Obs G N) (i : ℕ) :
    Tendsto (fun n => err β (flag z i) (smooth z i n)) atTop (𝓝 0) := by
  let μ := law G N β
  let F (n : ℕ) (U : Field G N) := |flag z i U - smooth z i n U|
  have m (n : ℕ) : Integrable (F n) μ :=
    ((bit_int β z i).sub' (integrable μ (smooth z i n).continuous)).abs
  have b (n : ℕ) : ∀ᵐ U ∂μ, ‖F n U‖ ≤ 1 := by
    apply ae_of_all
    intro U
    rw [Real.norm_eq_abs]
    change abs (abs (bit (z U) i - soft i n (z U))) ≤ 1
    rw [abs_abs,abs_le]
    have a : 0 ≤ soft i n (z U) := le_max_left _ _
    have c : soft i n (z U) ≤ 1 := max_le zero_le_one (min_le_left _ _)
    unfold bit
    split <;> constructor <;> linarith only [a,c]
  have l : ∀ᵐ U ∂μ, Tendsto (fun n => F n U) atTop (𝓝 0) := by
    apply ae_of_all
    intro U
    apply (tendsto_const_nhds (x:=(0:ℝ))).congr'
    filter_upwards [exact_bit (z U) i] with n a
    change 0 = |bit (z U) i - soft i n (z U)|
    rw [a,sub_self,abs_zero]
  have t := tendsto_integral_of_dominated_convergence (F:=F) (f:=fun _ => 0)
    (fun _ => (1:ℝ)) (fun n => (m n).aestronglyMeasurable) (integrable_const _) b l
  rwa [integral_zero] at t

def Decisions (A B H : Region N) (K : ℝ) : Prop :=
  ∀ (x y : Obs G N), A.reads x → B.reads y → ∀ i : ℕ,
    ∃ z : Obs G N, H.reads z ∧ err β (flag x i) (flag z i) ≤ K * err β (flag x i) (flag y i)

theorem compare {A B H : Region N} {K : ℝ} (d : Decisions β A B H K) :
    Compare β A B H K := by
  intro x y r t i ε p
  obtain ⟨z,k,b⟩ := d x y r t i
  obtain ⟨n,a⟩ := ((approximate β z i).eventually (gt_mem_nhds p)).exists
  let v := smooth z i n
  refine ⟨v,fun U V => congrArg (soft i n) (k U V),?_⟩
  have h := bit_int β x i
  have j := bit_int β z i
  have l := integrable (law G N β) v.continuous
  have u := integral_mono ((h.sub' l).abs) (((h.sub' j).abs).add ((j.sub' l).abs))
    (fun U => abs_sub_le (flag x i U) (flag z i U) (v U))
  simp only [Pi.add_apply] at u
  rw [integral_add (h.sub' j).abs (j.sub' l).abs] at u
  exact u.trans (add_le_add b a.le)

#print axioms approximate
#print axioms compare
end Binary
end ObliqueWilson.Time.Staple
