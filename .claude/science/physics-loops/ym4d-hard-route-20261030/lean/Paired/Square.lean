import Limit
import Persistence

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

/-- A positive slow signal that tends arbitrarily close to zero has a
strictly positive second difference somewhere. -/
theorem bend {f : ℕ → ℝ} (hp : ∀ n, 0 < f n) (hs : ∀ ε > 0, ∃ n, f n ≤ ε) :
    ∃ n, 0 < diff f n := by
  by_contra! h
  have hc (n : ℕ) : 2 * -f (n+1) ≤ -f n + -f (n+2) := by
    have := h n
    unfold diff at this
    linarith only [this]
  have hm : Monotone f := monotone_nat_of_le_succ fun n =>
    neg_le_neg_iff.mp (bounded_drop (f := fun k => -f k) hc (fun k => (neg_lt_zero.mpr (hp k)).le) n)
  obtain ⟨n,hn⟩ := hs _ (half_pos (hp 0))
  exact (half_lt_self (hp 0)).not_ge ((hm (Nat.zero_le n)).trans hn)

def sqLag (σ : TupleFunctional) (X : PositiveSpan) (k : ℕ) := obs σ X k ^ 2
def signal (σ : TupleFunctional) (r : ℝ) (X : PositiveSpan) (k : ℕ) :=
  diff (sqLag σ X) (k+1) - r * diff (sqLag σ X) k

def moved (Z : PositiveSpan) := Z + (-1:ℂ) • (Phase.later_test (1+1) Z).choose

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}
    {S : CumulantFamily} {A : DecompositionData} {r : ℝ}

theorem moved_class (hr : HasReconstruction σ p) (Z : PositiveSpan) :
    posClass σ p (moved Z) = move (timeShift σ p) (posClass σ p Z) := by
  rw [moved,map_add,map_smul,neg_one_smul,(Phase.later_test _ _).choose_spec σ p hr,
    ← sub_eq_add_neg]
  rfl

theorem moved_energy (hr : HasReconstruction σ p) (Z : PositiveSpan) (k : ℕ) :
    Phase.energy σ (moved Z) k = obs σ Z k := by
  rw [Phase.energy,pairing hr,readout hr,moved_class hr]

