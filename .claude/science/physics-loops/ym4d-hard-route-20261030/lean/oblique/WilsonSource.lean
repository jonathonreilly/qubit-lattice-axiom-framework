import WilsonLocal

/-!
The initial observable reads a bounded number of sites. It is centered
by an exact global permutation of the finite periodic lattice.
-/
noncomputable section
open MeasureTheory Finset YangMills.Wilson
namespace ObliqueWilson.Local
open Fold
variable {N : ℕ} {G : GaugeModel}

def patch (N : ℕ) := ((src (0 : Site N)).biUnion src).biUnion dst

theorem patch_size : (patch N).card ≤ 125 :=
  count_union (count_union (count_src _) count_src) count_dst

theorem patch_depth (d : Depth N) (i : Site N) (h : i ∈ patch N) : d.r i ≤ 3 := by
  obtain ⟨x,hx,hi⟩ := mem_biUnion.mp h
  obtain ⟨y,hy,hx⟩ := mem_biUnion.mp hx
  have a := src_depth d _ _ hy
  have b := src_depth d _ _ hx
  have c := dst_depth d _ _ hi
  have e := d.origin
  omega

theorem patch_read {U V : Field G N} (same : ∀ j ∈ patch N, U j = V j) :
    mark G 0 U = mark G 0 V := by
  have read (x : Site N) (hx : x ∈ (src (0 : Site N)).biUnion src)
      (a b : Fin 4) (hab : a < b) :
      energy G U ⟨(x,a,b),hab⟩ = energy G V ⟨(x,a,b),hab⟩ :=
    read_face _ fun k hk => same k (mem_biUnion.mpr ⟨x,hx,hk⟩)
  have e (a b : Fin 4) (hab : a < b) :
      atCorner G 0 a b hab U = atCorner G 0 a b hab V := by
    unfold atCorner
    rw [read 0 (mem_biUnion.mpr ⟨0,mem_insert_self _ _,mem_insert_self _ _⟩),
      read (0-Pi.single a 1) (mem_biUnion.mpr ⟨0,mem_insert_self _ _,step_src _ a⟩),
      read (0-Pi.single b 1) (mem_biUnion.mpr ⟨0,mem_insert_self _ _,step_src _ b⟩),
      read (0-Pi.single a 1-Pi.single b 1) (mem_biUnion.mpr
        ⟨0-Pi.single a 1,step_src _ a,step_src _ b⟩)]
  simp only [mark,sides,e]

def source (i : Site N) : ℝ := if i ∈ patch N then 8 else 0

theorem initial (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) :
    Osc (mark G (0 : Site N)) source := by
  constructor
  · intro i
    unfold source
    split <;> norm_num
  intro i U V eq
  unfold source
  split
  · exact (abs_sub _ _).trans (add_le_add (mark_max tr 0 U) (mark_max tr 0 V)
      |>.trans (by norm_num))
  · rename_i h
    rw [patch_read (U := U) (V := V) (fun j hj => eq j (by rintro rfl; contradiction)),
      sub_self,abs_zero]

theorem zero_mark [NeZero N] [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)
    (symm : SymmTrace G) (β : ℝ) (y : Site N) :
    (∫ U, mark G y U ∂law G N β) = 0 := by
  have e (U : Field G N) : mark G 0 (move y U) = mark G y U := by rw [translate_mark,add_zero]
  simp_rw [← e]
  rw [translate_int y ct β (mark G 0)]
  let d := diagonal N
  let k := univ.sup d.r + 2
  let K := fun _ : ℕ => true
  have keep : Kept d K (mark G 0) := by
    intro U V
    rw [show sew d K U V = U by funext i; simp [sew,K]]
  have odd (i : ℕ) (h : i ∈ ({k} : Finset ℕ)) (U : Field G N) :
      mark G 0 (flip d i U) = -mark G 0 U := by
    rw [mem_singleton.mp h]
    exact inner d (by unfold k; omega) U
  have z (U : Field G N) : response d K β k U = 0 := by
    have m (X : Field G N) : marginal d K (weight β) X = weight β X := by
      have a (V : Field G N) : sew d K X V = X := by funext i; simp [sew,K]
      simp [marginal,a]
    have t : shift d K k U = turn U := by
      rw [shift,if_pos (show K k by rfl)]
      funext x
      exact if_pos ((le_sup (f := d.r) (mem_univ x)).trans (Nat.le_add_right _ 2))
    have a := action_block symm (turn U)
    have p (f : Face N) : block (turn U) f = block U f := by
      rw [block,turn_turn,block,add_comm]
    simp_rw [p] at a
    have l : action G (turn U) = action G U := by linarith only [a,action_block symm U]
    simp only [response,t,m,weight,l,sub_self,zero_div]
  rw [fold_int d K ct symm β (mark_cont ct 0) keep (by simp [K]) odd]
  simp [factors,z]

#print axioms patch_size
#print axioms initial
#print axioms zero_mark
end ObliqueWilson.Local
