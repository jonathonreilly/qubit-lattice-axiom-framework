import WilsonPlaneExterior

/-!
S contains the resampled origins, I includes all affected plaquette
bases, E covers the seams. Count orientations by a simple upper bound.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.SlabEnergy
open Fold Information

variable {N : ℕ} [NeZero N] {G : GaugeModel}

def faces (I : Finset (Site N)) : Finset (Face N) := univ.filter fun p => p.val.1 ∈ I

theorem member {I : Finset (Site N)} (p : Face N) : p ∈ faces I ↔ p.val.1 ∈ I := by
  simp [faces]

theorem count (I : Finset (Site N)) : ((faces I).card : ℝ) ≤ 16 * I.card := by
  let f : ↥(faces I) → (↥I × Fin 4 × Fin 4) :=
    fun p => (⟨p.val.val.1,(member _).mp p.property⟩,p.val.val.2)
  have j : Function.Injective f := by
    intro p q e
    apply Subtype.ext
    apply Subtype.ext
    have v := congrArg (fun z : ↥I × Fin 4 × Fin 4 => (z.1.val,z.2)) e
    exact v
  have t := Fintype.card_le_of_injective f j
  simp only [Fintype.card_coe,Fintype.card_prod,Fintype.card_fin] at t
  exact_mod_cast (show (faces I).card ≤ 16*I.card by omega)

def bill (I : Finset (Site N)) (U : Field G N) := ∑ p ∈ faces I, energy G U p

structure Frame (N : ℕ) [NeZero N] where
  S : Finset (Site N)
  I : Finset (Site N)
  E : Finset (Site N)
  R : Region N
  fixed : ∀ x, R.has x ↔ x ∉ S
  outer : ∀ x, x ∉ I → x ∉ S ∧ ∀ i, x+Pi.single i 1 ∉ S
  inner : ∀ x, x ∈ I → x ∉ E → x ∈ S ∧ ∀ i, x+Pi.single i 1 ∈ S

variable (F : Frame N) (U V : Field G N)

theorem outside (p : Face N) (h : p ∉ faces F.I) :
    energy G (F.R.join U V) p = energy G U p := by
  rcases p with ⟨⟨x,a,b⟩,ha⟩
  have w := F.outer x (mt (member (⟨(x,a,b),ha⟩ : Face N)).mpr h)
  have k (y : Site N) (hy : y ∉ F.S) : F.R.join U V y = U y := by
    simp only [Region.join,sew,if_pos (show F.R.k _ = true from (F.fixed y).mpr hy)]
  simp only [energy,k _ w.1,k _ (w.2 a),k _ (w.2 b)]

theorem account :
    action G (F.R.join U V) - bill F.I (F.R.join U V) = action G U - bill F.I U := by
  unfold action bill
  rw [← sum_add_sum_compl (faces F.I) (energy G (F.R.join U V)),
    ← sum_add_sum_compl (faces F.I) (energy G U),add_sub_cancel_left,add_sub_cancel_left]
  exact sum_congr rfl fun p hp => outside F U V p (mem_compl.mp hp)

variable (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) {δ : ℝ} {O : Set G.Carrier}
  (small : Pressure.small G O δ) (hv : V ∈ patch G F.S O)

omit [NeZero N] in
include tr in
theorem limits (p : Face N) : 0 ≤ energy G U p ∧ energy G U p ≤ 2 := by
  rcases p with ⟨⟨x,a,b⟩,h⟩
  dsimp only [energy]
  have t := abs_le.mp (tr (U x a * U (x + Pi.single a 1) b *
    (U (x + Pi.single b 1) a)⁻¹ * (U x b)⁻¹))
  constructor <;> linarith

include small hv in
theorem interior (p : Face N) (h : p ∈ faces F.I) (e : p ∉ faces F.E) :
    energy G (F.R.join U V) p ≤ δ := by
  rcases p with ⟨⟨x,a,b⟩,ha⟩
  have w := F.inner x ((member _).mp h) (mt (member (⟨(x,a,b),ha⟩ : Face N)).mpr e)
  have k (y : Site N) (hy : y ∈ F.S) (j : Fin 4) : F.R.join U V y j ∈ O := by
    have r : ¬ F.R.k (F.R.d.r y) = true := fun h => (F.fixed y).mp h hy
    simp only [Region.join,sew,if_neg r]
    exact inside hv hy j
  exact small _ (k _ w.1 a) _ (k _ (w.2 a) b) _ (k _ (w.2 b) a) _ (k _ w.1 b)

include small hv tr in
theorem charge (p : 0 ≤ δ) :
    bill F.I (F.R.join U V) ≤ 16*F.I.card*δ + 32*F.E.card := by
  let W := F.R.join U V
  have a : ∑ x ∈ faces F.I, energy G W x ≤
      ∑ x ∈ faces F.I, (δ + if x ∈ faces F.E then 2 else 0) := by
    apply sum_le_sum
    intro x hx
    split
    · linarith only [p,(limits W tr x).2]
    next e => simpa using interior F U V small hv x hx e
  refine a.trans ?_
  rw [sum_add_distrib,← sum_filter,sum_const,sum_const,nsmul_eq_mul,nsmul_eq_mul]
  have b : ((faces F.I).filter fun x => x ∈ faces F.E) ⊆ faces F.E :=
    fun _ h => (mem_filter.mp h).2
  have z : (((faces F.I).filter fun x => x ∈ faces F.E).card : ℝ) ≤
      (faces F.E).card := by exact_mod_cast card_le_card b
  linarith only [mul_le_mul_of_nonneg_right (count F.I) p,z,count F.E]

#print axioms count
#print axioms account
#print axioms interior
#print axioms charge
end ObliqueWilson.Time.SlabEnergy
