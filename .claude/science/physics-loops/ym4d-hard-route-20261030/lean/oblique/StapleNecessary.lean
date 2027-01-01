import StapleDeficit

/-! Even the three-plane test requires strictly better factors
on the outward leg and an increasing number of return offsets. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear Shear.Ward Shear.Ward.Arm
attribute [local instance] Response.countable Response.prob
namespace Triple
open Strip
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery
open Shear.Ward.Arm.Distant
variable (L : Mesh)

theorem count_return {B s d : ℕ} {k : ℝ} (size : 100 ≤ N) (b : 1/64000 < |β|)
    (h : s ≤ N) (a : Triple.Check β N B s d k) :
    ∃ J : Finset ℕ, J ⊆ range s ∧ 16 * ((d+1:ℕ):ℝ) * Real.log s ≤ (J.card:ℝ) + 8 ∧
      ∀ i ∈ J, ∃ w : ℝ, 1 ≤ w ∧ Binary.factor w < explicit N s β ∧
        Binary.Decisions β (planes N {0,B+(i+1)*s}) (planes N {B+i*s,0}) (planes N {0}) w := by
  obtain ⟨_,I,K,_,z,r,q⟩ := a
  have p : 0 ≤ fraction β N := (Real.exp_pos _).le
  refine ⟨better s I K (fraction β N),filter_subset _ _,
    Triple.count p (refresh_sum β size b h) z r,?_⟩
  intro i u
  have v : fraction β N < loss I K i := (mem_filter.mp u).2
  have e : i ∈ I := by
    by_contra t
    rw [loss,if_neg t] at v
    exact p.not_gt v
  rw [loss,if_pos e] at v
  refine ⟨K i,z i e,?_,q i e⟩
  rw [Binary.factor,explicit,if_neg b.not_ge]
  linarith only [v]

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
variable (g : Tables p L (Circle.localBlock L)) (ok : Shear.Probe.LocalTime.Aligned L)
  (live : 0 < (p.u 1).V)
include g ok live

theorem visible_large (d : ℕ) : ∀ᶠ n in atTop,
    1 ≤ (step L n:ℝ)^d * unitLag L n (step L n) → 1/64000 < |L.β n| := by
  filter_upwards [tiny L p g ok live 1,room_mul L d] with n v a
  intro z
  by_contra! b
  have j := v b
  rw [one_mul] at j
  have t : (step L n:ℝ) ≤ 2^step L n := by exact_mod_cast (Nat.lt_two_pow_self (n:=step L n)).le
  have u := pow_le_pow_left₀ (Nat.cast_nonneg _) t d
  rw [← pow_mul,mul_comm (step L n) d] at u
  have r := pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) a
  have x := pos_of_mul_pos_right (zero_lt_one.trans_le z) (by positivity)
  exact j.not_ge (z.trans (mul_le_mul_of_nonneg_right (u.trans r) x.le))

theorem necessary {d : ℕ} {k : ℝ} (hp : 1 ≤ k) (h : Sequence L d k) :
    ∃ᶠ n in atTop, 1/64000 < |L.β n| ∧
      Binary.factor k < explicit (side L n) (step L n) (L.β n) ∧
      ∃ J : Finset ℕ, J ⊆ range (step L n) ∧
        16 * ((d+1:ℕ):ℝ) * Real.log (step L n) ≤ (J.card:ℝ) + 8 ∧
        ∀ i ∈ J, ∃ w : ℝ, 1 ≤ w ∧ Binary.factor w < explicit (side L n) (step L n) (L.β n) ∧
          Binary.Decisions (L.β n) (planes (side L n) {0,L.B n+1+(i+1)*step L n})
            (planes (side L n) {L.B n+1+i*step L n,0}) (planes (side L n) {0}) w := by
  have t : Tendsto (fun n => (step L n:ℝ)) atTop atTop :=
    tendsto_natCast_atTop_atTop.comp (Mixing.long L)
  refine (h.and_eventually ((visible_large L p g ok live d).and
    ((room_mul L 1).and (((Mixing.long L).eventually_ge_atTop 100).and
      (t.eventually (eventually_gt_atTop (8*k^2))))))).mono ?_
  rintro n ⟨⟨v,u⟩,a,b,c,e⟩
  have z : 100 ≤ side L n := by unfold side; omega
  have j : step L n ≤ side L n := by unfold side; omega
  have r := refresh_sum (L.β n) z (a v) j
  refine ⟨a v,?_,count_return (L.β n) z (a v) j u⟩
  rw [Binary.factor,explicit,if_neg (a v).not_ge]
  have y : 0 < k := by linarith only [hp]
  have l := mul_lt_mul_of_pos_right e (show 0 < fraction (L.β n) (side L n) from Real.exp_pos _)
  exact sub_lt_sub_left ((lt_div_iff₀ (by positivity : 0 < 16*k^2)).mpr
    (by linarith only [l,r])) _

#print axioms count_return
#print axioms visible_large
#print axioms necessary

end Triple
end ObliqueWilson.Time.Staple
