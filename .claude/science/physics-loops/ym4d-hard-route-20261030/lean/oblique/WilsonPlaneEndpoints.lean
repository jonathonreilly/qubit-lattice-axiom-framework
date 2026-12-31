import WilsonPlaneChain
import WilsonSliceComplement

/-!
On opposite walls the path squared gives the joint density.
Acting on the square root of the terminal density therefore
costs at most the square root of the partition function.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

namespace Strip

def root (i : ℕ) : Obs G N :=
  ⟨fun U => Real.sqrt ((one N i).density ct β U), ((one N i).density ct β).continuous.sqrt⟩

theorem root_pos (i : ℕ) (U : Field G N) : 0 < root ct β i U :=
  Real.sqrt_pos.mpr ((one N i).pos ct β _)

theorem root_kept (i : ℕ) : (one N i).reads (root ct β i) :=
  fun U V => congrArg Real.sqrt (marginal_kept _ _ (weight β) U V)

theorem root_sq (i : ℕ) :
    root ct β i * root ct β i = (one N i).density ct β := by
  ext U
  exact Real.mul_self_sqrt ((one N i).pos ct β U).le

theorem avg_cs (A : Region N) (f g : Obs G N) (U : Field G N) :
    (A.avg (f*g) U)^2 ≤ A.avg (f*f) U * A.avg (g*g) U := by
  let ν := base G N
  let c := (sew_cont (G:=G) A.d A.k).comp (continuous_const (y:=U) |>.prodMk continuous_id)
  let x : Obs G N := ⟨fun V => f (A.join U V), f.continuous.comp c⟩
  let y : Obs G N := ⟨fun V => g (A.join U V), g.continuous.comp c⟩
  change test ν y x ^ 2 ≤ test ν x x * test ν y y
  apply Orbit.quad (show 0 ≤ test ν x x from (square ν).pos x)
  intro t
  have k : 0 ≤ test ν (t • x - y) (t • x - y) := (square ν).pos _
  rw [map_sub,map_smul,symmetry ν (_-_) x,symmetry ν (_-_) y,map_sub,map_smul,
    map_sub (test ν y),map_smul,symmetry ν x y] at k
  simp only [smul_eq_mul] at k
  linarith only [k]

theorem other {i j : ℕ} (d : i ≠ j) (U : Field G N) :
    (one N i).avg ((one N j).density ct β) U = Split.Z G N β := by
  have h (V : Field G N) :
      (one N j).density ct β ((one N i).join U V) = (one N j).density ct β V := by
    apply Band.same_kept _ ((one N j).reads_avg ⟨weight β,weight_cont ct β⟩)
    intro x hx
    have e : ¬(one N i).has x := by
      rw [has]
      have u := (has _ _).mp hx
      omega
    unfold Region.has at e
    simp [Region.join,sew,e]
  change (∫ V, (one N j).density ct β ((one N i).join U V) ∂base G N) = _
  simp_rw [h]
  have e := marginal_int (one N j).d (one N j).k (weight_cont ct β)
    (f := fun _ => (1:ℝ)) continuous_const (fun _ _ => rfl)
  simp only [mul_one] at e
  exact e

variable (s : SymmTrace G) (cy : Cyclic G) (L : Slab N) (op : L.opposed)
include s cy op

theorem square_path :
    path L.depth β ct true * path L.depth β ct true = (both L).density ct β := by
  let h : Transfer.Complement L L := ⟨L.a,by omega,by unfold Slab.opposed at op; omega⟩
  ext U
  have e : path L.depth β ct false U = path L.depth β ct true U := by
    rw [← Transfer.path_reverse (up:=true) (down:=false) L L h.r (fun x => h.side_eq x true)
      (fun x => h.side_eq x false) s cy β ct]
    apply Transfer.spatialPath ct cy
    intro x hx i hi
    change Time.reflect L.a U x i = U x i
    simp [Time.reflect,invert,perm,hi,L.mirror_wall op x hx]
  rw [ContinuousMap.mul_apply]
  exact (congrArg (path L.depth β ct true U * ·) e.symm).trans (factorize L.depth β ct U)

theorem end_bound (U : Field G N) :
    send ct β L (root ct β L.b) U ^ 2 ≤ (one N L.a).density ct β U * Split.Z G N β := by
  have a : (one N L.a).sub (both L) := fun x hx => (at_both L x).mpr (Or.inl ((has _ _).mp hx))
  have b : (one N L.b).sub (both L) := fun x hx => (at_both L x).mpr (Or.inr ((has _ _).mp hx))
  have k := (one N L.b).reads_mono _ b (root_kept ct β L.b)
  have t : (one N L.a).avg ((both L).density ct β) = (one N L.a).density ct β :=
    (one N L.a).tower _ a ⟨weight β,weight_cont ct β⟩
  rw [send,← (one N L.a).tower _ a,(both L).extract _ _ k]
  change ((one N L.a).avg (path L.depth β ct true * root ct β L.b) U)^2 ≤ _
  have v := avg_cs (one N L.a) (path L.depth β ct true) (root ct β L.b) U
  rwa [square_path ct β s cy L op,t,root_sq,other ct β (by have := L.span; omega)] at v

#print axioms avg_cs
#print axioms square_path
#print axioms end_bound
end Strip
end ObliqueWilson.Time.Information
