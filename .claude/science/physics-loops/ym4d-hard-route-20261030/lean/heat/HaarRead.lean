import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Tactic.Linarith

/-!
Reading the sign directly from four slot choices. For SU(2) use
the two groups of coordinate directions and the two positions
(incident to or opposite the center) as the four link categories.
The index at the true slot is fixed before symmetric averaging.
-/
noncomputable section
open MeasureTheory Finset
namespace HaarLists.Direct

variable {Ω I J : Type*} [MeasurableSpace Ω] {μ : Measure Ω}

def OddUnder (μ : Measure Ω) (f : Ω → ℝ) :=
  ∃ e : Ω ≃ᵐ Ω, MeasurePreserving e μ μ ∧ ∀ x, f (e x) = -f x

theorem cancel {f : Ω → ℝ} (h : OddUnder μ f) : ∫ x, f x ∂μ = 0 := by
  obtain ⟨e,he,s⟩ := h
  have a := he.integral_comp' f
  simp_rw [s,integral_neg] at a
  linarith only [a]

variable [Fintype I] [Fintype J]

def read (T : I → Ω → ℝ) (x : Ω) := ∑ i, T i x

theorem expand (T : I → Ω → ℝ) (S : J → Ω → ℝ)
    (hi : ∀ i j, Integrable (fun x => T i x * S j x) μ) :
    ∫ x, read T x * read S x ∂μ = ∑ i, ∑ j, ∫ x, T i x * S j x ∂μ := by
  unfold read
  simp only [sum_mul]
  simp only [mul_sum]
  rw [integral_finsetSum _ (fun i _ => integrable_finsetSum _ (fun j _ => hi i j))]
  exact sum_congr rfl (fun i _ => integral_finsetSum _ (fun j _ => hi i j))

/-- Under the planted law all terms other than the true pair
admit a sign flip on a fresh slot. -/
theorem exact_pair (T : I → Ω → ℝ) (S : J → Ω → ℝ) (a : I) (b : J)
    (hi : ∀ i j, Integrable (fun x => T i x * S j x) μ)
    (flip : ∀ i j, i ≠ a ∨ j ≠ b → OddUnder μ (fun x => T i x * S j x)) :
    ∫ x, read T x * read S x ∂μ = ∫ x, T a x * S b x ∂μ := by
  rw [expand T S hi, sum_eq_single_of_mem a (mem_univ _)]
  · rw [sum_eq_single_of_mem b (mem_univ _)]
    exact fun j _ hj => cancel (flip a j (Or.inr hj))
  · exact fun i _ hi' => sum_eq_zero (fun j _ => cancel (flip i j (Or.inl hi')))

/-- Under the product reference law even the first slots
are Haar, giving orthogonality between different choices. -/
theorem price (T : I → Ω → ℝ) (v : ℝ)
    (hi : ∀ i j, Integrable (fun x => T i x * T j x) μ)
    (flip : ∀ i j, i ≠ j → OddUnder μ (fun x => T i x * T j x))
    (diag : ∀ i, ∫ x, T i x * T i x ∂μ = v) :
    ∫ x, read T x * read T x ∂μ = Fintype.card I * v := by
  rw [expand T T hi]
  have eq (i : I) : ∑ j, ∫ x, T i x * T j x ∂μ = v := by
    rw [sum_eq_single_of_mem i (mem_univ _),diag]
    exact fun j _ h => cancel (flip i j (Ne.symm h))
  simp [eq]

/-- A rule A unbiased under every input has the displayed
correlation with each choice under product Haar, after averaging
over slot permutations. Excess cost is exactly a squared norm. -/
theorem excess (T : I → Ω → ℝ) (A : Ω → ℝ) (v : ℝ)
    (hi : ∀ i j, Integrable (fun x => T i x * T j x) μ)
    (flip : ∀ i j, i ≠ j → OddUnder μ (fun x => T i x * T j x))
    (diag : ∀ i, ∫ x, T i x * T i x ∂μ = v)
    (haa : Integrable (fun x => A x * A x) μ)
    (hat : ∀ i, Integrable (fun x => A x * T i x) μ)
    (cal : ∀ i, ∫ x, A x * T i x ∂μ = v) :
    ∫ x, A x * A x ∂μ =
      Fintype.card I * v + ∫ x, (A x - read T x)^2 ∂μ := by
  have h₁ : Integrable (fun x => A x * read T x) μ := by
    simp only [read,mul_sum]; exact integrable_finsetSum _ (fun i _ => hat i)
  have h₂ : Integrable (fun x => read T x * read T x) μ := by
    simp only [read,sum_mul]
    simp only [mul_sum]
    exact integrable_finsetSum _ (fun i _ => integrable_finsetSum _ (fun j _ => hi i j))
  have c : ∫ x, A x * read T x ∂μ = Fintype.card I * v := by
    simp only [read,mul_sum]
    rw [integral_finsetSum _ (fun i _ => hat i)]
    simp [cal]
  have eq (x : Ω) : (A x - read T x)^2 =
      A x * A x - 2*(A x * read T x) + read T x * read T x := by ring
  simp_rw [eq]
  have hs : Integrable (fun x => A x * A x - 2 * (A x * read T x)) μ :=
    haa.sub (h₁.const_mul 2)
  rw [integral_add hs h₂,
    integral_sub haa (h₁.const_mul 2),integral_const_mul,c,price T v hi flip diag]
  ring

#print axioms exact_pair
#print axioms price
#print axioms excess
end HaarLists.Direct
