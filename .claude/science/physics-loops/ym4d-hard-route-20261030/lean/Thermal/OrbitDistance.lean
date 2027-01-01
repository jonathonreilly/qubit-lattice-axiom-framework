import Thermal.Holonomy

/-! Test simultaneous conjugacy by the minimum loss to a reference triple.
The estimate on squared differences is uniform in the reference. -/

namespace GapChain.Thermal
open Wilson Set
noncomputable section

def turns (g : SU2) (u : Triple) : Triple := fun i => g * u i * g⁻¹

def separation (u v : Triple) := ∑ i, loss (u i) (v i)

theorem sep_nonneg (u v : Triple) : 0 ≤ separation u v :=
  Finset.sum_nonneg fun _ _ => sub_nonneg.mpr (halfTrace_le_one _)

theorem sep_le (u v : Triple) : separation u v ≤ 6 := by
  have h (x : SU2) : -halfTrace x ≤ 1 :=
    (halfTrace_centerMinus x).symm.trans_le (halfTrace_le_one _)
  refine le_trans (Finset.sum_le_sum (s := Finset.univ) (f := fun i => loss (u i) (v i))
    (g := fun _ => (2:ℝ)) fun i _ => ?_) (by norm_num)
  unfold loss
  linarith only [h (u i * (v i)⁻¹)]

theorem sep_flip (u v : Triple) : separation u v = separation v u :=
  Finset.sum_congr rfl fun _ _ => loss_swap ..

theorem sep_same (u : Triple) : separation u u = 0 := by
  simp [separation,loss, show halfTrace 1 = 1 by simpa using align_self 1]

theorem sep_turns (u v : Triple) (g : SU2) :
    separation (turns g u) (turns g v) = separation u v := by
  refine Finset.sum_congr rfl fun i _ => ?_
  unfold turns loss
  rw [show g*u i*g⁻¹ * (g*v i*g⁻¹)⁻¹ = g*(u i*(v i)⁻¹)*g⁻¹ by group, halfTrace_conjugate]

attribute [local fun_prop] continuous_halfTrace

def distanceTo (q u : Triple) := ⨅ g : SU2, separation (turns g q) u

theorem dist_bound (q u : Triple) (g : SU2) :
    distanceTo q u ≤ separation (turns g q) u :=
  ciInf_le (show BddBelow (range fun a => separation (turns a q) u) from
    ⟨0,by rintro _ ⟨a,rfl⟩; exact sep_nonneg ..⟩) _

set_option maxHeartbeats 800000 in
theorem dist_attained (q u : Triple) : ∃ g, separation (turns g q) u = distanceTo q u := by
  have hc : Continuous (fun g => separation (turns g q) u) := by
    have ht (i : Fin 3) : Continuous (fun g : SU2 => loss (turns g q i) (u i)) := by
      have h : Continuous (fun g : SU2 => turns g q i * (u i)⁻¹) :=
        (((continuous_id.mul continuous_const).mul continuous_id.inv).mul continuous_const)
      exact continuous_const.sub (continuous_halfTrace.comp h)
    simp only [separation,Fin.sum_univ_three]
    exact ((ht 0).add (ht 1)).add (ht 2)
  obtain ⟨g,_,hg⟩ := isCompact_univ.exists_isMinOn univ_nonempty hc.continuousOn
  exact ⟨g,le_antisymm (le_ciInf fun a => hg (mem_univ a)) (dist_bound q u g)⟩

theorem dist_turns_le (q u : Triple) (g : SU2) :
    distanceTo q (turns g u) ≤ distanceTo q u := by
  obtain ⟨a,ha⟩ := dist_attained q u
  have he : turns (g*a) q = turns g (turns a q) := by
    funext i
    simp [turns,mul_assoc]
  exact (dist_bound q _ (g*a)).trans_eq (by rw [he,sep_turns,ha])

theorem dist_turns (q u : Triple) (g : SU2) :
    distanceTo q (turns g u) = distanceTo q u := by
  refine le_antisymm (dist_turns_le ..) ?_
  have he : turns g⁻¹ (turns g u) = u := by
    funext i
    simp [turns,mul_assoc]
  simpa only [he] using dist_turns_le q (turns g u) g⁻¹

theorem dist_change_le (q u v : Triple) (h : distanceTo q v ≤ distanceTo q u) :
    (distanceTo q u - distanceTo q v)^2 ≤ 48 * separation u v := by
  obtain ⟨g,hg⟩ := dist_attained q v
  let t := (distanceTo q u - distanceTo q v) / 12
  have ht : 0 ≤ t := by unfold t; linarith
  have ht' : t ≤ 1 := by
    unfold t
    linarith only [(dist_bound q u 1).trans (sep_le ..), (sep_nonneg ..).trans_eq hg]
  have hp := Finset.sum_le_sum (s := Finset.univ) fun i _ =>
    loss_path t (u i) (v i) (turns g q i)
  rw [Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum,← Finset.mul_sum] at hp
  change t * separation u (turns g q) ≤
    (t+1)*separation u v + t*(t+1)*separation v (turns g q) at hp
  rw [sep_flip u,sep_flip v,hg] at hp
  have hs := mul_le_mul_of_nonneg_left (dist_bound q u g) ht
  have hb := mul_le_mul_of_nonneg_right ht' (sep_nonneg u v)
  have hc := mul_le_mul_of_nonneg_left (hg ▸ sep_le (turns g q) v :
    distanceTo q v ≤ 6) (sq_nonneg t)
  unfold t at hp hs hb hc
  linarith only [hp,hs,hb,hc]

theorem dist_change (q u v : Triple) :
    (distanceTo q u - distanceTo q v)^2 ≤ 48 * separation u v := by
  rcases le_total (distanceTo q v) (distanceTo q u) with h|h
  · exact dist_change_le q u v h
  · rw [sub_sq_comm,sep_flip]
    exact dist_change_le q v u h

set_option maxHeartbeats 600000 in
theorem dist_continuous (q : Triple) : Continuous (distanceTo q) := by
  refine continuous_iff_continuousAt.mpr fun u => Metric.tendsto_nhds.mpr ?_
  intro ε hε
  have hc : Continuous (fun v => 48 * separation v u) := by
    have ht (i : Fin 3) : Continuous (fun v : Triple => loss (v i) (u i)) := by
      have h : Continuous (fun v : Triple => v i * (u i)⁻¹) :=
        (continuous_apply i).mul continuous_const
      exact continuous_const.sub (continuous_halfTrace.comp h)
    simp only [separation,Fin.sum_univ_three]
    exact continuous_const.mul (((ht 0).add (ht 1)).add (ht 2))
  have he : 48 * separation u u < ε^2 := by rw [sep_same,mul_zero]; positivity
  filter_upwards [hc.continuousAt.eventually (gt_mem_nhds he)] with v hv
  rw [Real.dist_eq]
  exact (sq_lt_sq₀ (abs_nonneg _) hε.le).mp (by rw [sq_abs]; exact (dist_change q v u).trans_lt hv)

#print axioms sep_nonneg
#print axioms sep_le
#print axioms sep_flip
#print axioms sep_same
#print axioms sep_turns
#print axioms dist_bound
#print axioms dist_attained
#print axioms dist_turns_le
#print axioms dist_turns
#print axioms dist_change_le
#print axioms dist_change
#print axioms dist_continuous
end
end GapChain.Thermal
