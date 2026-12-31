import WilsonSliceFlow

/-! One edge of the entropy comparison for a positive symmetric kernel. -/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Flow
open Fold Wave Transfer

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

theorem abs_bound {p q : ℝ} (hp : 0 < p) (hq : 0 < q) (d : ℝ) :
    d * |p-q| ≤ d^2/4*(p+q) + 2*(p * (Real.log p - Real.log q) - p + q) := by
  rcases le_total q p with h|h
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    simpa using Information.local_bound hp hq (le_refl |(1:ℝ)|) d
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    simpa [neg_sub,sub_eq_add_neg,add_comm] using Information.local_bound hp hq (le_refl |(-1:ℝ)|) d

def LogRow (r : ℝ) (g b l : Obs G N) :=
  ∀ u, l u = Real.log (g u) - Real.log r - Real.log (b u)

variable {T : PairKernel G N} (s : Sym T) (p : Strict T)
    {g h w b l m : Obs G N} {r : ℝ}

include s p in
theorem edge (pg : Pos g) (ph : Pos h) (pw : Pos w) (pb : Pos b)
    (hg : act T g = h) (bw : act T w = b)
    (lg : LogRow r g b l) (mh : LogRow r h w m) (d : ℝ) :
    d * bracket T |tensor g w - tensor b h| ≤
      d^2/4*(ip g b + ip h (act T b)) + 2*(ip b (g*l) - ip w (h*m) -
        ip g b + ip h (act T b)) := by
  have a : d • |tensor g w - tensor b h| ≤
      (d^2/4) • (tensor g w + tensor b h) +
      (2:ℝ) • (tensor (g*l) w - tensor g (w*m) - tensor g w + tensor b h) := by
    rintro ⟨u,v⟩
    have e := abs_bound (mul_pos (pg u) (pw v)) (mul_pos (pb u) (ph v)) d
    rw [Real.log_mul (pg u).ne' (pw v).ne',Real.log_mul (pb u).ne' (ph v).ne'] at e
    change d * |g u*w v - b u*h v| ≤ d^2/4*(g u*w v+b u*h v) +
      2*(g u*l u*w v-g u*(w v*m v)-g u*w v+b u*h v)
    rw [lg u,mh v]
    linarith only [e]
  have t := mono T (fun x => (p x).le) a
  simp only [map_smul,map_add,map_sub,smul_eq_mul,tensor_pair T g w,
    tensor_pair T (g*l) w,tensor_flip T s b h,tensor_flip T s g,hg,bw] at t
  have u : ip (w*m) h = ip w (h*m) := by
    apply integral_congr_ae
    filter_upwards with v
    change h v * (w v * m v) = h v*m v*w v
    ring
  rw [u,symmetry _ (g*l) b] at t
  exact t

#print axioms abs_bound
#print axioms edge
end ObliqueWilson.Time.Flow
