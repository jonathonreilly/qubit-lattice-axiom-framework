import StapleEvents

/-! A sufficient condition using only one physical clover
reference and binary questions about full time planes. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear Shear.Ward Shear.Ward.Arm
attribute [local instance] Response.countable Response.prob
open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery
variable (L : Mesh)
namespace Binary
variable {K : ℝ}

def visible : Prop :=
  ∃ d : ℕ, ∀ᶠ n in atTop, 1 ≤ (step L n:ℝ)^d * unitLag L n (step L n)

def tests (K : ℝ) : Prop :=
  ∃ᶠ n in atTop, ∀ (J : Slab (side L n)) (j : ℕ), J.a+step L n = j → j+step L n = J.b →
    ∀ H : Finset ℕ, H.card ≤ 2 → (∀ i ∈ H, i ≤ J.a ∨ J.b ≤ i) →
      Decisions (L.β n) (Strip.edges J H) (Strip.planes (side L n) (insert j H))
        (Strip.planes (side L n) H) K

theorem polynomial {w : ℕ → ℝ} {x C : ℝ} {d : ℕ} (hx : 0 < x)
    (signal : Tendsto (fun n => w n * lag L (Circle.localBlock L) n 1) atTop (𝓝 x))
    (cost : ∀ᶠ n in atTop, w n * L.Z n ^ 2 * L.β n ^ 2 ≤ C * (step L n:ℝ)^d) :
    visible L := by
  refine ⟨d+1,?_⟩
  have t : Tendsto (fun n => (step L n:ℝ)) atTop atTop :=
    tendsto_natCast_atTop_atTop.comp (Mixing.long L)
  filter_upwards [cost,signal.eventually (lt_mem_nhds (half_lt_self hx)),
    t.eventually_ge_atTop (C/(x/2)),room_all L 0] with n h v s m
  have z : lag L (Circle.localBlock L) n 1 = L.Z n^2 * (L.β n^2 * unitLag L n (step L n)) := by
    simpa only [at_step,Shear.Probe.height,pow_zero,one_mul] using Shear.Ward.Arm.sample_eq L n 0
  rw [z,← mul_assoc,← mul_assoc] at v
  have a := m.2 0 le_rfl
  simp only [Shear.Probe.height,pow_zero,one_mul] at a
  have u : 0 ≤ unitLag L n (step L n) :=
    Shear.Smear.pos (N:=side L n) (B:=L.B n+1) _ rfl m.1 (by have := m.1; omega) odd
  have b := mul_le_mul_of_nonneg_right ((div_le_iff₀ (half_pos hx)).mp s)
    (show 0 ≤ (step L n:ℝ)^d * unitLag L n (step L n) by positivity)
  apply le_of_mul_le_mul_left _ (half_pos hx)
  rw [pow_succ]
  linarith only [v,b,mul_le_mul_of_nonneg_right h u]

theorem fits_of_tests (k : 1 ≤ K) (w : tests L K) (v : visible L)
    (room : ∀ᶠ n in atTop, 2*(step L n*step L n) ≤ L.B n+1) :
    Strip.Fits L (factor K) := by
  obtain ⟨d,a⟩ := v
  obtain ⟨p,u⟩ := range_factor k
  have r := Strip.double_range p.le u
  intro M _
  have b := ((tendsto_pow_const_mul_const_pow_of_lt_one d r.1 r.2).comp (Mixing.long L)).const_mul M
  rw [mul_zero] at b
  refine (w.and_eventually (a.and (room.and ((safe L).and
    (b.eventually (gt_mem_nhds one_pos)))))).mono ?_
  rintro n ⟨g,e,o,s,h⟩
  have j : Questions (L.β n) (side L n) (step L n) K :=
    fun J i l u H v z => compare _ (g J i l u H v z)
  refine ⟨window _ k j,step L n,o,?_⟩
  have pp : 0 < step L n := by omega
  apply le_of_mul_le_mul_left _ (by positivity : 0 < (step L n:ℝ)^d)
  change M * ((step L n:ℝ)^d * Strip.double (factor K)^step L n) < 1 at h
  linarith only [e,h]

#print axioms polynomial
#print axioms fits_of_tests
end Binary
end ObliqueWilson.Time.Staple
