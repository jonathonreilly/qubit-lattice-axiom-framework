import WilsonTimeWeak

/-!
A finite grid on matrix entries suffices to estimate Haar volume.
No smooth choice of coordinates or asymptotic volume formula.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Pressure

theorem cover {G : GaugeModel} [SecondCountableTopology G.Carrier]
    {ι : Type*} [Fintype ι] (label : G.Carrier → ι) (O : Set G.Carrier)
    (close : ∀ x y, label x = label y → x⁻¹*y ∈ O) :
    1 ≤ (Fintype.card ι : ℝ) * (haar G).real O := by
  classical
  let := show IsProbabilityMeasure (haar G) from ⟨Measure.haarMeasure_self⟩
  have : (haar G).IsMulLeftInvariant := by unfold haar; infer_instance
  let center (i : ι) := if h : ∃ x, label x = i then h.choose else 1
  let B (i : ι) := (fun x => (center i)⁻¹*x) ⁻¹' O
  have e : ⋃ i, B i = Set.univ := by
    apply Set.eq_univ_of_forall
    intro x
    apply Set.mem_iUnion.mpr
    refine ⟨label x,close (center (label x)) x ?_⟩
    have h : ∃ y, label y = label x := ⟨x,rfl⟩
    unfold center
    rw [dif_pos h]
    exact h.choose_spec
  have r (i : ι) : (haar G).real (B i) = (haar G).real O := by
    rw [Measure.real,Measure.real]
    congr 1
    exact measure_preimage_mul _ _ _
  rw [← probReal_univ (μ := haar G),← e]
  refine (measureReal_iUnion_fintype_le B).trans ?_
  simp only [r,sum_const,nsmul_eq_mul,card_univ,le_refl]

namespace Grid
variable (m : ℕ)

def cell (x : ℝ) : Fin (2*m+1) :=
  ⟨min ⌊(x+1)*m⌋₊ (2*m),by omega⟩

theorem bounds {x : ℝ} (h : |x| ≤ 1) :
    ((cell m x).val : ℝ) ≤ (x+1)*m ∧ (x+1)*m < ((cell m x).val:ℝ)+1 := by
  have l : 0 ≤ x+1 := by linarith only [(abs_le.mp h).1]
  have b : (x+1)*m ≤ (↑(2*m : ℕ):ℝ) := by
    push_cast
    exact mul_le_mul_of_nonneg_right (by linarith only [(abs_le.mp h).2]) (by positivity)
  have a := Nat.floor_le (mul_nonneg l (by positivity : (0:ℝ) ≤ m))
  have k : ⌊(x+1)*m⌋₊ ≤ 2*m := by exact_mod_cast a.trans b
  simp only [cell,min_eq_left k]
  exact ⟨a,Nat.lt_floor_add_one _⟩

theorem close {x y : ℝ} (h : |x| ≤ 1) (g : |y| ≤ 1) (e : cell m x = cell m y) :
    |x-y| * m ≤ 1 := by
  have a := bounds m h
  have b := bounds m g
  rw [e] at a
  rw [← abs_of_nonneg (by positivity : (0:ℝ) ≤ m),← abs_mul]
  exact abs_le.mpr ⟨by linarith,by linarith⟩

def tag (z : ℂ) := (cell m z.re,cell m z.im)

theorem near {z w : ℂ} (h : ‖z‖ ≤ 1) (g : ‖w‖ ≤ 1) (e : tag m z = tag m w) :
    ‖z-w‖ * m ≤ 2 := by
  have a := close m ((Complex.abs_re_le_norm z).trans h) ((Complex.abs_re_le_norm w).trans g)
    (congrArg Prod.fst e)
  have b := close m ((Complex.abs_im_le_norm z).trans h) ((Complex.abs_im_le_norm w).trans g)
    (congrArg Prod.snd e)
  have t := mul_le_mul_of_nonneg_right (Complex.norm_le_abs_re_add_abs_im (z-w))
    (by positivity : (0:ℝ) ≤ m)
  rw [Complex.sub_re,Complex.sub_im,add_mul] at t
  linarith only [t,a,b]

#print axioms cover
#print axioms bounds
#print axioms near
end Grid
end ObliqueWilson.Time.Pressure
