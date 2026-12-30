import WilsonTimeSlab
import WilsonTimeLaw
import WilsonGaugeLayers

/-!
The conditional expectation on two boundary planes uses only
spatial links. For opposite planes its square integrates to the
transverse pair, including the contribution across the periodic seam.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time
open Fold Wave

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (L : Slab N) (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G)
  (cy : Cyclic G) (β : ℝ)

def point (t : ℕ) : Site N := Pi.single 2 (t : ZMod N)

include ct cy in
theorem spatial {U V : Field G N}
    (h : ∀ x, L.depth.r x = 3 → ∀ i : Fin 4, i ≠ 2 → U x i = V x i) :
    predict L.depth β 3 U = predict L.depth β 3 V := by
  let g := fun y : Site N =>
    let x := y - Pi.single 2 1
    if L.depth.r x = 3 then (V x 2)⁻¹ * U x 2 else 1
  have wall (x : Site N) (hx : L.depth.r x = 3) : g x = 1 := by
    simp only [g,L.disjoint x hx,↓reduceIte]
  let f : Obs G N := ⟨mark G 0,mark_cont ct _⟩
  have fg (W : Field G N) : f (gauge g W) = f W := by
    simp only [f,ContinuousMap.coe_mk,mark,sides,atCorner,gauge_face cy]
  have e : predict L.depth β 3 (gauge g U) = predict L.depth β 3 U :=
    Band.project_gauge L.depth ct cy β (tailMask 3) g fg U
  rw [← e]
  apply predict_layer L.depth ct β (by decide)
  intro x hx
  funext i
  simp only [Fold.gauge,wall x hx,one_mul]
  by_cases hi : i = 2
  · subst i
    have h₂ : g (x + Pi.single 2 1) = (V x 2)⁻¹ * U x 2 := by
      simp only [g,add_sub_cancel_right,hx,↓reduceIte]
    rw [h₂]
    group
  · have h₂ : L.depth.r (x + Pi.single i 1) = 3 := by
      apply (L.wall _).mpr
      simpa [Ne.symm hi] using (L.wall x).mp hx
    rw [wall _ h₂,inv_one,mul_one,h x hx i hi]

include ct cy in
theorem prediction_rev (hp : L.opposed) (U : Field G N) :
    predict L.depth β 3 (Time.reflect L.a U) = predict L.depth β 3 U := by
  apply spatial L ct cy
  intro x hx i hi
  simp [Time.reflect,invert,perm,hi,L.mirror_wall hp x hx]

include ct in
theorem read_far {x : Site N} (h : L.a+2 ≤ (x 2).val) (k : (x 2).val+2 ≤ L.b) :
    pair G β x = ∫ U, predict L.depth β 3 U * mark G x U ∂law G N β := by
  apply test_prediction L.depth ct β 3 (mark_cont ct x)
  apply mark_keep
  intro i hi _
  simp only [tailMask,decide_eq_true_eq]
  have := L.far x h k
  omega

include ct s cy in
theorem identity (hp : L.opposed) :
    pair G β (point (N := N) (2*L.a)) = powerAt L.depth β G 3 := by
  have ha := L.left
  have hb := L.right
  have t := L.span
  have ho := hp
  unfold Slab.opposed at ho
  have val : (point (N := N) (2*L.a) 2).val = 2*L.a := by
    rw [point,Pi.single_eq_same,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
  have pt : rev (L.a : ZMod N) 0 = point (2*L.a) := by
    funext i
    by_cases e : i = 2 <;> simp [rev,point,e,two_mul]
  have cp := predict_cont L.depth ct β 3
  have m := test_prediction L.depth ct β 3 cp (predict_keep L.depth β 3)
  rw [read_far L ct β (by omega) (by omega),powerAt]
  simp_rw [sq]
  rw [← m,← integral_rev (L.a : ZMod N) ct s cy β (fun U => mark G 0 U * predict L.depth β 3 U)]
  simp only [mark_rev _ s cy,pt,prediction_rev L ct cy β hp,mul_comm]

#print axioms spatial
#print axioms prediction_rev
#print axioms read_far
#print axioms identity
end ObliqueWilson.Time
