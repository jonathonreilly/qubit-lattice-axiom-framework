import WilsonPlaneArea
import WilsonResponsePacking

/-!
Left translations of the four outgoing links at any one site.
The full ratio is localized by the plaquettes that can change.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
open Local

variable (r : Fin 4 → G.Carrier) (x : Site N)

def changeLinks (U : Field G N) : Field G N := fun y i =>
  if y = x then r i * U y i else U y i

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem vary_eq : vary (G:=G) (fun y => if y=x then r else 1) 1 = changeLinks r x := by
  funext U y i
  by_cases e : y=x <;> simp [vary,Fold.gauge,changeLinks,e]

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem change_cont : Continuous (changeLinks r x) := by rw [← vary_eq]; exact vary_cont _ _

theorem change_int (f : Field G N → ℝ) :
    (∫ U, f (changeLinks r x U) ∂base G N) = ∫ U, f U ∂base G N := by
  rw [← vary_eq]
  exact vary_int _ _ _

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem fixed (U : Field G N) : agreeOff x U (changeLinks r x U) := by
  intro y ne
  funext i
  simp only [changeLinks,if_neg ne]

def relative : Obs G N :=
  ⟨fun U => weight β (changeLinks r x U) / weight β U,
    ((weight_cont ct β).comp (change_cont r x)).div
      (weight_cont ct β) (fun _ => (Real.exp_pos _).ne')⟩

omit [SecondCountableTopology G.Carrier] in
theorem relative_eq (U : Field G N) (V : Field G N) (h : V x = changeLinks r x U x) :
    relative ct β r x U = Real.exp (β * delta x U V) := by
  have e : put x U V = changeLinks r x U := by
    funext y
    by_cases ne : y = x
    · subst y; simp [put,h]
    simp only [put,if_neg ne,fixed r x U y ne]
  simp only [relative,ContinuousMap.coe_mk,weight,delta,e,← Real.exp_sub]
  congr 1
  ring

omit [SecondCountableTopology G.Carrier] in
theorem relative_far {y : Site N} (far : y ∉ nbr x) {U V : Field G N} (eq : agreeOff y U V) :
    relative ct β r x U = relative ct β r x V := by
  have ne : x ≠ y := by rintro rfl; exact far (self_nbr _)
  have b : changeLinks r x U x = changeLinks r x V x := by funext i; simp [changeLinks,eq x ne]
  rw [relative_eq ct β r x U _ rfl,relative_eq ct β r x V _ b,delta_local x y far U V _ eq]

def cap (β : ℝ) := Real.exp (160 * |β|)

theorem cap_ge : 1 ≤ cap β := Real.one_le_exp_iff.mpr (by positivity)

omit [SecondCountableTopology G.Carrier] in
theorem relative_bound (tr : ∀ a, |G.normalizedRealTrace a| ≤ 1) (U : Field G N) :
    |1 - relative ct β r x U| ≤ cap β := by
  rw [relative_eq ct β r x U _ rfl]
  have a := mul_le_mul_of_nonneg_left (delta_max tr x U (changeLinks r x U)) (abs_nonneg β)
  rw [← abs_mul,mul_comm |β|] at a
  have b := Real.exp_monotone ((le_abs_self _).trans a)
  unfold cap
  exact abs_le.mpr ⟨by linarith only [b],by
    linarith only [show 1 ≤ Real.exp (160*|β|) from cap_ge β,
      Real.exp_pos (β * delta x U (changeLinks r x U))]⟩

theorem mean_relative :
    (∫ U, relative ct β r x U ∂law G N β) = 1 := by
  rw [law_int ct]
  have e (U : Field G N) : weight β U * relative ct β r x U = weight β (changeLinks r x U) :=
    mul_div_cancel₀ _ (Real.exp_pos _).ne'
  simp_rw [e]
  rw [change_int]
  exact div_self (Z_pos G ct N β).ne'

#print axioms relative_far
#print axioms relative_bound
#print axioms mean_relative
end ObliqueWilson.Time.Information.Junction
