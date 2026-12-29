import WilsonMixed

/-!
Additivity of log weights for the simultaneous changes. A face
in either action uses at most one label. The remaining labels
make zero individual contribution to that face.
-/
noncomputable section
open YangMills.Wilson Finset
namespace ObliqueWilson.Overlap
open Fold
variable {G : GaugeModel} {N r : ℕ} {β : ℝ}

def located (x : Site N) (s : Fin r → Moves) : Moves := by
  classical
  exact if h : ∃ i : Fin r, x = center N r i then s h.choose else (false,0,true)

variable (w : Frame G β) (s : Fin r → Moves)
def turns (x : Site N) (a : Fin 4) :=
  if (located x s).1 ∧ a = 2 then w.R else (1:G.Carrier)
def frames (x : Site N) := w.H (located x s).2.1 (located x s).2.2

variable [NeZero N] (hr : 24 ≤ r) (room : 2*r+6 ≤ N)
include hr room in
theorem untouched (x : Site N) (hx : (box N).r x ≤ r) :
    frames w s x = 1 ∧ ∀ a, turns w s x a = 1 := by
  have a : ¬∃ i : Fin r, x = center N r i := by
    rintro ⟨i,rfl⟩
    exact (not_lt.mpr hx) ((flat_center hr room i).outer _ (Or.inl rfl))
  simp [frames,turns,located,a,w.one]

def reads (x z : Site N) := ∀ a : Fin 4, 2 ≤ a → z a = x a ∨ z a = x a + 1

omit [NeZero N] in
theorem follows {x z : Site N} (h : reads x z) (k : Fin 4) :
    hit x z ∧ hit x (z + Pi.single k 1) := by
  constructor
  · intro a ha
    exact (h a ha).imp_right Or.inl
  · intro a ha
    by_cases e : a = k
    · subst k
      rcases h a ha with u|u <;> simp [u]
    · rcases h a ha with u|u <;> simp [e,u]

variable {x : Site N} (i : Fin r)
  (only : ∀ j : Fin r, hit x (center N r j) → j = i)

include only in
omit [NeZero N] in
theorem local_label (z : Site N) (hz : hit x z) :
    located z s = if z = center N r i then s i else (false,0,true) := by
  unfold located
  split
  · rename_i h
    have a : h.choose = i := only h.choose (h.choose_spec ▸ hz)
    rw [a,if_pos (h.choose_spec.trans (congrArg _ a))]
  · rename_i h
    rw [if_neg (fun e => h ⟨i,e⟩)]

include only in
omit [NeZero N] in
theorem local_edge (U : Field G N) (z : Site N) (hz : reads x z) (a : Fin 4) :
    vary (turns w s) (frames w s) U z a = motion w (center N r i) (s i) U z a := by
  have h := follows hz a
  have p (y : Site N) (hy : hit x y) :
      frames w s y = point (center N r i) (w.H (s i).2.1 (s i).2.2) y := by
    unfold frames point
    rw [local_label s i only y hy]
    split <;> simp [w.one]
  simp only [vary,motion,Fold.gauge,p _ h.1,p _ h.2,turns,local_label s i only _ h.1]
  by_cases e : z = center N r i <;> by_cases b : a = 2 <;> cases k : (s i).1 <;>
    simp [e,b,k,alter]

omit [NeZero N] in
theorem missed (U : Field G N) (z : Site N) (hz : reads x z) (a : Fin 4)
    (y : Site N) (hy : ¬hit x y) (m : Moves) :
    motion w y m U z a = U z a := by
  have h := follows hz a
  have b : z ≠ y := by rintro rfl; exact hy h.1
  have c : z + Pi.single a 1 ≠ y := by rintro rfl; exact hy h.2
  cases k : m.1 <;> simp [motion,Fold.gauge,point,k,alter,b,c]

def arrange (N r : ℕ) [NeZero N] (b : Bool) (U : Field G N) :=
  if b then Fold.flip (box N) r U else U

private theorem same_face (b : Bool) (k : ℕ) {U V : Field G N}
    (eq : ∀ z, reads x z → ∀ a, U z a = V z a) (a l : Fin 4) (al : a < l) :
    energy G (arrange N k b U) (square x a l al) =
      energy G (arrange N k b V) (square x a l al) := by
  have atEdge (z : Site N) (hz : reads x z) (t : Fin 4) :
      arrange N k b U z t = arrange N k b V z t := by
    have h : reads x (mirror z) := by
      intro j hj
      have e : axis j = j := by
        have e : j = 2 ∨ j = 3 := by omega
        rcases e with rfl|rfl <;> decide
      simpa only [mirror,e] using hz j hj
    cases b <;> simp only [arrange,Fold.flip,turn,Bool.false_eq_true,↓reduceIte,ite_apply,
      eq _ hz,eq _ h]
  have u : reads x x := fun _ _ => Or.inl rfl
  have v (t : Fin 4) : reads x (x + Pi.single t 1) := by
    intro j _
    by_cases e : j = t <;> simp [e]
  simp only [energy,square,atEdge _ u,atEdge _ (v a),atEdge _ (v l)]

include hr room in
theorem additive_log (U : Field G N) (b : Bool) :
    -β * action G (arrange N r b (vary (turns w s) (frames w s) U)) =
      -β * action G (arrange N r b U) +
        ∑ j, increment w (center N r j) (arrange N r b) U (s j) := by
  let F := fun (V : Field G N) p => -β * energy G (arrange N r b V) p
  let Y := fun j => motion w (center N r j) (s j) U
  let Z := vary (turns w s) (frames w s) U
  have a (p : Face N) : F Z p - F U p = ∑ j, (F (Y j) p - F U p) := by
    obtain ⟨⟨x,t,l⟩,tl⟩ := p
    obtain ⟨m,hm⟩ : ∃ m : Fin r, ∀ j, hit x (center N r j) → j = m := by
      by_cases h : ∃ j, hit x (center N r j)
      · obtain ⟨m,a⟩ := h
        exact ⟨m,fun j hj => disjoint hr room x j m hj a⟩
      · exact ⟨⟨0,by omega⟩,fun j hj => False.elim (h ⟨j,hj⟩)⟩
    rw [sum_eq_single_of_mem m (mem_univ _)]
    · exact congrArg (fun v => -β * v - F U ⟨(x,t,l),tl⟩)
        (same_face b r (U := Z) (V := Y m) (local_edge w s m hm U) t l tl)
    · intro j _ ne
      exact sub_eq_zero.mpr (congrArg (fun v => -β*v)
        (same_face b r (U := Y j) (V := U) (x := x)
          (fun z hz u => missed w U z hz u _ (fun hj => ne (hm j hj)) (s j)) t l tl))
  have e := sum_congr (show (univ : Finset (Face N)) = univ from rfl) (fun p _ => a p)
  rw [sum_comm (s := (univ : Finset (Face N))) (t := (univ : Finset (Fin r)))] at e
  simp only [F,Y,Z,sum_sub_distrib,← mul_sum] at e
  simp only [increment,action,sum_sub_distrib,← mul_sum]
  exact sub_eq_iff_eq_add'.mp e

#print axioms local_edge
#print axioms additive_log
end ObliqueWilson.Overlap
