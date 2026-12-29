import Mathlib

/-!
A change of variables for a positive density and a finite set of
reflections. Each reflection changes only its own likelihood ratio.
The odd observable is replaced by an orbit-invariant estimator.
-/
noncomputable section
open MeasureTheory Finset
namespace ObliqueWilson.Parity

variable {X : Type*} [MeasurableSpace X] [TopologicalSpace X]
  {μ : Measure X}

structure Model (μ : Measure X) where
  w : X → ℝ
  pos : ∀ x, 0 < w x
  cont : Continuous w
  t : ℕ → X → X
  tc : ∀ i, Continuous (t i)
  inv : ∀ i x, t i (t i x) = x
  pres : ∀ i, MeasurePreserving (t i) μ μ
  mixed : ∀ {i j}, i ≠ j → ∀ x, w (t i (t j x)) * w x = w (t i x) * w (t j x)

namespace Model
variable (m : Model μ)

def q (i : ℕ) (x : X) := (m.w x - m.w (m.t i x)) / (m.w x + m.w (m.t i x))
def product (s : Finset ℕ) (x : X) := ∏ i ∈ s, m.q i x

theorem q_cont (i : ℕ) : Continuous (m.q i) :=
  (m.cont.sub (m.cont.comp (m.tc i))).div (m.cont.add (m.cont.comp (m.tc i)))
    (fun x => (add_pos (m.pos x) (m.pos _)).ne')

theorem product_cont (s : Finset ℕ) : Continuous (m.product s) :=
  continuous_finsetProd _ fun i _ => m.q_cont i

theorem q_lt (i : ℕ) (x : X) : |m.q i x| < 1 := by
  have a := m.pos x
  have b := m.pos (m.t i x)
  rw [q,abs_div,abs_of_pos (add_pos a b),div_lt_iff₀ (add_pos a b),one_mul,abs_lt]
  constructor <;> linarith

theorem q_neg (i : ℕ) (x : X) : m.q i (m.t i x) = - m.q i x := by
  simp only [q,m.inv]
  rw [add_comm, ← neg_sub, neg_div]

theorem q_fixed {i j : ℕ} (h : i ≠ j) (x : X) : m.q i (m.t j x) = m.q i x := by
  unfold q
  apply (div_eq_div_iff (add_pos (m.pos _) (m.pos _)).ne'
    (add_pos (m.pos _) (m.pos _)).ne').mpr
  nlinarith only [m.mixed h x]

theorem product_fixed {s : Finset ℕ} {j : ℕ} (hj : j ∉ s) (x : X) :
    m.product s (m.t j x) = m.product s x := by
  apply prod_congr rfl
  exact fun i hi => m.q_fixed (i := i) (j := j) (fun h => hj (h ▸ hi)) x

theorem product_neg {s : Finset ℕ} {j : ℕ} (hj : j ∈ s) (x : X) :
    m.product s (m.t j x) = -m.product s x := by
  conv_lhs => rw [← insert_erase hj,product,prod_insert (notMem_erase _ _)]
  conv_rhs => rw [← insert_erase hj,product,prod_insert (notMem_erase _ _)]
  have he := m.product_fixed (notMem_erase j s) x
  unfold product at he
  rw [m.q_neg, neg_mul, he]

private theorem mirrorIntegral (i : ℕ) (f : X → ℝ) :
    (∫ x, f (m.t i x) ∂μ) = ∫ x, f x ∂μ := by
  let e : X ≃ᵐ X := ⟨⟨m.t i,m.t i,m.inv i,m.inv i⟩,(m.pres i).measurable,(m.pres i).measurable⟩
  have hp : MeasurePreserving e μ μ := m.pres i
  exact hp.integral_comp' f

variable [BorelSpace X] [CompactSpace X] [IsFiniteMeasure μ]

theorem one (i : ℕ) (f : X → ℝ) (hf : Continuous f) (odd : ∀ x, f (m.t i x) = - f x) :
    (∫ x, m.w x * f x ∂μ) = ∫ x, m.w x * (f x * m.q i x) ∂μ := by
  let g := fun x => m.w x * f x - m.w x * (f x * m.q i x)
  have hg : (fun x => g (m.t i x)) = fun x => -g x := by
    funext x
    dsimp only [g]
    rw [odd,m.q_neg,q]
    have neu := (add_pos (m.pos x) (m.pos (m.t i x))).ne'
    field_simp
    ring
  have he := m.mirrorIntegral i g
  rw [hg,integral_neg] at he
  have ha : Integrable (fun x => m.w x * f x) μ := (m.cont.mul hf).integrable_of_hasCompactSupport (μ := μ)
    (HasCompactSupport.of_compactSpace _)
  have hb : Integrable (fun x => m.w x * (f x * m.q i x)) μ := (m.cont.mul (hf.mul (m.q_cont i))).integrable_of_hasCompactSupport (μ := μ)
    (HasCompactSupport.of_compactSpace _)
  rw [← sub_eq_zero,← integral_sub ha hb]
  change (∫ x, g x ∂μ) = 0
  linarith

theorem extract (s : Finset ℕ) (f : X → ℝ) (hf : Continuous f)
    (odd : ∀ i ∈ s, ∀ x, f (m.t i x) = - f x) :
    (∫ x, m.w x * f x ∂μ) = ∫ x, m.w x * (f x * m.product s x) ∂μ := by
  induction s using Finset.induction_on with
  | empty => simp [product]
  | @insert j s hj ih =>
    rw [ih (fun i hi => odd i (mem_insert_of_mem hi)),m.one j (fun x => f x * m.product s x)
      (hf.mul (m.product_cont s)) (by
        intro x
        rw [odd j (mem_insert_self _ _),m.product_fixed hj,neg_mul])]
    simp only [product, prod_insert hj, mul_assoc, mul_comm (m.q j _)]

/-- The mean square saved by integrating over the orbit. -/
theorem gain (s : Finset ℕ) (f : X → ℝ) (hf : Continuous f)
    (odd : ∀ i ∈ s, ∀ x, f (m.t i x) = - f x) :
    (∫ x, m.w x * (f x * (f x * m.product s x)) ∂μ) =
    ∫ x, m.w x * (f x * m.product s x)^2 ∂μ := by
  rw [m.extract s (fun x => f x * (f x * m.product s x)) (hf.mul (hf.mul (m.product_cont s))) (by
    intro i hi x
    rw [odd i hi,m.product_neg hi]
    ring)]
  apply integral_congr_ae
  filter_upwards with x
  ring

#print axioms extract
#print axioms gain
end Model
end ObliqueWilson.Parity
