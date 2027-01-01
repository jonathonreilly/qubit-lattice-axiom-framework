import Thermal.OrbitDistance

/-! A fixed finite family of gauge-invariant tests. Each test changes
sign under a spatial centre shift, possibly different for each test. -/

namespace GapChain.Thermal
open Wilson Set
noncomputable section

def changeSigns (b : Bits) (u : Triple) : Triple := fun i => signAt b i * u i

theorem signs_twice (b : Bits) (u : Triple) : changeSigns b (changeSigns b u) = u := by
  funext i
  have hi : (signAt b i)⁻¹ = signAt b i := by
    unfold signAt
    split
    · exact flip_inv
    · simp
  change signAt b i * (signAt b i * u i) = _
  exact (congrArg (fun a => a * (signAt b i * u i)) hi.symm).trans (inv_mul_cancel_left ..)

theorem signs_turn (b : Bits) (u : Triple) (g : SU2) :
    changeSigns b (turns g u) = turns g (changeSigns b u) := by
  funext i
  have he : g * signAt b i = signAt b i * g := by
    unfold signAt
    split
    · exact flip_comm _
    · simp
  simp only [turns,changeSigns,← mul_assoc,he]

theorem signs_separation (b : Bits) (u v : Triple) :
    separation (changeSigns b u) (changeSigns b v) = separation u v := by
  refine Finset.sum_congr rfl fun i _ => ?_
  unfold loss changeSigns
  rw [mul_inv_rev,← mul_assoc,mul_assoc (signAt b i),halfTrace_conjugate]

abbrev Probe := Triple × Bits

def oddTest (p : Probe) (u : Triple) :=
  distanceTo p.1 u - distanceTo p.1 (changeSigns p.2 u)

theorem odd_flip (p : Probe) (u : Triple) :
    oddTest p (changeSigns p.2 u) = -oddTest p u := by
  unfold oddTest
  rw [signs_twice,neg_sub]

theorem odd_turn (p : Probe) (u : Triple) (g : SU2) :
    oddTest p (turns g u) = oddTest p u := by
  unfold oddTest
  rw [signs_turn,dist_turns,dist_turns]

theorem odd_continuous (p : Probe) : Continuous (oddTest p) := by
  have hc : Continuous (changeSigns p.2) := by unfold changeSigns; fun_prop
  exact (dist_continuous p.1).sub ((dist_continuous p.1).comp hc)

theorem odd_change (p : Probe) (u v : Triple) :
    (oddTest p u - oddTest p v)^2 ≤ 192 * separation u v := by
  have hh := dist_change p.1 (changeSigns p.2 u) (changeSigns p.2 v)
  rw [signs_separation] at hh
  unfold oddTest
  linarith only [hh,dist_change p.1 u v,
    sq_nonneg (distanceTo p.1 u - distanceTo p.1 v +
      (distanceTo p.1 (changeSigns p.2 u) - distanceTo p.1 (changeSigns p.2 v)))]

theorem odd_detect (u : Triple) : ∃ p, 0 < oddTest p u ^ 2 := by
  have hz : distanceTo u u = 0 := by
    obtain ⟨g,hg⟩ := dist_attained u u
    have he : turns 1 u = u := by funext i; simp [turns]
    exact le_antisymm ((dist_bound u u 1).trans_eq (by rw [he,sep_same]))
      ((sep_nonneg ..).trans_eq hg)
  choose g hg using fun b => dist_attained u (changeSigns b u)
  obtain ⟨b,i,hi⟩ := triple_mismatch u u g
  have hpos : 0 < distanceTo u (changeSigns b u) := by
    rw [← hg b]
    refine Finset.sum_pos' (fun _ _ => sub_nonneg.mpr (halfTrace_le_one _))
      ⟨i, Finset.mem_univ _, ?_⟩
    exact sub_pos.mpr (lt_of_le_of_ne (halfTrace_le_one _) (fun h => hi (aligned h)))
  exact ⟨(u,b),sq_pos_of_ne_zero (sub_ne_zero.mpr (ne_of_lt (hz.trans_lt hpos)))⟩

theorem odd_family :
    ∃ (s : Finset Probe) (d : ℝ), 0 < d ∧ ∀ u, d ≤ ∑ p ∈ s, oddTest p u ^ 2 := by
  let U (p : Probe) := {u | 0 < oddTest p u ^ 2}
  have ho (p) : IsOpen (U p) := isOpen_lt continuous_const ((odd_continuous p).pow 2)
  have hc : univ ⊆ ⋃ p, U p := fun u _ => mem_iUnion.mpr (odd_detect u)
  obtain ⟨s,hs⟩ := isCompact_univ.elim_finite_subcover U ho hc
  have hp (u : Triple) (hu : u ∈ univ) : 0 < ∑ p ∈ s, oddTest p u ^ 2 := by
    obtain ⟨p,hp,he⟩ := mem_iUnion₂.mp (hs hu)
    exact Finset.sum_pos' (fun _ _ => sq_nonneg _) ⟨p,hp,he⟩
  have hcont : Continuous (fun u => ∑ p ∈ s, oddTest p u ^ 2) :=
    continuous_finsetSum _ fun p _ => (odd_continuous p).pow 2
  obtain ⟨d,hd,he⟩ := isCompact_univ.exists_forall_le' hcont.continuousOn hp
  exact ⟨s,d,hd,fun u => he u (mem_univ _)⟩

#print axioms signs_twice
#print axioms signs_turn
#print axioms signs_separation
#print axioms odd_flip
#print axioms odd_turn
#print axioms odd_continuous
#print axioms odd_change
#print axioms odd_detect
#print axioms odd_family
end
end GapChain.Thermal