theorem square_curved (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (x : A.space) (X : PositiveSpan) (r : ℝ) :
    Curvature (diff (sqLag (A.comp x) X)) r := by
  obtain ⟨_,_,hb⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,hc⟩ := hb 1 ⟨zero_lt_one,le_rfl⟩
  have hu := Excitation.unique hs A ha x
  obtain ⟨p,hr,_⟩ := id hu
  let W n := Phase.times (space n) (moved X) (moved X)
  have he (k) : Tendsto (fun n => Phase.energy (A.comp x) (W n) k) atTop
      (𝓝 (sqLag (A.comp x) X k)) := by
    unfold sqLag
    rw [sq,← moved_energy hr]
    exact Phase.energy_product hr (ha.comp_permInvariant x) (hc A ha x).clustering _ _ _
  have ht (k) : Tendsto (fun n => obs (A.comp x) (W n) k) atTop
      (𝓝 (diff (sqLag (A.comp x) X) k)) := by
    refine (((he k).sub ((he (k+1)).const_mul 2)).add (he (k+2))).congr ?_
    intro n
    simp only [obs,stencil,map_add,map_sub,Complex.add_re,Complex.sub_re,Phase.energy,two_mul]
  intro k
  exact le_of_tendsto_of_tendsto' ((ht (k+1)).const_mul (2*r))
    ((ht (k+2)).add ((ht k).const_mul (r^2))) (fun n => Phase.obs_curved hu (W n) r k)

theorem some_age (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (x : A.space) (X : PositiveSpan) (hr : 0 < r)
    (h : 0 < Phase.defect (A.comp x) r X 0) :
    ∃ n, 0 < signal (A.comp x) (r^2) X n := by
  let d := obs (A.comp x) X
  let f (i : ℕ) := d (i+1)^2 - r^2 * d i^2
  have hu := Excitation.unique hs A ha x
  have hn (i) : 0 ≤ d i := by rw [show d i = _ from (Phase.square hu X i).symm]; exact sq_nonneg _
  have hp (i) : 0 < f i := by
    have hl : r * d i < d (i+1) :=
      sub_pos.mp ((mul_pos h (pow_pos hr i)).trans_le (Phase.persistent hu hr le_rfl i))
    unfold f
    rw [← mul_pow,sub_pos]
    exact pow_lt_pow_left₀ hl (mul_nonneg hr.le (hn i)) (by decide)
  have ht (ε : ℝ) (he : 0 < ε) : ∃ i, f i ≤ ε := by
    obtain ⟨i,hi⟩ := Phase.pulse_small hs ha x X (Real.sqrt_pos.mpr he)
    have hm : d (i+1) ≤ d i := by
      obtain ⟨_,hrec,_⟩ := hu
      unfold d
      rw [readout hrec,readout hrec]
      exact Phase.decreasing (dynamics hrec) _ (Nat.le_succ i)
    refine ⟨i,(sub_le_self _ (mul_nonneg (sq_nonneg _) (sq_nonneg _))).trans ?_⟩
    exact (pow_le_pow_left₀ (hn _) (hm.trans hi) 2).trans_eq (Real.sq_sqrt he.le)
  obtain ⟨i,hi⟩ := bend hp ht
  refine ⟨i,hi.trans_eq ?_⟩
  simp only [signal,diff,sqLag,f,d]
  ring

theorem uniform_age (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (X : PositiveSpan) (hr : 0 < r) (h : ∀ x, 0 < Phase.defect (A.comp x) r X 0) :
    ∃ k : ℕ, ∃ b > 0, ∀ x, b ≤ signal (A.comp x) (r^2) X k := by
  have := ha.compact
  have := inhabited ha
  let d x := diff (sqLag (A.comp x) X)
  let a := r^2
  have hp : 0 < a := sq_pos_of_pos hr
  have hc (k) : Continuous fun x => d x k :=
    (((average ha X k).1.pow 2).sub (continuous_const.mul
      ((average ha X (k+1)).1.pow 2))).add ((average ha X (k+2)).1.pow 2)
  let U k := {x | 0 < signal (A.comp x) a X k}
  have ht (k) : Continuous fun x => signal (A.comp x) a X k :=
    (hc (k+1)).sub (continuous_const.mul (hc k))
  obtain ⟨s,hs'⟩ := isCompact_univ.elim_finite_subcover U
    (fun k => isOpen_lt continuous_const (ht k))
    (fun x _ => Set.mem_iUnion.mpr (some_age hs ha x X hr (h x)))
  let k := s.sup id
  have hl (x) : 0 < signal (A.comp x) a X k := by
    obtain ⟨m,hm,hx⟩ := Set.mem_iUnion₂.mp (hs' (Set.mem_univ x))
    have hm' : m ≤ k := Finset.le_sup (f := id) hm
    have hv : 0 < Phase.slope a (d x) m := div_pos hx (pow_pos hp m)
    have hw : 0 < signal (A.comp x) a X k / a^k :=
      hv.trans_le (Phase.increasing hp (square_curved hs ha x X a) hm')
    simpa only [zero_mul] using (lt_div_iff₀ (pow_pos hp k)).mp hw
  obtain ⟨x,_,hx⟩ := isCompact_univ.exists_isMinOn Set.univ_nonempty (ht k).continuousOn
  exact ⟨k,_,hl x,fun y => hx (Set.mem_univ y)⟩

#print axioms bend
#print axioms moved_class
#print axioms moved_energy
#print axioms square_curved
#print axioms some_age
#print axioms uniform_age
end
end Paired
