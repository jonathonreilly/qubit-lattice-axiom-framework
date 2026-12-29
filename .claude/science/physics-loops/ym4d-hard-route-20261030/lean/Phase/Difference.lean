import Growth

/-! A quantitative gain of two powers of time in the squared
norm after removing the static part by a difference. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

theorem twice_sum {a : ℕ → ℝ} (ha : Antitone a) (hn : ∀ n, 0 ≤ a n)
    (hd : Antitone (diff a)) (i m n : ℕ) :
    (n:ℝ) * m * diff a (i+n+m) ≤ a i := by
  have drop (j l : ℕ) : (l:ℝ) * diff a (j+l) ≤ a j - a (j+1) := by
    induction l generalizing j with
    | zero => simpa using sub_nonneg.mpr (ha (Nat.le_succ j))
    | succ l ih =>
      have h := ih (j+1)
      rw [show j+1+l = j+(l+1) by omega] at h
      have hh : diff a (j+(l+1)) ≤ diff a j := hd (Nat.le_add_right _ _)
      rw [show diff a j = a j - 2 * a (j+1) + a (j+2) by rfl] at hh
      rw [Nat.cast_succ,add_mul,one_mul]
      linarith only [h,hh]
  induction n generalizing i with
  | zero => simpa using hn i
  | succ n ih =>
    have h := ih (i+1)
    rw [show i+1+n = i+(n+1) by omega] at h
    have hh := mul_le_mul_of_nonneg_left
      (hd (show i+m ≤ i+(n+1)+m by omega)) (Nat.cast_nonneg (α := ℝ) m)
    rw [Nat.cast_succ,add_mul,one_mul,add_mul]
    linarith only [h,hh,drop i m]

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {Ω : E} {T : ℝ≥0 → E →L[ℂ] E}

theorem decreasing (d : Dynamics T Ω) (v : E) : Antitone (orbit T v) := by
  apply antitone_nat_of_succ_le
  intro k
  rw [orbit,orbit,advance d]
  exact pow_le_pow_left₀ (norm_nonneg _) (d.contraction _ _) 2

theorem late (d : Dynamics T Ω) (v : E) (n : ℕ) :
    (n:ℝ)^2 * orbit T (move T v) (n+n+n) ≤ orbit T (TorusRedraw.Transfer.center Ω v) n := by
  let u := TorusRedraw.Transfer.center Ω v
  have he : move T u = move T v := by
    change u - T (1+1) u = v - T (1+1) v
    unfold u TorusRedraw.Transfer.center
    rw [map_sub,map_smul,d.fixed]
    abel
  have hf : diff (orbit T u) = orbit T (move T v) := by
    funext k
    rw [orbit_diff d,he]
  have hd : Antitone (diff (orbit T u)) := by rw [hf]; exact decreasing d _
  have h := twice_sum (decreasing d u) (fun k => sq_nonneg _) hd n n n
  rwa [hf,← sq] at h

variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}

theorem earlier (hs : HasUniqueVacuum σ) (Z : PositiveSpan) :
    Antitone (sizeAt σ Z) := by
  obtain ⟨_,hr,_⟩ := hs
  intro i j hij
  apply Real.sqrt_le_sqrt
  rw [readout hr,readout hr]
  exact decreasing (dynamics hr) _ hij

#print axioms twice_sum
#print axioms decreasing
#print axioms late
#print axioms earlier
end
end Phase
