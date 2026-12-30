import WilsonResponsePacking

/-! The traced product along a simple segment and an arbitrary return path. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob

def path (xs : List (Site N)) (U : Field G N) : SU :=
  (xs.map fun x => readLink U x 0).prod

omit [NeZero N] in
theorem path_off (xs : List (Site N)) {z : Site N} (h : z ∉ xs)
    {U V : Field G N} (e : Local.agreeOff z U V) : path xs U = path xs V := by
  unfold path
  apply congrArg List.prod
  exact List.map_congr_left (fun x hx => congrFun (e x (by rintro rfl; exact h hx)) 0)

omit [NeZero N] in
theorem path_cont (xs : List (Site N)) : Continuous (path xs) := by
  have : IsTopologicalGroup SU := G.topologicalGroup
  induction xs with
  | nil => exact continuous_const
  | cons x xs ih =>
    change Continuous (fun U : Field G N => readLink U x 0 * path xs U)
    have c : Continuous (fun U : Field G N => readLink U x 0) := by
      change Continuous (fun U : FieldN N => U x 0)
      fun_prop
    exact c.mul ih

def word (xs : List (Site N)) (B : C(Field G N, SU)) : Obs G N :=
  letI : IsTopologicalGroup SU := G.topologicalGroup
  ⟨fun U => τ (path xs U * B U),(show Continuous τ from ct).comp
    ((path_cont xs).mul B.continuous)⟩

def tag (x : Site N) : Face N := ⟨(x,0,1),show (0 : Fin 4) < 1 by decide⟩

omit [NeZero N] in
theorem once (xs : List (Site N)) (B : C(Field G N, SU)) (simple : xs.Nodup)
    (x : Site N) (hx : x ∈ xs)
    (off : ∀ U V, Local.agreeOff x U V → B U = B V) :
    singleVisit (tag x) (word xs B) := by
  obtain ⟨l,r,rfl⟩ := List.mem_iff_append.mp hx
  have hr : x ∉ r := (List.nodup_cons.mp (List.nodup_append.mp simple).2.1).1
  have hl : x ∉ l := fun h => (List.nodup_append.mp simple).2.2 x h x List.mem_cons_self rfl
  refine ⟨fun U => path r U * B U * path l U,?_,?_⟩
  · intro U V h
    change Local.agreeOff x U V at h
    dsimp only
    rw [path_off l hl h,path_off r hr h,off _ _ h]
  intro U
  change τ (path (l ++ x :: r) U * B U) = τ (readLink U x 0 * (path r U * B U * path l U))
  have a : path (l ++ x :: r) U = path l U * (readLink U x 0 * path r U) := by
    simp only [path,List.map_append,List.prod_append,List.map_cons,List.prod_cons]
  rw [a,mul_assoc,cyc (path l U)]
  simp only [mul_assoc]

theorem perimeter (hn : 2 ≤ N) (xs : List (Site N)) (B : C(Field G N, SU))
    (g : Obs G N) (simple : xs.Nodup)
    (back : ∀ x ∈ xs, ∀ U V, Local.agreeOff x U V → B U = B V)
    (out : ∀ x ∈ xs, ∀ U V, Local.agreeOff x U V → g U = g V) :
    (∫ U, τ (path xs U * B U) * g U ∂law G N β)^2 ≤
      factor β ^ (xs.length / 25) *
      ((∫ U, τ (path xs U * B U)^2 ∂law G N β) * (∫ U, g U^2 ∂law G N β)) := by
  let D := xs.toFinset.image tag
  have e : bases D = xs.toFinset := by
    simp only [bases,D,image_image,Function.comp_def,tag,image_id']
  have t := decay β hn (word xs B) g D (by
    intro p hp
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hp
    have k := List.mem_toFinset.mp hx
    exact fundamental _ _ (once xs B simple x k (back x k))) (by
    intro p hp
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hp
    exact out x (List.mem_toFinset.mp hx))
  rw [e,List.toFinset_card_of_nodup simple,symmetry _ (word xs B) g,sq] at t
  simp only [sq]
  exact t

#print axioms path_off
#print axioms path_cont
#print axioms once
#print axioms perimeter
end ObliqueWilson.Response
