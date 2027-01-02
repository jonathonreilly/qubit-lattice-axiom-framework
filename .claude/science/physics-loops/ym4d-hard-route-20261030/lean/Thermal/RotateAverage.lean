import Thermal.RotateProbe

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {I : Type} [DecidableEq I] {p n d : ℕ}

theorem rotate_scalar {F : (I → SU2) → ℝ} {v r : ℝ}
    (hd : RotateDegree d F) (hl : RotateLinear F)
    {s : Finset I} (hs : s.card ≤ n) (hf : RotateReads s F) (hw : ∃ x, F x ≤ 0)
    (hv : 0 < v) (h : ∀ x, RotateNear p d x → (F x - v)^2 ≤ r*v) :
    v ≤ 9*(rotatePrice n p ^ d)^2 * r := by
  have hid (j : ℕ) : RotateNear p j (1 : I → SU2) := by
    induction j with
    | zero => exact .start
    | succ j ih => exact .stay ih
  let M := Real.sqrt (r*v)
  have hm : 0 ≤ M := Real.sqrt_nonneg _
  have hm' : M^2 = r*v := Real.sq_sqrt ((sq_nonneg _).trans (h 1 (hid d)))
  have hh (x) (hx : RotateNear p d x) : |F x - v| ≤ M :=
    Real.le_sqrt_of_sq_le (by rw [sq_abs]; exact h x hx)
  have h₁ := hh 1 (hid d)
  obtain ⟨u,hu⟩ := hw
  have he := rotate_spread hd hl hf (show 0 ≤ 2*M by positivity) (p := p)
    (fun x hx => (abs_sub_le _ v _).trans (by rw [abs_sub_comm v]; linarith only [hh x hx,h₁])) u
  have ht : rotatePrice s.card p ^ d ≤ rotatePrice n p ^ d := by
    apply pow_le_pow_left₀ (zero_le_one.trans (rotate_price ..))
    unfold rotatePrice
    gcongr
  have hb : 1 ≤ rotatePrice n p ^ d := one_le_pow₀ (rotate_price ..)
  have ha : v ≤ 3 * rotatePrice n p ^ d * M := by
    linarith only [hu,(abs_le.mp h₁).1,(abs_le.mp he).1,
      mul_le_mul_of_nonneg_right ht hm,mul_le_mul_of_nonneg_right hb hm]
  have hsq := pow_le_pow_left₀ hv.le ha 2
  rw [mul_pow,hm',mul_pow] at hsq
  apply le_of_mul_le_mul_right _ hv
  linarith only [hsq]

variable {V : ℕ} {β : ℝ} {g T H : C(ChannelSpace V,ℝ)}
  {b : ZMod V} {k : ℕ}

theorem rotate_averaged (hv : 2 ≤ V) (hb : 0 ≤ β)
    (hh : ChannelMajorant (channelInside (channelRadius b) (k+1)) β g H)
    (hp : 24*β*d ≤ 2^p) (ht : RotateProbe n d β g T)
    (hg : 0 < channelForm (channelLaw β V) g g) :
    let B := channelForm (channelLaw β V)
    B g g ≤ 9*(rotatePrice n p ^ d)^2 *
      (2*Real.exp 4*B (g-T) (g-T) + 2*Real.exp 1*(∫ z, H z ∂channelLaw β V)) := by
  rcases ht with ⟨hd,hl,⟨s,hs,hf⟩,hw⟩ | ⟨rfl,hb'⟩
  · exact rotate_scalar hd hl hs hf hw hg (fun _ hx => rotate_pair_local hv hb hh hp T hx)
  exact rotate_balance hb' hg (fun _ hx => rotate_pair_local hv hb hh hp T hx)

#print axioms rotate_scalar
#print axioms rotate_averaged
end
end GapChain.Thermal
