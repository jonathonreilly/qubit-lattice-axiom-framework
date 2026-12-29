import BetaMoment
import Tail
import Penalty

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {B : ℝ}

/-- Start from slow and iterate finite shifts and second differences.
Both filters act on a norm square, hence the even increments. -/
def filtered (a b k : ℕ) := betaMoment (2*a+k) (2*b+1)

theorem filtered_base : filtered 0 0 = slow := by
  funext k
  simpa [filtered,slow] using beta_start k

theorem filtered_shift (a b k : ℕ) :
    filtered (a+1) b k = filtered a b (k+2) := by
  unfold filtered
  rw [show 2*(a+1)+k = 2*a+(k+2) by omega]

theorem filtered_drop (a b k : ℕ) :
    filtered a b k - filtered a b (k+1) = betaMoment (2*a+k) (2*b+2) := by
  unfold filtered
  rw [← add_assoc]
  exact beta_difference _ _

theorem filtered_diff (a b) : diff (filtered a b) = filtered a (b+1) := by
  funext k
  have hd := filtered_drop a b k
  have hd' := filtered_drop a b (k+1)
  have he : betaMoment (2*a+k) (2*b+2) - betaMoment (2*a+(k+1)) (2*b+2) =
      filtered a (b+1) k := by
    unfold filtered
    rw [← add_assoc,beta_difference,show 2*b+2+1 = 2*(b+1)+1 by omega]
  unfold diff
  linarith only [hd,hd',he]

def ratioU (a b : ℕ) : ℝ := (2*(b:ℝ)+3)/(2*(a:ℝ)+2*(b:ℝ)+4)
def ratioV (a b : ℕ) : ℝ := (2*(a:ℝ)+1)/(2*(a:ℝ)+2*(b:ℝ)+5)

theorem comparison_readings (hb : 0 < B) (a b : ℕ) :
    ∃ c : ℝ, 0 < c ∧ c*(filtered a b 0 - filtered a b 1) = B ∧
      c * diff (filtered a b) 0 = B * ratioU a b ∧
      c * diff (filtered a b) 1 = B * ratioU a b * ratioV a b := by
  let d := betaMoment (2*a) (2*b+2)
  have hp : 0 < d := beta_positive _ _
  have hh : filtered a b 0 - filtered a b 1 = d := by simpa [d] using filtered_drop a b 0
  have hu : diff (filtered a b) 0 = ratioU a b * d := by
    rw [filtered_diff,filtered,add_zero,show 2*(b+1)+1 = 2*b+2+1 by omega,beta_right]
    unfold ratioU d
    push_cast
    ring_nf
  have hv : diff (filtered a b) 1 = ratioV a b * diff (filtered a b) 0 := by
    rw [filtered_diff,filtered,filtered,add_zero,beta_left]
    unfold ratioV
    push_cast
    ring_nf
  refine ⟨B/d,by positivity,by rw [hh,div_mul_cancel₀ _ hp.ne'],?_,?_⟩
  · rw [hu,mul_left_comm,div_mul_cancel₀ _ hp.ne',mul_comm]
  rw [hv,hu]
  field_simp

theorem ratio_limits (hb : 0 < B) :
    Tendsto (fun n => ratioU (indexA B n) n) atTop (𝓝 (1/(B+2))) ∧
    Tendsto (fun n => ratioV (indexA B n) n) atTop (𝓝 ((B+1)/(B+2))) := by
  let t (n : ℕ) := 1/((n:ℝ)+1)
  have ht : Tendsto t atTop (𝓝 0) := tendsto_one_div_add_atTop_nhds_zero_nat
  have ha := (index_ratio hb).const_mul 2
  have h₁ : Tendsto (fun n => 2 + t n) atTop (𝓝 2) := by simpa using ht.const_add 2
  have h₂ := (ha.add_const 2).add (ht.const_mul 2)
  have h₃ := (ha.add_const 2).add (ht.const_mul 3)
  constructor
  · have hl := h₁.div h₂ (by positivity)
    rw [show (2:ℝ)/(2*(B+1)+2+2*0) = 1/(B+2) by field_simp; ring] at hl
    apply hl.congr'
    refine Eventually.of_forall fun n => ?_
    simp only [Pi.div_apply,ratioU,t]
    field_simp
    ring
  have hl := (ha.add ht).div h₃ (by positivity)
  rw [show (2*(B+1)+0)/(2*(B+1)+2+3*0) = (B+1)/(B+2) by field_simp; ring] at hl
  apply hl.congr'
  refine Eventually.of_forall fun n => ?_
  simp only [Pi.div_apply,ratioV,t]
  field_simp
  ring

theorem no_strict_improvement (hb : 0 < B) {δ : ℝ} (hd : 0 < δ) :
    ∃ (a b : ℕ) (c : ℝ), 0 < c ∧ c * (filtered a b 0 - filtered a b 1) = B ∧
      penalty (c * diff (filtered a b) 0) (c * diff (filtered a b) 1) < 2/(B+2)+δ := by
  obtain ⟨hu,hv⟩ := ratio_limits hb
  have ht := hu.const_mul B
  have hl := (tendsto_const_nhds (x := (1:ℝ))).sub ((ht.mul hv).const_mul 2)
  have hp := hl.add (ht.pow 2)
  rw [show 1 - 2*(B*(1/(B+2))*((B+1)/(B+2))) + (B*(1/(B+2)))^2 = 2/(B+2)
    by field_simp; ring] at hp
  obtain ⟨b,hb'⟩ := (hp.eventually_lt_const (lt_add_of_pos_right _ hd)).exists
  obtain ⟨c,hc,hq,h₀,h₁⟩ := comparison_readings hb (indexA B b) b
  refine ⟨_,_,c,hc,hq,?_⟩
  rw [h₀,h₁]
  exact hb'

#print axioms ratio_limits
#print axioms no_strict_improvement
#print axioms filtered_base
#print axioms filtered_shift
#print axioms filtered_drop
#print axioms filtered_diff
#print axioms comparison_readings
end
end Phase
