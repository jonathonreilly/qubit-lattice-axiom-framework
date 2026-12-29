import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Normed.Operator.NormedSpace
import Mathlib.Topology.Algebra.InfiniteSum.Order
import Mathlib.Topology.Algebra.InfiniteSum.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Topology.DenseEmbedding

/-!
A nonvanishing test for the marked transfer. The representation
input is a nonnegative series with no term below k. Test the
insertion on a loop with a nonzero sum of electric coefficients,
keeping the bounded magnetic multiplication as an error.
-/
noncomputable section
open scoped RealInnerProductSpace
namespace WallCharacter

/-- Three parallel edges suffice to find a rectangle if any
one coefficient on the line is nonzero. -/
theorem rectangle {a b c : ℝ} (ha : a ≠ 0) :
    a+b ≠ 0 ∨ a+c ≠ 0 ∨ b+c ≠ 0 := by
  by_contra! h
  exact ha (by linarith [h.1,h.2.1,h.2.2])

/-- z is the undifferentiated sum. β times its logarithmic
derivative is its first moment divided by z. -/
structure Series (k : ℕ) where
  a : ℕ → ℝ
  nn : ∀ i, 0 ≤ a i
  early : ∀ i, i < k → a i = 0
  z : ℝ
  m : ℝ
  pos : 0 < z
  total : HasSum a z
  moment : HasSum (fun i : ℕ => (i:ℝ) * a i) m

theorem first {k : ℕ} (p : Series k) : (k:ℝ) ≤ p.m / p.z := by
  apply (le_div_iff₀ p.pos).mpr
  apply hasSum_le _ (p.total.mul_left (k:ℝ)) p.moment
  intro i
  rcases le_or_gt k i with h|h
  · exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr h) (p.nn i)
  · simp [p.early i h]

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
abbrev Op (V : Type*) [NormedAddCommGroup V] [InnerProductSpace ℝ V] := V →L[ℝ] V

/-- The two outer magnetic multiplications are absorbed into
the operators flanking this insertion. -/
def core (C E W D : Op V) : Op V :=
  C.comp (W.comp (D.comp C)) + E.comp (W.comp C) + C.comp (W.comp E)

structure Probe (C E W : Op V) (β δ s : ℝ) (k : ℕ) where
  p : Series k
  v : V
  pos : 0 < ⟪v, W v⟫
  baseVal : ℝ
  ne : baseVal ≠ 0
  base : C v = baseVal • v
  electric : E v = (baseVal * (s - δ*(p.m/p.z)/β)) • v

variable {C E W D : Op V} {β δ s L : ℝ} {k : ℕ}

/-- If the full insertion vanishes, the large character response
would be bounded solely by the spatial multiplication. -/
theorem response
    (hc : ∀ x y, ⟪x, C y⟫ = ⟪C x, y⟫)
    (he : ∀ x y, ⟪x, E y⟫ = ⟪E x, y⟫)
    (hd : ∀ x, |⟪x, W (D x)⟫| ≤ L * ⟪x, W x⟫)
    (p : Probe C E W β δ s k) (hz : core C E W D = 0) :
    |2 * (s - δ*(p.p.m/p.p.z)/β)| ≤ L := by
  have h : ⟪p.v,core C E W D p.v⟫ = 0 := by simp [hz]
  simp only [core,add_apply,ContinuousLinearMap.comp_apply,
    inner_add_right, hc, he, p.base, p.electric, map_smul,
    real_inner_smul_left, real_inner_smul_right] at h
  have q : (2*(s - δ*(p.p.m/p.p.z)/β)) * ⟪p.v,W p.v⟫ =
      -⟪p.v,W (D p.v)⟫ := by
    apply mul_left_cancel₀ (pow_ne_zero 2 p.ne)
    linarith only [h]
  have eq := congrArg abs q
  rw [abs_mul,abs_of_pos p.pos,abs_neg] at eq
  exact le_of_mul_le_mul_right (eq.le.trans (hd _)) p.pos

theorem nonzero
    (hc : ∀ x y, ⟪x, C y⟫ = ⟪C x, y⟫)
    (he : ∀ x y, ⟪x, E y⟫ = ⟪E x, y⟫)
    (hd : ∀ x, |⟪x, W (D x)⟫| ≤ L * ⟪x, W x⟫)
    (hb : 0 < β) (hδ : δ ≠ 0)
    (probes : ∀ R : ℝ, ∃ k : ℕ, R < k ∧ Nonempty (Probe C E W β δ s k)) :
    core C E W D ≠ 0 := by
  intro zero
  obtain ⟨k,large,⟨p⟩⟩ := probes ((L + 2*|s|)*β/(2*|δ|))
  have t := response hc he hd p zero
  have b := abs_sub (2*s) (2*(s - δ*(p.p.m/p.p.z)/β))
  rw [show 2*s - 2*(s - δ*(p.p.m/p.p.z)/β) = (2*δ)*(p.p.m/p.p.z)/β by ring,
    abs_div, abs_mul, abs_mul, abs_of_pos hb,
    abs_of_nonneg ((Nat.cast_nonneg k).trans (first p.p)),
    abs_mul, abs_of_pos (by norm_num : (0:ℝ) < 2)] at b
  have l := (div_lt_iff₀ (mul_pos (by norm_num) (abs_pos.mpr hδ))).mp
    (large.trans_le (first p.p))
  have g := (div_le_iff₀ hb).mp (b.trans (add_le_add_right t _))
  linarith only [l,g]

/-- Time evolution on either side can make a signal small but
cannot erase it exactly. The zero width is allowed. -/
theorem padded {A L R : Op V} (a : A ≠ 0) (hl : Function.Injective L)
    (hr : DenseRange R) : L.comp (A.comp R) ≠ 0 := by
  intro h
  have eq : (⇑A) ∘ R = (fun _ : V => (0:V)) ∘ R := by
    funext x
    apply hl
    change L (A (R x)) = L 0
    rw [map_zero]
    exact DFunLike.congr_fun h x
  have z := hr.equalizer A.continuous continuous_const eq
  exact a (ContinuousLinearMap.ext (fun x => congrFun z x))

theorem norm_positive {A L R : Op V} (a : A ≠ 0)
    (hl : Function.Injective L) (hr : DenseRange R) :
    0 < ‖L.comp (A.comp R)‖ ^ 2 := by
  exact pow_pos (norm_pos_iff.mpr (padded a hl hr)) _

#print axioms padded
#print axioms norm_positive
#print axioms rectangle
#print axioms first
#print axioms response
#print axioms nonzero
end WallCharacter
