import WilsonProject

/-!
One retained layer insulates an interior observable from the
outside. Enlarge the mask up to the full exterior first, then
remove the added coordinates by iterated product integration.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Wave
open Fold
variable {N : ℕ} {G : GaugeModel} (d : Depth N) (K : ℕ → Bool)
  [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def inside (d : Depth N) (r : ℕ) (f : Obs G N) :=
  ∀ U V, (∀ x, d.r x ≤ r → U x = V x) → f U = f V

def extended (K : ℕ → Bool) (r k : ℕ) := K k || decide (r ≤ k)

theorem tower {L : ℕ → Bool} (le : ∀ i, K i → L i)
    {g : Field G N → ℝ} (hg : Continuous g) (U : Field G N) :
    marginal d K (marginal d L g) U = marginal d K g U := by
  have e (V W : Field G N) : sew d L (sew d K U V) W =
      sew d K U (sew d L V W) := by
    funext x
    cases h : K (d.r x) with
    | true => simp [sew,h,le _ h]
    | false => simp [sew,h]
  let a := fun V => g (sew d K U V)
  have ca : Continuous a := hg.comp ((sew_cont d K).comp (continuous_const.prodMk continuous_id))
  have one := marginal_int d L ca (f := fun _ => 1) continuous_const (by intro _ _; rfl)
  simp only [mul_one,marginal,a] at one
  simp only [marginal,e]
  exact one

variable {r : ℕ} {f : Obs G N}

theorem near (hf : inside d r f) {U V : Field G N}
    (eq : ∀ x, d.r x ≤ r → K (d.r x) → U x = V x) (wall : K r) :
    project d (extended K r) ct β f U = project d (extended K r) ct β f V := by
  let L := extended K r
  let w := fun (X Y : Field G N) => weight β (sew d L X Y)
  have pos (X Y : Field G N) : 0 < w X Y := Real.exp_pos _
  have mp (X : Field G N) : 0 < marginal d L (weight β) X :=
    marginal_pos d L (weight_cont ct β) (fun _ => Real.exp_pos _) _
  have same (x : Site N) (hx : d.r x = r) : U x = V x := eq x hx.le (by rwa [hx])
  have sewEq (X Y : Field G N) (h : X = U ∨ X = V) :
      sew d L X Y = sew d (tailMask r) X (sew d K U Y) := by
    funext x
    by_cases t : r ≤ d.r x
    · simp [L,extended,sew,tailMask,t]
    cases k : K (d.r x) with
    | false => simp [L,extended,sew,tailMask,t,k]
    | true =>
      have a := eq x (by omega) k
      rcases h with rfl|rfl <;> simp [L,extended,sew,tailMask,t,k,a]
  have a (Y) := sewEq U Y (Or.inl rfl)
  have b (Y) := sewEq V Y (Or.inr rfl)
  let t := w U U / w V U
  have scale (Y : Field G N) : w U Y = t * w V Y := by
    unfold t
    rw [div_mul_eq_mul_div,eq_div_iff (pos V U).ne']
    unfold w weight
    rw [← Real.exp_add,← Real.exp_add,← mul_add,← mul_add]
    simp only [a,b]
    rw [additive d same,add_comm (action G (sew d (tailMask r) V _))]
  have center (Y : Field G N) : f (sew d L U Y) = f (sew d L V Y) := by
    apply hf
    intro x h
    rw [a,b]
    by_cases e : r ≤ d.r x
    · simp [sew,tailMask,e,same x (by omega)]
    simp [sew,tailMask,e]
  let p := fun X => ∫ Y, w X Y * f (sew d L X Y) ∂base G N
  have num : p U = t * p V := by simp only [p,scale,center,mul_assoc,integral_const_mul]
  have den : marginal d L (weight β) U = t * marginal d L (weight β) V := by
    change (∫ Y, w U Y ∂base G N) = t * ∫ Y, w V Y ∂base G N
    simp only [scale,integral_const_mul]
  change p U / marginal d L (weight β) U = p V / marginal d L (weight β) V
  rw [div_eq_div_iff (mp U).ne' (mp V).ne',num,den]
  ring

theorem trim (hf : inside d r f) (wall : K r) :
    project d K ct β f = project d (extended K r) ct β f := by
  let L := extended K r
  have le (k) (h : K k) : L k := by simp [L,extended,h]
  let g := fun V : Field G N => weight β V * f V
  let h := project d L ct β f
  ext U
  have e (V : Field G N) : marginal d L g (sew d K U V) =
      marginal d L (weight β) (sew d K U V) * h U := by
    have p := marginal_pos d L (weight_cont ct β) (fun _ => Real.exp_pos _) (sew d K U V)
    have q : h (sew d K U V) = h U :=
      near d K ct β hf (fun x _ hx => by simp [sew,hx]) wall
    rw [← q]
    exact (mul_div_cancel₀ _ p.ne').symm
  have p := marginal_pos d K (weight_cont ct β) (fun _ => Real.exp_pos _) U
  change marginal d K g U / marginal d K (weight β) U = h U
  rw [div_eq_iff p.ne',mul_comm (h U),← tower d K le (weight_cont ct β) U,
    ← tower d K le (g := g) ((weight_cont ct β).mul f.continuous) U]
  change (∫ V, marginal d L g (sew d K U V) ∂base G N) =
    (∫ V, marginal d L (weight β) (sew d K U V) ∂base G N) * h U
  simp only [e,integral_mul_const]

#print axioms tower
#print axioms near
#print axioms trim
end ObliqueWilson.Wave
