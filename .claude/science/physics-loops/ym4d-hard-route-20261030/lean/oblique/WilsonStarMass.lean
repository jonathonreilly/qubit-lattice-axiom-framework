import WilsonFrame
import WilsonDecay

/-!
The four outgoing links at a site have a product Haar proposal
law independent of the period. A fixed open set of proposals
has small Wilson action against the identity exterior.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Local.Star
open Fold

variable {G : GaugeModel} {N : ℕ} [NeZero N]

abbrev Links (G : GaugeModel) := Fin 4 → G.Carrier
def ν (G : GaugeModel) := Measure.pi (fun _ : Fin 4 => haar G)

instance links_prob (G : GaugeModel) : IsProbabilityMeasure (ν G) := by
  have : IsProbabilityMeasure (haar G) := ⟨Measure.haarMeasure_self⟩
  unfold ν
  infer_instance

def takeLink (x : Links G) (a : Fin 4) (p : Bool) : G.Carrier :=
  if p then x a else 1

def good (G : GaugeModel) : Set (Links G) :=
  {x | ∀ a b : Fin 4, ∀ u v w : Bool,
    1 - G.normalizedRealTrace (takeLink x a u * takeLink x b v *
      (takeLink x a w)⁻¹ * (takeLink x b u)⁻¹) < 1/640}

variable (ct : Continuous G.normalizedRealTrace) (unit : G.normalizedRealTrace 1 = 1)

include ct in
theorem open_good : IsOpen (good G) := by
  have c (a : Fin 4) (p : Bool) : Continuous (fun x : Links G => takeLink x a p) := by
    cases p <;> simp [takeLink] <;> fun_prop
  unfold good
  simp only [Set.ofPred_forall]
  apply isOpen_iInter_of_finite
  intro a
  apply isOpen_iInter_of_finite
  intro b
  apply isOpen_iInter_of_finite
  intro u
  apply isOpen_iInter_of_finite
  intro v
  apply isOpen_iInter_of_finite
  intro w
  exact isOpen_lt (continuous_const.sub (ct.comp ((((c a u).mul (c b v)).mul
    (c a w).inv).mul (c b u).inv))) continuous_const

include ct unit in
theorem good_pos : 0 < (ν G).real (good G) := by
  have : IsProbabilityMeasure (haar G) := ⟨Measure.haarMeasure_self⟩
  have : Measure.IsOpenPosMeasure (haar G) := by unfold haar; infer_instance
  have : Measure.IsOpenPosMeasure (ν G) := by unfold ν; infer_instance
  have h : (1 : Links G) ∈ good G := by
    intro a b u v w
    cases u <;> cases v <;> cases w <;> norm_num [takeLink,unit]
  exact ENNReal.toReal_pos ((open_good ct).measure_pos _ ⟨_,h⟩).ne'
    (measure_ne_top _ _)

theorem good_mass (i : Site N) (mg : MeasurableSet (good G)) :
    (base G N).real {V | V i ∈ good G} = (ν G).real (good G) := by
  have t := measurePreserving_eval (fun _ : Site N => ν G) i
  exact congrArg ENNReal.toReal (t.measure_preimage mg.nullMeasurableSet)

include unit in
theorem low_action (i : Site N) (V : Field G N) (h : V i ∈ good G) :
    action G (put i 1 V) ≤ 1/8 := by
  have a (p : Face N) : energy G 1 p = 0 := by
    obtain ⟨⟨y,j,k⟩,e⟩ := p
    simp [energy,unit]
  have b (p : Face N) : energy G (put i 1 V) p ≤ 1/640 := by
    obtain ⟨⟨y,j,k⟩,e⟩ := p
    have t := (h j k (decide (y=i)) (decide (y+Pi.single j 1=i))
      (decide (y+Pi.single k 1=i))).le
    have u (x : Site N) (a : Fin 4) :
        put i 1 V x a = takeLink (V i) a (decide (x=i)) := by
      by_cases e : x = i <;> simp [put,takeLink,e]
    simpa only [energy,u] using t
  have e := expand i (1 : Field G N) V
  have z : action G (1 : Field G N) = 0 := by simp [action,a]
  simp only [delta,z,a,zero_sub,sum_neg_distrib,neg_inj] at e
  rw [e]
  calc
    _ ≤ ∑ _ ∈ affected i, (1/640 : ℝ) := sum_le_sum fun p _ => b p
    _ ≤ _ := by
      rw [sum_const,nsmul_eq_mul]
      have m : ((affected i).card : ℝ) ≤ 80 := by exact_mod_cast count_affected i
      linarith only [m]

#print axioms good_pos
#print axioms good_mass
#print axioms low_action
end ObliqueWilson.Local.Star
