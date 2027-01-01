import RadiusOriginSufficient

/-! Conversely, any such normalized scalar heat limit forces the same finite tests with slack in the rate. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

open Shear.Smear Shear.Probe Shear.Probe.LocalTime Real
variable (L : Mesh)

variable {α : Type*} [MeasurableSpace α] (S : CurlRay.Spectrum α)

theorem heat_pos (unit : CurlRay.heat S (log 1) = 1) (t : ℝ) (a : 0 < t) :
    0 < CurlRay.heat S (log t) := by
  have z : NeZero S.μ := by
    constructor
    intro e
    rw [CurlRay.heat,e,integral_zero_measure] at unit
    exact zero_ne_one unit
  rw [CurlRay.heat,exp_log a]
  exact integral_exp_pos (S.finite t a)

theorem heat_rate {m : ℝ} (h : ∀ᵐ x ∂S.μ, m ≤ S.E x) (t : ℝ) (a : 1 < t) :
    exp m * CurlRay.heat S (log (t+1)) ≤ CurlRay.heat S (log t) := by
  have d := one_pos.trans a
  have e : 0 < t+1 := by positivity
  rw [CurlRay.heat,CurlRay.heat,exp_log e,exp_log d,← integral_const_mul]
  apply integral_mono_ae ((S.finite _ e).const_mul _) (S.finite _ d)
  filter_upwards [h] with x w
  rw [← exp_add]
  exact exp_le_exp.mpr (by linarith)

theorem necessary {φ : ℕ → ℕ} (i : StrictMono φ)
    (unit : CurlRay.heat S (log 1) = 1)
    (g : all_times L φ (fun t => CurlRay.heat S (log t)))
    {m : ℝ} (p : 0 < m) (e : ∀ᵐ x ∂S.μ, m ≤ S.E x) : tests L := by
  have h := heat_pos S unit
  choose c q k using short_pass L i g h
  have l : realizes L φ (fun t => CurlRay.heat S (log t)) := fun _ a => g _ (one_pos.trans a)
  refine ⟨c,m/2,q,half_pos p,fun j => ?_⟩
  have z := eventual_pass L i l (h 2 (by norm_num)) (heat_rate S e) (half_lt_self p) (j+1)
    (Nat.succ_pos _)
  have w : ∀ᶠ n in atTop, ∀ a ∈ Finset.range (j+1), check L c (φ n) a :=
    (eventually_all_finset _).mpr fun a _ => k a
  apply i.tendsto_atTop.frequently
  exact (w.and z).frequently.mono fun n b =>
    ⟨fun a d => b.1 a (mem_range.mpr (Nat.lt_succ_of_le d)),_,Nat.le_succ j,b.2⟩

theorem criterion : tests L ↔ full L := by
  refine ⟨sufficient L,?_⟩
  rintro ⟨φ,i,S,t,l,m,p,e⟩
  exact necessary L S i t l p e

#print axioms heat_pos
#print axioms heat_rate
#print axioms necessary
#print axioms criterion
end ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin
