import WilsonShearDecay

/-! Resample only links internal to the upper arm. Spatial links
on either boundary stay fixed. The temporal link based at time
zero is internal and its counterpart at time B is external. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Wall
local notation "R" => Time.reflect (G:=G) (N:=N) 0
variable {B : ℕ}

def upper (B : ℕ) (x : Site N) (i : Fin 4) :=
  (x 2).val < B ∨ ((x 2).val = B ∧ i ≠ 2)

def inside (B : ℕ) (x : Site N) (i : Fin 4) :=
  (x 2).val < B ∧ ((x 2).val ≠ 0 ∨ i = 2)

def reads (B : ℕ) (f : Field G N → ℝ) :=
  ∀ U V, (∀ x i, upper B x i → U x i = V x i) → f U = f V

open scoped Classical in
def paste (B : ℕ) (U V : Field G N) : Field G N :=
  fun x i => if inside B x i then V x i else U x i

variable (B : ℕ)
omit [NeZero N] in

theorem paste_cont : Continuous (Function.uncurry (paste (N:=N) B)) := by
  apply continuous_pi
  intro x
  apply continuous_pi
  intro i
  simp only [Function.uncurry,paste]
  split <;> fun_prop

def trade (p : Field G N × Field G N) := (paste B p.1 p.2,paste B p.2 p.1)

omit [NeZero N] in
theorem trade_inv : Function.Involutive (trade (N:=N) B) := by
  rintro ⟨U,V⟩
  apply Prod.ext <;> funext x i <;> by_cases h : inside B x i <;> simp [trade,paste,h]

theorem trade_int (f : Field G N × Field G N → ℝ) :
    (∫ p, f (trade B p) ∂(base G N).prod (base G N)) =
    ∫ p, f p ∂(base G N).prod (base G N) := by
  have : Measure.IsHaarMeasure (haar G) := by unfold haar; infer_instance
  have : Measure.IsHaarMeasure (base G N) := by unfold base; infer_instance
  let F := Field G N × Field G N
  let a : F →* F := ⟨⟨trade B,by
    apply Prod.ext <;> funext x i <;> simp [trade,paste]⟩,by
    rintro ⟨p,q⟩ ⟨u,v⟩
    apply Prod.ext <;> funext x i <;> by_cases h : inside B x i <;> simp [F,trade,paste,h]⟩
  have c : Continuous a := (paste_cont B).prodMk ((paste_cont B).comp continuous_swap)
  let μ := (base G N).prod (base G N)
  have h : MeasurePreserving a μ μ := MonoidHom.measurePreserving c
    (fun p => ⟨trade B p,trade_inv B p⟩) rfl
  let e : F ≃ᵐ F := ⟨⟨trade B,trade B,trade_inv B,trade_inv B⟩,h.measurable,h.measurable⟩
  have hp : MeasurePreserving e μ μ := h
  exact hp.integral_comp' f

def avg (f : Field G N → ℝ) (U : Field G N) := ∫ V, f (paste B U V) ∂base G N

theorem avg_cont {f : Field G N → ℝ} (cf : Continuous f) : Continuous (avg B f) := by
  have h := continuous_parametric_integral_of_continuous (μ := base G N)
    (f := fun U V => f (paste B U V)) (cf.comp (paste_cont B)) isCompact_univ
  unfold avg
  simpa only [Measure.restrict_univ] using h

theorem avg_int {f g : Field G N → ℝ} (cf : Continuous f) (cg : Continuous g)
    (k : ∀ U V, g (paste B U V) = g U) :
    (∫ U, avg B f U * g U ∂base G N) = ∫ U, f U * g U ∂base G N := by
  let h := fun p : Field G N × Field G N => f (paste B p.1 p.2) * g p.1
  have c : Continuous h := (cf.comp (paste_cont B)).mul (cg.comp continuous_fst)
  calc
    _ = ∫ p, h p ∂(base G N).prod (base G N) := by
      rw [integral_prod h (c.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))]
      simp only [h,avg,integral_mul_const]
    _ = ∫ p, f p.1 * g p.1 ∂(base G N).prod (base G N) := by
      rw [← trade_int B (fun p => f p.1 * g p.1)]
      simp only [trade,h,k]
    _ = _ := by simpa using
      (integral_fun_fst (μ := base G N) (ν := base G N) (fun U => f U * g U))

#print axioms trade_int
#print axioms avg_int
end Wall
end ObliqueWilson.Time.Shear
