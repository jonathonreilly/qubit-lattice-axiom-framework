import Bridge

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed

namespace Excitation
noncomputable section

variable {σ : TupleFunctional} {A : DecompositionData} {m : ℝ}

theorem exp_readout (h : HasMassGap σ m) (Z : PositiveSpan) (k : ℕ) :
    obs σ Z k ≤ (Real.exp (-m)^2)^k * obs σ Z 0 := by
  obtain ⟨hp,hr,hg⟩ := h
  let y := posClass σ hp Z
  let v := move (timeShift σ hp) y
  have ho : ⟪vacuum σ hp,v⟫_ℂ = 0 := by
    change ⟪vacuum σ hp,y - timeShift σ hp (1+1) y⟫_ℂ = 0
    rw [inner_sub_right, ← (dynamics hr).symm, (dynamics hr).fixed, sub_self]
  rw [readout hr, readout hr, orbit, orbit, Nat.cast_zero, (dynamics hr).zero,
    ← pow_mul, Nat.mul_comm 2 k, pow_mul, ← Real.exp_nat_mul, ← mul_pow]
  have ht := pow_le_pow_left₀ (norm_nonneg _) (hg v ho k) 2
  rw [NNReal.coe_natCast, mul_comm (-m)] at ht
  exact ht

theorem all_iff (h : A.IsCanonical σ) (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ)) (hm : 0 < m) :
    (∀ Z, RareBound (obs σ Z) (Real.exp (-m)^2)) ↔ ∀ ξ, HasMassGap (A.comp ξ) m := by
  have := h.compact
  have := h.isProb
  constructor
  · intro bound ξ
    obtain ⟨hp,hr,simple⟩ := hs ξ
    have hd : DenseRange (posClass (A.comp ξ) hp) :=
      ReflectionPositivity.ReconstructionComplements.dense_range_posClass
        hilbertSpace_basic_facts.2.2.2.2.2.1
    refine ⟨hp,hr,from_moved (dynamics hr) simple hd hm ?_⟩
    intro Z
    rw [← readout hr, ← readout hr]
    let a := fun k (x : A.space) => obs (A.comp x) Z k
    refine separate (μ := A.law) (a := a) (r := Real.exp (-m)^2) (by positivity) ?_
      (fun k => (average h Z k).1) ?_ ?_ ?_ ξ
    · intro x s hxs hz
      obtain ⟨u,hus,ho,hxu⟩ := mem_nhds_iff.mp hxs
      have hx : x ∈ measureSupport A.law := by rw [h.measureSupport_eq]; exact Set.mem_univ x
      exact hx ⟨u,⟨ho,measure_mono_null hus hz⟩,hxu⟩
    · intro k x
      obtain ⟨_,hr',_⟩ := hs x
      dsimp only [a]
      rw [readout hr',orbit]
      exact sq_nonneg _
    · intro x
      obtain ⟨_,hr',_⟩ := hs x
      simp only [a, readout hr']
      exact curved (dynamics hr') _ _
    · have heq : (fun k => ∫ x, a k x ∂A.law) = obs σ Z :=
        funext fun k => (average h Z k).2
      rw [heq]
      exact bound Z
  · intro gaps Z
    refine ⟨obs σ Z 0, Eventually.frequently (Eventually.of_forall fun k => ?_)⟩
    have hi (i) : Integrable (fun x => obs (A.comp x) Z i) A.law :=
      (average h Z i).1.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
    rw [← (average h Z k).2, ← (average h Z 0).2, ← integral_const_mul]
    exact integral_mono (hi k) ((hi 0).const_mul _) fun x => exp_readout (gaps x) Z k

#print axioms exp_readout
#print axioms all_iff
end
end Excitation
