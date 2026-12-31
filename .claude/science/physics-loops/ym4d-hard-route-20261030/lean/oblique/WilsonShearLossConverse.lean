import WilsonShearLossTest

/-! Under the physical hypotheses and mesh alignment, the
fixed-width condition is also necessary. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}
open Filter Topology Wave.Band.Transverse
variable {A : Axis} {D : ℕ} (P : Rotation A D) (K : Momentum p) (L : Mesh)

theorem loss_of_gap (live : p.law.μ ≠ 0) (adj : Adjacent K L)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ A.energy) (grid : Aligned L)
    (gap : Gap A) : ∀ᶠ j in atTop, ∀ᶠ n in atTop, enough L n j := by
  filter_upwards [strict_drop K L live adj support gap 32768,grid] with j hj step
  filter_upwards [hj,step,L.fits _ (R_pos j),L.fits _ (R_pos (j+1))] with n h e px py
  obtain ⟨a,b,x,y,ab,dbl⟩ := e
  have fit : 8 ≤ L.B n + 1 := by omega
  refine ⟨a,b,x,y,by omega,ab,dbl,by omega,fit,?_⟩
  have z := squeeze (N:=2*(L.B n+1)) (L.β n) rfl fit
    (show 4 ≤ a by omega) ab dbl (by omega)
  unfold raw at h ⊢
  rw [x,y] at h
  rw [x]
  linarith only [h,z.2.1]

include P in
theorem gap_iff_loss (hd : 6 ≤ D)
    (curl : ∀ r : ℝ, 0 < r → A.signal r = (p.u r).H)
    (live : p.law.μ ≠ 0) (adj : Adjacent K L)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ A.energy) (grid : Aligned L) :
    Gap A ↔ LossTest L :=
  ⟨fun gap => (loss_of_gap K L live adj support grid gap).mono fun _ h => h.frequently,
    gap_of_loss P K L hd curl adj⟩

#print axioms loss_of_gap
#print axioms gap_iff_loss
end ObliqueWilson.Time.Shear.Smear
