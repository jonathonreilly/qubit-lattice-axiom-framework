import WilsonTimeTest

/-!
Free energy and the mean action on the original product Haar space.
The only inequality here is the tangent bound on the exponential.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Real
namespace ObliqueWilson.Time.Pressure
open Fold

variable (G : GaugeModel) (N : ℕ) [NeZero N] (β : ℝ)

def partition := ∫ U, weight β U ∂base G N
def mean := ∫ U, action G U ∂law G N β
def count (N : ℕ) [NeZero N] : ℝ := Fintype.card (Site N)

theorem count_pos : 0 < count N := by
  unfold count
  exact_mod_cast Fintype.card_pos

variable {G N} (ct : Continuous G.normalizedRealTrace)

include ct in
theorem act_cont : Continuous (fun U : Field G N => action G U) :=
  continuous_finsetSum _ fun p _ => face_cont G ct p

variable [SecondCountableTopology G.Carrier]
include ct

theorem upper :
    partition G N β ≤ exp (-β * mean G N β) := by
  let ν := base G N
  let Z := partition G N β
  let M := mean G N β
  let w := weight (G := G) (N := N) β
  let a := fun U : Field G N => action G U
  have c : Continuous w := weight_cont ct β
  have i := c.integrable_of_hasCompactSupport (μ := ν) (HasCompactSupport.of_compactSpace _)
  have j : Integrable (fun U => w U * a U) ν :=
    (c.mul (act_cont ct)).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have p : 0 < Z := by
    apply (integral_pos_iff_support_of_nonneg (fun _ => (Real.exp_pos _).le) i).mpr
    have e : Function.support w = Set.univ := Set.eq_univ_of_forall fun _ => (Real.exp_pos _).ne'
    change 0 < ν (Function.support w)
    rw [e,measure_univ]
    exact one_pos
  have e : (∫ U, w U * a U ∂ν) = M * Z := by
    change _ = (∫ U, action G U ∂law G N β) * Z
    rw [law_int ct]
    exact (div_mul_cancel₀ _ p.ne').symm
  have h : ∀ U, β * (w U * a U) + (1-β*M) * w U ≤ exp (-β*M) := by
    intro U
    have b := mul_le_mul_of_nonneg_left (add_one_le_exp (β*a U-β*M))
      (show 0 ≤ w U from (Real.exp_pos _).le)
    have t : w U * exp (β*a U-β*M) = exp (-β*M) := by
      change exp (-β*a U) * _ = _
      rw [← exp_add]
      congr 1
      ring
    linarith only [b,t]
  have l := integral_mono ((j.const_mul β).add (i.const_mul (1-β*M)))
    (integrable_const (exp (-β*M))) h
  simp only [Pi.add_apply] at l
  rw [integral_add (j.const_mul β) (i.const_mul (1-β*M)),integral_const_mul,
    integral_const_mul,e,integral_const,probReal_univ,one_smul] at l
  change β*(M*Z)+(1-β*M)*Z ≤ exp (-β*M) at l
  change Z ≤ exp (-β*M)
  linarith only [l]

#print axioms count_pos
#print axioms act_cont
#print axioms upper
end ObliqueWilson.Time.Pressure
