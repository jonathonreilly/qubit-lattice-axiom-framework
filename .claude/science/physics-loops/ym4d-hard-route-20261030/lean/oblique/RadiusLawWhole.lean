import RadiusLawMatch

/-! A match of local averages determines all later point values on the original mesh, for every physical clock sequence and the original common normalization. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

open Shear.Smear Shear.Probe Shear.Probe.LocalTime Averages
open Real
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

variable (L : Mesh) (v : 0 < (p.u 1).V)
include v

theorem whole (g : Averages.Local p L) : realizes L id (fun t => (p.u t).V / (p.u 1).V) := by
  intro t b a y
  apply Metric.tendsto_nhds.mpr
  intro ε ep
  by_contra h
  have k : ∃ᶠ n in atTop, ¬ dist (value L n (a n)) ((p.u t).V / (p.u 1).V) < ε := by
    simpa only [Filter.Frequently,not_not,id_eq] using h
  obtain ⟨ρ,r,f⟩ := Nat.exists_strictMono_subsequence (frequently_atTop'.mp k)
  obtain ⟨ψ,i,u,l⟩ := along L ρ r
  have d := l _ b a y
  rw [match_all p L g v (r.comp i) l b] at d
  obtain ⟨n,w⟩ := (Metric.tendsto_nhds.mp d ε ep).exists
  exact f (ψ n) w

theorem extend {w : ℕ → ℝ} {c d : ℝ} (nn : ∀ n, 0 ≤ w n) (z : 0 < c)
    (lo : c < 1) (hi : 1 < d) (h : Enclose p L w c d) {t : ℝ} (ct : c < t)
    {a : ℕ → ℕ} (time : AtTime L a t) :
    Tendsto (fun n => w n * Averages.raw L n (a n)) atTop (𝓝 (p.u t).V) := by
  rcases lt_or_ge t d with b|b
  · exact point_limit p L nn h (z.trans ct) ct b time
  have g : Averages.Local p L := ⟨w,c,d,nn,z,lo,hi,h⟩
  have e : Tendsto (fun n => w n * unit L n) atTop (𝓝 (p.u 1).V) :=
    point_limit p L nn h one_pos lo hi (Channel.clock L one_pos)
  have q := e.mul (whole p L v g t (hi.trans_le b) a time)
  rw [mul_div_cancel₀ _ v.ne'] at q
  apply q.congr'
  filter_upwards [native_live L p g v] with n r
  simp only [id_eq,value,mul_assoc,mul_inv_cancel_left₀ r.ne']

#print axioms whole
#print axioms extend
end ObliqueWilson.Time.Staple.Radius.Channel.Law
