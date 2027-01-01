import PrepareEndpoint

/-! A family of local observables centered at the origin. The
translated families need no norm closure or additivity. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open StressCharge.Wightman.Pulse
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E}
  {u V r : ℝ} {D : ℕ} {x w : H} {B : Op H}

structure VacuumNet (T : HermitianScalarTheory H) where
  ball : ℝ → Set (Op H)
  star : ∀ r, 0 < r → ∀ A ∈ ball r, ContinuousLinearMap.adjoint A ∈ ball r
  extend : ∀ r s, 0 < r → ∀ a : RealVec4, (∀ j, r + 4 * |a j| ≤ s) →
    ∀ A ∈ ball r, move T a A ∈ ball s
  causal : ∀ r s, 0 < r → 0 < s → ∀ a b : RealVec4,
    (∃ j : Fin 3, r + s + |a 0 - b 0| < |a j.succ - b j.succ|) →
    ∀ A ∈ ball r, ∀ B ∈ ball s, Commute (move T a A) (move T b B)
  cyclic : ∀ x : H, ∀ ε : ℝ, 0 < ε →
    ∃ r : ℝ, 0 < r ∧ ∃ A ∈ ball r, ‖x - A T.vacuum‖ ≤ ε

variable (N : VacuumNet T)

def VacuumNet.room (hu : 0 < u) : Room T u where
  ops := N.ball (2/u)
  star := N.star _ (by positivity)
  localize a b sep A h B k := by
    obtain ⟨j,l⟩ := sep
    rw [show (4:ℝ)/u = 2/u+2/u by ring] at l
    exact N.causal _ _ (by positivity) (by positivity) a b ⟨j,l⟩ A h B k
  dense x ε he := by
    obtain ⟨r,hr,C,m,e⟩ := N.cyclic x ε he
    refine ⟨C,e,?_⟩
    have d : 0 < 8/u := by positivity
    obtain ⟨s,hs⟩ := exists_nat_gt ((2/u+r)/(8/u))
    filter_upwards [eventually_ge_atTop s] with n hn
    intro i h A ha
    have t : 2/u+r < (i.1:ℝ) * (8/u) :=
      (div_lt_iff₀ d).mp (hs.trans_le (by exact_mod_cast hn.trans h))
    have sep : ∃ j : Fin 3, 2/u+r+|spot u i 0 - (0:RealVec4) 0| <
        |spot u i j.succ - (0:RealVec4) j.succ| := by
      refine ⟨0,?_⟩
      simpa only [Pi.zero_apply,sub_zero,spot,Fin.cons_zero,Fin.cons_succ,abs_zero,
        add_zero,space,Matrix.cons_val_zero] using t.trans_le (le_abs_self _)
    simpa only [move_zero] using N.causal _ _ (by positivity) hr _ _ sep A ha C m

theorem VacuumNet.inside (hu : 0 < u) (h : B ∈ N.ball (1/(2*u))) (b : RealVec4)
    (small : ∀ j, |b j| ≤ 1/(4*u)) (t : ℝ) (ht : t ∈ Set.Icc 0 (1/(16*u))) :
    Inside (N.room hu) (move T (b + time t) B) := by
  intro C p
  apply p
  apply N.extend (1/(2*u)) _ (by positivity) _ _ B h
  intro j
  have l : |time t j| ≤ 1/(16*u) := by
    have a := ht.1
    have z := ht.2
    fin_cases j
    · simpa [time,abs_of_nonneg a] using z
    all_goals change |(0:ℝ)| ≤ 1/(16*u); rw [abs_zero]; positivity
  rw [Pi.add_apply]
  have m : 1/(2*u) + 4*(1/(4*u)+1/(16*u)) ≤ 2/u := by field_simp; norm_num
  linarith only [m,abs_add_le (b j) (time t j),small j,l]

#print axioms VacuumNet.room
#print axioms VacuumNet.inside
end StressCharge.Preparation
