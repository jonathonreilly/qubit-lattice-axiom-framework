import WilsonPlaneLocal

/-!
A change on the wall can be made at one endpoint of each of
two independent paths. The two perturbed endpoints need not agree.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (r : Fin 4 → G.Carrier) (x : Site N) (L : Slab N)

def halfRatio (up : Bool) : Obs G N :=
  ⟨fun U => piece L.depth β up (changeLinks r x U) / piece L.depth β up U,
    ((piece_cont L.depth β ct up).comp (change_cont r x)).div
      (piece_cont L.depth β ct up) (fun _ => (Real.exp_pos _).ne')⟩

omit [SecondCountableTopology G.Carrier] in
theorem relative_product :
    relative ct β r x = halfRatio ct β r x L false * halfRatio ct β r x L true := by
  ext U
  simp only [relative,halfRatio,ContinuousMap.mul_apply,ContinuousMap.coe_mk]
  rw [mul_comm,div_mul_div_comm,pieces,pieces]

theorem paths (U W : Field G N) :
    path L.depth β ct true U * path L.depth β ct false W =
    ∫ V, piece L.depth β true ((both L).join U V) *
      piece L.depth β false ((both L).join W V) ∂base G N := by
  let X := (both L).join U
  let Y := (both L).join W
  let ν := base G N
  let d := L.depth
  let f := fun p : Field G N × Field G N =>
    piece d β true (X p.1) * piece d β false (Y p.1)
  have i : (∫ p, f p ∂ν.prod ν) =
      ∫ V, piece d β true (X V) * piece d β false (Y V) ∂ν := by
    simpa [f,ν] using integral_fun_fst (μ := ν) (ν := ν)
      (fun V => piece d β true (X V) * piece d β false (Y V))
  change (∫ V, piece d β true (X V) ∂ν) * (∫ V, piece d β false (Y V) ∂ν) = _
  rw [← integral_prod_mul,← i,← exchange_int d (tailMask 3) f]
  apply integral_congr_ae
  filter_upwards with p
  have a : piece d β true (X p.1) = piece d β true (X (sew d (tailMask 3) p.1 p.2)) := by
    apply localize
    intro y hy
    have e : 3 ≤ d.r y := hy
    simp [X,sew,tailMask,e]
  have b : piece d β false (Y p.2) = piece d β false (Y (sew d (tailMask 3) p.1 p.2)) := by
    apply localize
    intro y hy
    have e : d.r y ≤ 3 := hy
    rcases e.eq_or_lt with eq|lt
    · change L.depth.r y = 3 at eq
      simp [Y,both,sew,Split.wall,eq]
    · simp [Y,sew,tailMask,not_le.mpr lt]
  rw [a,b]
  rfl

omit [SecondCountableTopology G.Carrier] in
theorem move_wall (hx : (both L).has x) (U V : Field G N) :
    changeLinks r x ((both L).join U V) = (both L).join (changeLinks r x U) V := by
  funext y i
  by_cases h : y = x
  · subst y
    unfold Region.has at hx
    simp [Region.join,sew,hx,changeLinks]
  by_cases k : (both L).k ((both L).d.r y) <;> simp [Region.join,sew,changeLinks,h,k]

theorem path_same (op : L.opposed) (s : SymmTrace G) (cy : Cyclic G) (U : Field G N) :
    path L.depth β ct false U = path L.depth β ct true U := by
  apply mul_left_cancel₀ (path_pos L.depth β ct true U).ne'
  rw [factorize]
  exact (congrArg (fun f : Obs G N => f U) (square_path ct β s cy L op)).symm

#print axioms relative_product
#print axioms paths
#print axioms path_same
end ObliqueWilson.Time.Information.Junction
