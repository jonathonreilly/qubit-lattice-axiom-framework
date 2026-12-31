import WilsonSliceAttach

/-!
The temporal links based on a boundary plane can be integrated
as well. This permits reflection through a seam without retaining
incoming temporal links.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split Information
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (cy : Cyclic G) (β : ℝ) (I : Slab N) (up : Bool)
include cy

theorem fixedPath (h : Site N → G.Carrier) (U : Field G N) :
    path I.depth β ct up (gauge h U) = path I.depth β ct up U := by
  have ch (f : Field G N → ℝ) : (∫ W, f (gauge h W) ∂base G N) =
      ∫ W, f W ∂base G N := by simpa [vary] using vary_int (1 : Field G N) h f
  have e (V : Field G N) : (ends I).join (gauge h U) (gauge h V) =
      gauge h ((ends I).join U V) := by
    funext x i
    by_cases t : I.depth.r x = 3 <;> simp [Region.join,ends,Split.wall,sew,Fold.gauge,t]
  change (∫ V, piece I.depth β up ((ends I).join (gauge h U) V) ∂base G N) =
    ∫ V, piece I.depth β up ((ends I).join U V) ∂base G N
  rw [← ch (fun V => piece I.depth β up ((ends I).join (gauge h U) V))]
  simp only [e,piece,gauge_face cy]

theorem spatialPath {U V : Field G N}
    (e : ∀ x, I.depth.r x = 3 → ∀ i : Fin 4, i ≠ 2 → U x i = V x i) :
    path I.depth β ct up U = path I.depth β ct up V := by
  let g := fun y : Site N =>
    let x := y - Pi.single 2 1
    if I.depth.r x = 3 then (V x 2)⁻¹ * U x 2 else 1
  have a (x : Site N) (hx : I.depth.r x = 3) : g x = 1 := by
    simp only [g,I.disjoint x hx,↓reduceIte]
  rw [← fixedPath ct cy β I up g U]
  apply Band.same_kept I.depth (marginal_kept I.depth Split.wall (piece I.depth β up))
  intro x hx
  have t : I.depth.r x = 3 := of_decide_eq_true hx
  funext i
  simp only [Fold.gauge,a x t,one_mul]
  by_cases hi : i = 2
  · subst i
    have k : g (x + Pi.single 2 1) = (V x 2)⁻¹ * U x 2 := by simp [g,t]
    rw [k]
    group
  · have k : I.depth.r (x + Pi.single i 1) = 3 := by
      apply (I.wall _).mpr
      simpa [Ne.symm hi] using (I.wall x).mp t
    rw [a _ k,inv_one,mul_one,e x t i hi]

def fill (U V : Field G N) : Field G N :=
  fun x i => if I.depth.r x = 3 ∧ i ≠ 2 then U x i else V x i

theorem integrate_time (U : Field G N) :
    path I.depth β ct up U = ∫ V, piece I.depth β up (fill I U V) ∂base G N := by
  let ν := base G N
  let f := fun p : Field G N × Field G N => piece I.depth β up (fill I U p.1)
  have j : (∫ p, f p ∂ν.prod ν) = ∫ V, piece I.depth β up (fill I U V) ∂ν := by
    simpa [f] using integral_fun_fst (μ:=ν) (ν:=ν) (fun V => piece I.depth β up (fill I U V))
  have e (V W) : fill I U (sew I.depth Split.wall V W) =
      sew I.depth Split.wall (fill I U V) W := by
    funext x i
    by_cases h : I.depth.r x = 3 <;> simp [sew,Split.wall,fill,h]
  have k (V : Field G N) : path I.depth β ct up (fill I U V) = path I.depth β ct up U := by
    apply spatialPath ct cy
    intro x hx i hi
    simp [fill,hx,hi]
  have c : Continuous (fun p : Field G N × Field G N =>
      piece I.depth β up (fill I U (sew I.depth Split.wall p.1 p.2))) := by
    apply (piece_cont I.depth β ct up).comp
    apply continuous_pi
    intro x
    apply continuous_pi
    intro i
    by_cases h : I.depth.r x = 3 <;> by_cases l : i = 2 <;>
      simp [fill,sew,Split.wall,h,l] <;> fun_prop
  rw [← j,← exchange_int I.depth Split.wall f]
  rw [integral_prod (fun p => f (exchange I.depth Split.wall p)) (Information.integrable _ c)]
  simp only [f,exchange,e]
  change _ = ∫ V, path I.depth β ct up (fill I U V) ∂ν
  simp [k,ν]

#print axioms spatialPath
#print axioms integrate_time
end ObliqueWilson.Time.Transfer
