import WilsonPlaneInsert

/-! Every test of the same outgoing links has the same mean in
the translated trial. Use a canonical junction at time t. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (r : Fin 4 → G.Carrier)

def standard (N : ℕ) [NeZero N] (t : ℕ) : Diagram N where
  E := one N t
  D := block N 0 (t+1)
  A := block N t (t+1)
  B := block N 0 N
  ed x h := by rw [has] at h; rw [in_block]; omega
  ea x h := by rw [has] at h; rw [in_block]; omega
  ab x _ := entire x
  db x _ := entire x
  meet x h k := by rw [in_block] at h k; rw [has]; omega

def errorAt (N : ℕ) [NeZero N] (t : ℕ) :=
  1 - trial (standard N t) ct β (relative ct β r (Time.point t))

omit [SecondCountableTopology G.Carrier] in
theorem base_move (y : Site N) (f : Field G N → ℝ) :
    (∫ U, f (Fold.move y U) ∂base G N) = ∫ U, f U ∂base G N := by
  let e : Field G N ≃ᵐ Field G N :=
    ⟨⟨Fold.move y,Fold.move (-y),fun U => by simpa using undo (-y) U,undo y⟩,
      (move_pres _).measurable,(move_pres _).measurable⟩
  exact (show MeasurePreserving e (base G N) (base G N) from move_pres _).integral_comp' f

theorem move_density (y : Site N) {A B : Region N} (h : ∀ x, A.has x ↔ B.has (y+x))
    (U : Field G N) :
    A.density ct β (Fold.move y U) = B.density ct β U := by
  change (∫ V, weight β (A.join (Fold.move y U) V) ∂base G N) =
    ∫ V, weight β (B.join U V) ∂base G N
  rw [← base_move y (fun V => weight β (A.join (Fold.move y U) V))]
  apply integral_congr_ae
  filter_upwards with V
  have k : A.join (Fold.move y U) (Fold.move y V) = Fold.move y (B.join U V) := by
    funext x
    have w := h x
    unfold Region.has at w
    simp only [Region.join,sew,w,Fold.move]
  rw [k,weight,weight,translate_action]

omit [SecondCountableTopology G.Carrier] in
theorem move_relative (y x : Site N) (U : Field G N) :
    relative ct β r x (Fold.move y U) = relative ct β r (y+x) U := by
  have a : changeLinks r x (Fold.move y U) = Fold.move y (changeLinks r (y+x) U) := by
    funext i j
    simp [changeLinks,Fold.move]
  simp only [relative,ContinuousMap.coe_mk,weight,a,translate_action]

theorem uniform (A B : Slab N) (e : A.b = B.a) {t : ℕ} (a : A.b = A.a+t)
    (b : B.b = B.a+t) (x : Site N) (hx : (x 2).val = A.b) :
    1 - trial (cut A B e) ct β (relative ct β r x) = errorAt ct β r N t := by
  let y := x - Time.point t
  have h : y + Time.point t = x := sub_add_cancel _ _
  have z : y 2 = Time.point (N:=N) A.a 2 := by
    rw [show y 2 = x 2 - Time.point t 2 from rfl,← ZMod.natCast_zmod_val (x 2),hx,a]
    simp [Time.point]
  have l := B.right
  have k (u : Site N) : ((y+u) 2).val =
      if A.a+(u 2).val < N then A.a+(u 2).val else A.a+(u 2).val-N := by
    rw [← Information.shifted u (by omega : A.a < N),Pi.add_apply,z,Pi.add_apply]
  have p : ∀ u, (standard N t).D.has u ↔ (cut A B e).D.has (y+u) := by
    intro u
    simp only [standard,cut,in_block,Slab.in_closed,k]
    have := (u 2).val_lt
    split <;> omega
  have q : ∀ u, (standard N t).A.has u ↔ (cut A B e).A.has (y+u) := by
    intro u
    simp only [standard,cut,in_block,Slab.in_closed,k]
    have := (u 2).val_lt
    split <;> omega
  have v : ∀ u, (standard N t).E.has u ↔ (cut A B e).E.has (y+u) := by
    intro u
    simp only [standard,cut,has,k]
    have := (u 2).val_lt
    split <;> omega
  rw [errorAt,value,value]
  conv_rhs => rw [← base_move y]
  simp only [joint,ContinuousMap.coe_mk,move_density ct β y p,move_density ct β y q,
    move_density ct β y v,move_relative ct β r y,h]

#print axioms move_density
#print axioms uniform
end ObliqueWilson.Time.Information.Junction
