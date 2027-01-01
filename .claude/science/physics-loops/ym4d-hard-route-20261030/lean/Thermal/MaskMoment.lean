import Thermal.MaskPermute

/-! All geometric plaquettes can be marked when at most one period
fails to be positive and even. Every plane has a usable normal. -/

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {N : Sides} {β u : ℝ}

def canReflect (N : Sides) (i : Dir) := Even (N i) ∧ 2 ≤ N i

theorem clear_axes (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1)
    (s : Finset Dir) (hs : ∀ i ∈ s, canReflect N i) {P : FaceMask N} (hp : maskSymm P) :
    ∃ Q : FaceMask N, maskSymm Q ∧ maskMean β u P ≤ maskMean β u Q ∧
      ∀ i ∈ s, unmarked Q i := by
  induction s using Finset.induction_on with
  | empty => exact ⟨P,hp,le_rfl,by simp⟩
  | @insert i s _ ih =>
    obtain ⟨A,ha,hpa,he⟩ := ih fun j hj => hs j (Finset.mem_insert_of_mem hj)
    obtain ⟨hN,h2⟩ := hs i (Finset.mem_insert_self ..)
    obtain ⟨Q,hq,haq,hh⟩ := remove_axis hb hu h1 i hN h2 ha
    refine ⟨Q,hq,hpa.trans haq,fun j hj => hh j ?_⟩
    exact (Finset.mem_insert.mp hj).imp_right (he j)

theorem mask_bound (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j)
    {P : FaceMask N} (hp : maskSymm P) :
    maskMean β u P ≤ partition β N := by
  classical
  let s := Finset.univ.filter (canReflect N)
  obtain ⟨Q,hq,hPQ,he⟩ := clear_axes hb hu h1 s (fun _ h => (Finset.mem_filter.mp h).2) hp
  have hv (x : Site N) (p : Plane) : Q x p.val.1 p.val.2 = false := by
    rcases hN _ _ p.property.ne with h|h
    · exact he _ (Finset.mem_filter.mpr ⟨Finset.mem_univ _,h⟩) _ _
    rw [hq]
    exact he _ (Finset.mem_filter.mpr ⟨Finset.mem_univ _,h⟩) _ _
  refine hPQ.trans_eq ?_
  simp [maskMean,maskLog,hv,faceLog,partition]

abbrev Plaquettes (N : Sides) := Finset (Site N × Plane)

def selectMask (s : Plaquettes N) : FaceMask N := by
  classical
  exact fun x i j => decide (∃ p : Plane, (x,p) ∈ s ∧
    ((i = p.val.1 ∧ j = p.val.2) ∨ (i = p.val.2 ∧ j = p.val.1)))

theorem select_symm (s : Plaquettes N) : maskSymm (selectMask s) := by
  intro x i j
  unfold selectMask
  apply decide_eq_decide.mpr
  exact exists_congr fun p => by tauto

theorem select_plane (s : Plaquettes N) (x : Site N) (p : Plane) :
    selectMask s x p.val.1 p.val.2 = true ↔ (x,p) ∈ s := by
  unfold selectMask
  rw [decide_eq_true_eq]
  constructor
  · rintro ⟨q,hq,⟨h,k⟩|⟨h,k⟩⟩
    · rw [show p = q from Subtype.ext (Prod.ext h k)]
      exact hq
    have hl := p.property
    rw [h,k] at hl
    exact (lt_asymm hl q.property).elim
  · exact fun hp => ⟨p,hp,Or.inl ⟨rfl,rfl⟩⟩

def totalLoss (s : Plaquettes N) (U : Config N) :=
  ∑ p ∈ s, (1 - halfTrace (transport U p.1 p.2.val.1 p.2.val.2))

theorem selected_log (s : Plaquettes N) (β u : ℝ) (U : Config N) :
    maskLog β u (selectMask s) U = (↑(2*s.card : ℕ) : ℝ)*Real.log u +
      ((1-u)*β) * totalLoss s U := by
  classical
  let D (p : Site N × Plane) := 1 - halfTrace (transport U p.1 p.2.val.1 p.2.val.2)
  have h : maskLog β u (selectMask s) U =
      ∑ p ∈ s, (2*Real.log u + ((1-u)*β) * D p) := by
    conv_rhs =>
      rw [show s = Finset.univ.filter (fun x => x ∈ s) by ext; simp,
        Finset.sum_filter,Fintype.sum_prod_type]
    simp only [maskLog,faceLog,select_plane,D]
  rw [h,Finset.sum_add_distrib,Finset.sum_const,nsmul_eq_mul,← Finset.mul_sum]
  change _ + ((1-u)*β) * totalLoss s U = _
  push_cast
  ring

theorem wilson_joint_moment (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j)
    (s : Plaquettes N) :
    u^(2*s.card) *
      (∫ U, density β U * Real.exp (((1-u)*β) * totalLoss s U) ∂haar N) ≤ partition β N := by
  refine le_trans (le_of_eq ?_) (mask_bound hb hu h1 hN (select_symm s))
  rw [← integral_const_mul]
  refine integral_congr_ae (ae_of_all _ fun U => ?_)
  dsimp only
  rw [selected_log,Real.exp_add,Real.exp_nat_mul,Real.exp_log hu]
  ring

#print axioms clear_axes
#print axioms mask_bound
#print axioms select_symm
#print axioms select_plane
#print axioms selected_log
#print axioms wilson_joint_moment
end
end GapChain.Thermal
