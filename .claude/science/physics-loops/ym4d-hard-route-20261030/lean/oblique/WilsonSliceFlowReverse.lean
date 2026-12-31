import WilsonSliceEdge

/-!
Reverse the next edge before applying the triangle inequality.
The backward amplitude changes by two steps.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Flow
open Fold Wave Transfer

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

theorem triangle {g h w b v e : ℝ} (hw : 0 < w) (hh : 0 < h) :
    |g-e| * w ≤ |g*w-b*h| + |h*v-w*e| + |b-v| * h := by
  rw [← abs_of_pos hw,← abs_mul,← abs_of_pos hh,← abs_mul]
  simp only [abs_of_pos hw,abs_of_pos hh]
  rw [show (g-e)*w = (g*w-b*h)+(h*v-w*e)+(b-v)*h by ring]
  exact (abs_add_le _ _).trans (add_le_add_left (abs_add_le _ _) _)

variable {T : PairKernel G N} (s : Sym T) (p : Strict T)
    {g h w b v e l m n : Obs G N} {r d : ℝ}
include s p

theorem reverse_edge (ph : Pos h) (pw : Pos w)
    (eh : act T h = e) (bw : act T w = b) :
    ip b |g-e| ≤ bracket T |tensor g w - tensor b h| +
      bracket T |tensor h v - tensor w e| + ip |b-v| e := by
  have a : tensor |g-e| w ≤ |tensor g w - tensor b h| +
      |tensor v h - tensor e w| + tensor |b-v| h := by
    rintro ⟨u,y⟩
    change |g u-e u| * w y ≤ |g u*w y-b u*h y| + |v u*h y-e u*w y| + |b u-v u| * h y
    rw [mul_comm (v u) (h y),mul_comm (e u) (w y)]
    exact triangle (pw y) (ph y)
  have t := mono T (fun x => (p x).le) a
  have z : bracket T |tensor h v - tensor w e| = bracket T |tensor v h - tensor e w| := by
    rw [transpose T s]
    apply integral_congr_ae
    filter_upwards with u
    change |h u.2*v u.1-w u.2*e u.1| * T u = |v u.1*h u.2-e u.1*w u.2| * T u
    rw [mul_comm (h u.2),mul_comm (w u.2)]
  rw [map_add,map_add,tensor_pair,tensor_pair T |b-v|,eh,bw,symmetry _ |g-e| b,← z] at t
  exact t

theorem two_edges (pg : Pos g) (ph : Pos h) (pe : Pos e)
    (pv : Pos v) (pw : Pos w) (pb : Pos b)
    (hg : act T g = h) (eh : act T h = e) (wv : act T v = w) (bw : act T w = b)
    (lg : LogRow r g b l) (mh : LogRow r h w m) (ne : LogRow r e v n) (hd : 0 ≤ d) :
    d * ip b |g-e| ≤ d^2/2*(ip b g + ip b e) +
      2*(ip b (g*l) - ip v (e*n)) + 4*(ip b e - ip b g) + d * ip |b-v| e := by
  have a := edge s p pg ph pw pb hg bw lg mh d
  have c := edge s p ph pe pv pw eh wv mh ne d
  have t := reverse_edge s p (g:=g) (v:=v) ph pw eh bw
  have u : ip h w = ip b g := by rw [← hg,← bw,symmetry,adj T s,symmetry]
  rw [adj T s h b,eh,symmetry _ g b] at a
  rw [bw,u,symmetry _ e b] at c
  linarith only [a,c,mul_le_mul_of_nonneg_left t hd]

#print axioms triangle
#print axioms reverse_edge
#print axioms two_edges
end ObliqueWilson.Time.Flow
