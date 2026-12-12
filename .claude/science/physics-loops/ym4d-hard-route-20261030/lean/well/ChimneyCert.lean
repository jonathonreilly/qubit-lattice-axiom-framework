import WellCert
import Mathlib.Tactic.Eval

/-! The twelve-link interior chimney, row 1783 §3.3. The signed words and the
two rational points are due to Gemini Neon. Row 1786 checked the printed data.
We use the quaternion chart and its exact Taylor identity from row 1763. -/
namespace ChimneyCert
open Filter
open scoped BigOperators Topology
open WellCert (Link Axis Vec Q Expr State axis slot readQ writeQ read_write
  write_read unitState point chartLinkAt stereo radius rho rho_den_pos radius_three
  dot_cast norm_mul norm_stereo ray linear form line_derivatives hess_symmetric
  positive_sound linkSum)

set_option maxRecDepth 100000
set_option maxHeartbeats 4000000

/-- The four corners in cyclic order, at heights 1, 2 and 3. The fourth
coordinate is fixed. A straight coarse edge has all transverse coordinates
divisible by 4, including at both of its endpoints. -/
def vertex (i : Fin 4) (z : Fin 3) : Fin 4 → ℤ :=
  ![(![1,2,2,1] : Fin 4 → ℤ) i, (![1,1,2,2] : Fin 4 → ℤ) i, (z.val : ℤ)+1, 2]

def onCoarsePath (x : Fin 4 → ℤ) := ∃ μ : Fin 4, ∀ j, j ≠ μ → x j % 4 = 0

theorem vertex_interior (i : Fin 4) (z : Fin 3) (j : Fin 4) :
    0 < vertex i z j ∧ vertex i z j < 4 := by
  fin_cases j <;> fin_cases i <;> fin_cases z <;> norm_num [vertex]

/-- Applies to each vertex of the chimney and to one lattice step from it. -/
theorem collar_off_coarse_path (i : Fin 4) (z : Fin 3) (x : Fin 4 → ℤ) (k : Fin 4)
    (h : ∀ j, j ≠ k → x j = vertex i z j) : ¬ onCoarsePath x := by
  rintro ⟨μ,hm⟩
  obtain ⟨j,hj,hμ⟩ : ∃ j : Fin 4, j ≠ k ∧ j ≠ μ := by
    by_contra! hnone
    have h0 := hnone 0
    have h1 := hnone 1
    have h2 := hnone 2
    simp only [Fin.ext_iff] at h0 h1 h2
    omega
  have hz := hm j hμ
  rw [h j hj] at hz
  obtain ⟨hlo,hhi⟩ := vertex_interior i z j
  omega

/-- Nine internal faces in the order of §3.1. Bottom edges have signs
+,+,+,−. All top edges are one. The middle links have indices 8 through 11. -/
def interaction [Add R] [Sub R] [Mul R] [Neg R] (u : Link → Q R) : R :=
  let bot (a m next : Link) := (((u a).mul (u m)).mul (u next).bar).w
  let top (b next m : Link) := (((u b).mul (u next).bar).mul (u m).bar).w
  bot 0 8 1 + bot 1 9 2 + bot 2 10 3 - bot 3 11 0
    + top 4 5 8 + top 5 6 9 + top 6 7 10 + top 7 4 11
    + ((((u 8).mul (u 9)).mul (u 10)).mul (u 11)).w

def block [Add R] [Sub R] [Mul R] [Neg R] (f u : Link → Q R) :=
  interaction u + linkSum fun l => (f l).dot (u l)

/-- Seeds multiplied by 128. This common multiplier cancels in unitOf. -/
def criticalSeed : Link → Q ℚ := ![
  ⟨128, 5, 3, 0⟩,
  ⟨120, -31, 30, 10⟩,
  ⟨121, -36, -21, 0⟩,
  ⟨120, 10, -42, -10⟩,
  ⟨128, 5, 3, 0⟩,
  ⟨109, 58, 12, -31⟩,
  ⟨91, -37, 64, -53⟩,
  ⟨67, -64, -72, -51⟩,
  ⟨115, -48, -6, 30⟩,
  ⟨99, -3, -75, -30⟩,
  ⟨99, 67, -35, -30⟩,
  ⟨57, -60, -77, -60⟩]
def critical (l : Link) := Q.unitOf (criticalSeed l)

def higherSeed : Link → Q ℚ := ![
  ⟨128, 5, 3, 0⟩,
  ⟨121, -29, -29, 7⟩,
  ⟨121, 36, 21, 0⟩,
  ⟨121, -40, -11, -7⟩,
  ⟨128, 5, 3, 0⟩,
  ⟨108, 59, 9, 34⟩,
  ⟨91, -35, 60, 58⟩,
  ⟨69, -58, -73, 54⟩,
  ⟨114, -51, -8, -26⟩,
  ⟨97, 41, 36, -63⟩,
  ⟨97, -52, -17, -63⟩,
  ⟨57, -64, -80, 51⟩]
def higher (l : Link) := Q.unitOf (higherSeed l)

def strength : Link → ℚ := ![1697/500, 217/125, 417/250, 217/125, 1887/500, 107/50, 419/200, 107/50, 1333/500, 2637/1000, 2637/1000, 1333/500]

/-- Polarize one slot of the multi-affine interaction. Subtracting the
zero-slot value removes all words which do not use that link. -/
def field (l : Link) : Q ℚ :=
  let v (e : Q ℚ) := interaction (Function.update critical l e)
  let z := v ⟨0,0,0,0⟩
  ⟨v Q.e0 - z, v Q.e1 - z, v Q.e2 - z, v Q.e3 - z⟩

def staple (l : Link) := ((critical l).scale (strength l)).sub (field l)

/-- Cached rational data, verified against the polarizations below. -/
def unitTable : Link → Q ℚ := ![
  ⟨8175/8209, 640/8209, 384/8209, 0⟩,
  ⟨12439/16361, -7440/16361, 7200/16361, 2400/16361⟩,
  ⟨6452/8189, -4356/8189, -2541/8189, 0⟩,
  ⟨3109/4091, 600/4091, -2520/4091, -600/4091⟩,
  ⟨8175/8209, 640/8209, 384/8209, 0⟩,
  ⟨34/75, 58/75, 4/25, -31/75⟩,
  ⟨1/2365, -962/2365, 1664/2365, -1378/2365⟩,
  ⟨-3696/8185, -4288/8185, -4824/8185, -3417/8185⟩,
  ⟨1997/3293, -2208/3293, -276/3293, 1380/3293⟩,
  ⟨1/5, -2/55, -10/11, -4/11⟩,
  ⟨3187/16415, 198/245, -198/469, -1188/3283⟩,
  ⟨-260/431, -180/431, -231/431, -180/431⟩]
def fieldTable : Link → Q ℚ := ![
  ⟨28086090111219546787/15596551239158461940, 2044219678440532/19495689048948077425, 698085312405498321/97478445244740387125, -183548691600/94996657565833⟩,
  ⟨90872483939429234/452723162955284125, 1986956507472312/995990958501625075, 163452631297243/39839638340065003, -343309447095358/199198191700325015⟩,
  ⟨361402075786105196/2474251123550850875, 11590714286108462/2474251123550850875, -51569939428716311/4948502247101701750, 17157979640/2417146048163⟩,
  ⟨23593069627791049/112857779715781625, -12338345331236/4514311188631265, -248976750613404/22571555943156325, -30174134363178/4514311188631265⟩,
  ⟨277871560513501/154642003124100, 16864071107827/1430438528897925, 3559498907232/2384064214829875, 183069073/34850494065⟩,
  ⟨2467560368609/263716367083125, 56998544412533/263716367083125, -30560145036/7991405063125, 285517126949/14254938761250⟩,
  ⟨-72738613/31126900200, -4878052117/56911123500, 41465920028/317753772875, 36142516801/3813045274500⟩,
  ⟨-9409668348257621/1124237950979807125, -109959515860244888/1124237950979807125, -208470728650737499/1124237950979807125, 22780112253347341/2248475901959614250⟩,
  ⟨-1348078525300099909/938709564620335441500, -7500143565188250986/2581451302705922464125, -1616255243807925022/2581451302705922464125, -366501515997782446/172096753513728164275⟩,
  ⟨1455176158636765519/69909853854140135000, -68354426074689182383/5138374258279299922500, 333366643236429301/41106994066234399380, 1371464426866215047/513837425827929992250⟩,
  ⟨4946836024359227190433/1402176836841511250905000, 128341149386086902641/10464006245085904857500, 138230478228305495559/20031097669164446441500, 428660187089145042527/70108841842075562545250⟩,
  ⟨16591584775169935129/14088702146428354784185, -140208696013868930689/10063358676020253417275, 4497299397487722948239/1408870214642835478418500, 295666158349943832112/70443510732141773920925⟩]
theorem unit_table_eq : critical = unitTable := by
  funext l
  fin_cases l <;> with_unfolding_all rfl

theorem field_table_eq : staple = fieldTable := by
  unfold staple field
  rw [unit_table_eq]
  funext l
  fin_cases l <;> with_unfolding_all rfl

def chartLink := chartLinkAt critical
def action : Expr := block (fun l => (staple l).map Expr.lit) chartLink

def cachedAction : Expr :=
  block (fun l => (fieldTable l).map Expr.lit) (chartLinkAt unitTable)

theorem action_eq : action = cachedAction := by
  unfold action cachedAction chartLink
  rw [field_table_eq,unit_table_eq]

noncomputable def physical (u : State) : ℝ :=
  block (fun l => (staple l).map (↑)) (fun l => readQ (u l))

noncomputable def chart (x : Vec) : State := fun l =>
  writeQ (((critical l).map (↑)).mul (stereo l x))

theorem chart_zero : chart 0 = point critical := by
  funext l
  norm_num [chart,stereo,rho,radius,Q.mul,point]

/-- Evaluation of the scalar circuit commutes with each operation in the
Hamilton words. This identifies its value with the original block action. -/
theorem value_chart (x : Vec) : action.value x = physical (chart x) := by
  have add (a b : Expr) : (a+b).value x = a.value x + b.value x := rfl
  have sub (a b : Expr) : (a-b).value x = a.value x - b.value x := by
    change a.value x + -b.value x = _
    rw [sub_eq_add_neg]
  have mul (a b : Expr) : (a*b).value x = a.value x * b.value x := rfl
  have neg (a : Expr) : (-a).value x = -a.value x := rfl
  have word (a b : Q Expr) : (a.mul b).map (Expr.value x) =
      (a.map (Expr.value x)).mul (b.map (Expr.value x)) := by
    simp only [Q.map,Q.mul,add,sub,mul]
  have con (a : Q Expr) : a.bar.map (Expr.value x) = (a.map (Expr.value x)).bar := by
    simp only [Q.map,Q.bar,neg]
  have prodScalar (a b : Q Expr) : (a.mul b).w.value x = ((a.map (Expr.value x)).mul (b.map (Expr.value x))).w :=
    congrArg Q.w (word a b)
  have dot (a b : Q Expr) : (a.dot b).value x = (a.map (Expr.value x)).dot (b.map (Expr.value x)) := by
    simp only [Q.dot,Q.map,add,mul]
  have link (l : Link) : (chartLink l).map (Expr.value x) = readQ (chart x l) := by
    unfold chartLink chartLinkAt chart
    rw [read_write,word]
    simp only [Q.map,Expr.value,stereo,sub,Rat.cast_ofNat,Rat.cast_one]
  unfold action physical block interaction linkSum
  simp only [add,sub,dot,prodScalar,word,con,link]
  rfl

theorem unit_points (l : Link) :
    (critical l).dot (critical l) = 1 ∧ (higher l).dot (higher l) = 1 := by
  fin_cases l <;> constructor <;> with_unfolding_all rfl

theorem admissible_points : unitState (point critical) ∧ unitState (point higher) := by
  constructor <;> intro l <;>
    simp only [point,read_write,dot_cast,(unit_points l).1,(unit_points l).2,Rat.cast_one]

theorem admissible_chart (x : Vec) : unitState (chart x) := by
  intro l
  simp [chart,read_write,norm_mul,dot_cast,(unit_points l).1,norm_stereo]

def relative (u : State) (l : Link) : Q ℝ :=
  ((critical l).map (↑)).bar.mul (readQ (u l))

def imag (a : Q ℝ) (k : Fin 3) : ℝ := ![a.x,a.y,a.z] k

noncomputable def inverseChart (u : State) : Vec := fun i =>
  let q := relative u (slot i)
  2 * imag q ⟨i.val % 3, Nat.mod_lt _ (by norm_num)⟩ / (1+q.w)

theorem inverse_axis (u : State) (l : Link) (k : Fin 3) :
    inverseChart u (axis l k) = 2 * imag (relative u l) k / (1+(relative u l).w) := by
  have hs : slot (axis l k) = l := by apply Fin.ext; simp [slot,axis]; omega
  have hk : (3*l.val+k.val)%3 = k.val := by omega
  simp only [inverseChart,hs]
  simp [axis,hk]

theorem relative_center (l : Link) : relative (point critical) l = ⟨1,0,0,0⟩ := by
  let p := (critical l).map ((↑) : ℚ → ℝ)
  have h : p.dot p = 1 := by simp [p,dot_cast,(unit_points l).1]
  change p.bar.mul (readQ (writeQ p)) = _
  rw [read_write]
  simp only [Q.mul,Q.bar,Q.dot] at *
  congr 1 <;> nlinarith

theorem inverse_center : inverseChart (point critical) = 0 := by
  funext i
  unfold inverseChart
  rw [relative_center]
  have hz (k : Fin 3) : imag ⟨1,0,0,0⟩ k = 0 := by fin_cases k <;> rfl
  simp [hz]

theorem relative_unit (u : State) (hu : unitState u) (l : Link) :
    (relative u l).dot (relative u l) = 1 := by
  have h := (admissible_points.1 l)
  unfold relative
  rw [norm_mul,hu l,mul_one]
  simpa [point,Q.bar,Q.dot,read_write] using h

theorem reconstruct (u : State) (hu : unitState u) (hden : ∀ l, 0 < 1+(relative u l).w) :
    chart (inverseChart u) = u := by
  funext l
  let q := relative u l
  have hq : q.dot q = 1 := relative_unit u hu l
  have hd : 1+q.w ≠ 0 := (hden l).ne'
  have hr : rho l (inverseChart u) = (1+q.w)/2 := by
    unfold rho
    rw [radius_three]
    simp only [inverse_axis]
    change (1 + ((2*q.x/(1+q.w))^2 + (2*q.y/(1+q.w))^2 + (2*q.z/(1+q.w))^2)/4)⁻¹ = _
    apply inv_eq_of_mul_eq_one_right
    field_simp [hd]
    simp only [Q.dot] at hq
    nlinarith only [hq]
  have hrec : stereo l (inverseChart u) = q := by
    unfold stereo
    rw [hr,inverse_axis,inverse_axis,inverse_axis]
    change Q.mk (2*((1+q.w)/2)-1) (((1+q.w)/2)*(2*q.x/(1+q.w)))
      (((1+q.w)/2)*(2*q.y/(1+q.w))) (((1+q.w)/2)*(2*q.z/(1+q.w))) = ⟨q.w,q.x,q.y,q.z⟩
    congr 1 <;> field_simp [hd]
    ring
  let p := (critical l).map ((↑) : ℚ → ℝ)
  have hp : p.dot p = 1 := by simp [p,dot_cast,(unit_points l).1]
  have hcancel (v : Q ℝ) : p.mul (p.bar.mul v) = v := by
    have aux : p.mul (p.bar.mul v) = v.scale (p.dot p) := by
      simp only [Q.mul,Q.dot,Q.bar,Q.scale,Q.map]
      congr 1 <;> ring
    rw [aux,hp]
    simp [Q.scale,Q.map]
  change writeQ (p.mul (stereo l (inverseChart u))) = _
  rw [hrec,show q = p.bar.mul (readQ (u l)) from rfl,hcancel,write_read]

theorem gradient_zero (i : Axis) : action.grad i = 0 := by
  rw [action_eq,← WellCert.Sparse.d_eq]
  fin_cases i <;> as_aux_lemma => with_unfolding_all rfl

theorem local_field_identity (l : Link) :
    (staple l).w + (field l).w = strength l * (critical l).w ∧
    (staple l).x + (field l).x = strength l * (critical l).x ∧
    (staple l).y + (field l).y = strength l * (critical l).y ∧
    (staple l).z + (field l).z = strength l * (critical l).z := by
  simp [staple,Q.scale,Q.sub,Q.map]

theorem strength_pos (l : Link) : 0 < strength l := by
  apply positive_sound
  fin_cases l <;> with_unfolding_all rfl

theorem staple_cap (l : Link) : (staple l).dot (staple l) <
    (if l.val < 8 then (325/100 : ℚ) else 1/1000) := by
  rw [field_table_eq,← sub_pos]
  apply positive_sound
  fin_cases l <;> with_unfolding_all rfl

/-- The eight frozen horizontal edges, in cyclic order. -/
def bottomEdge (i : Fin 4) : Q ℚ := if i = 3 then Q.e0.scale (-1) else Q.e0
def topEdge (_ : Fin 4) : Q ℚ := Q.e0

theorem bottom_holonomy :
    ((((bottomEdge 0).mul (bottomEdge 1)).mul (bottomEdge 2)).mul (bottomEdge 3)) =
      Q.e0.scale (-1) := by with_unfolding_all rfl

/-- Equation (3.1), including the frozen factors. A, B and M have offsets
0, 4 and 8 in the twelve-link vector. -/
noncomputable def wilsonFaces (u : Link → Q ℝ) : ℝ :=
  let a (i : Fin 4) := u ⟨i.val, by omega⟩
  let b (i : Fin 4) := u ⟨4 + i.val, by omega⟩
  let m (i : Fin 4) := u ⟨8 + i.val, by omega⟩
  let nxt (i : Fin 4) := i + 1
  let bot (i : Fin 4) := ((((a i).mul (m i)).mul (a (nxt i)).bar).mul
    ((bottomEdge i).map (↑)).bar).w
  let top (i : Fin 4) := ((((b i).mul ((topEdge i).map (↑))).mul
    (b (nxt i)).bar).mul (m i).bar).w
  bot 0 + bot 1 + bot 2 + bot 3 + top 0 + top 1 + top 2 + top 3 +
    ((((m 0).mul (m 1)).mul (m 2)).mul (m 3)).w

theorem physical_wilson (u : State) : physical u =
    wilsonFaces (fun l => readQ (u l)) +
      linkSum (fun l => ((staple l).map (↑)).dot (readQ (u l))) := by
  have one (q : Q ℝ) : q.mul ⟨1,0,0,0⟩ = q := by cases q; simp [Q.mul]
  have minus (q : Q ℝ) : (q.mul ⟨-1,0,0,0⟩).w = -q.w := by simp [Q.mul]
  unfold physical block
  congr 1
  unfold wilsonFaces interaction
  change _ = _ + _ + _ + _ + _ + _ + _ + _ + _
  have b0 : bottomEdge 0 = Q.e0 := rfl
  have b1 : bottomEdge 1 = Q.e0 := rfl
  have b2 : bottomEdge 2 = Q.e0 := rfl
  have b3 : bottomEdge 3 = Q.e0.scale (-1) := rfl
  have idCast : Q.e0.map ((↑) : ℚ → ℝ) = ⟨1,0,0,0⟩ := by norm_num [Q.e0,Q.map]
  have negCast : (Q.e0.scale (-1)).map ((↑) : ℚ → ℝ) = ⟨-1,0,0,0⟩ := by
    norm_num [Q.e0,Q.scale,Q.map]
  simp only [b0, b1, b2, b3, topEdge, idCast, negCast, Q.bar, neg_zero, one, minus,
    sub_eq_add_neg]
  rfl

/-- Exact comparison at the second printed point with the *same* staples. -/
theorem height_margin : (218 / 10000 : ℚ) <
    block staple higher - block staple critical := by
  rw [← sub_pos,field_table_eq,unit_table_eq]
  apply positive_sound
  with_unfolding_all rfl

theorem physical_point (v : Link → Q ℚ) :
    physical (point v) = (block staple v : ℚ) := by
  simp only [physical,point,read_write,block,interaction,linkSum,Q.dot,Q.mul,Q.bar,Q.map,
    Rat.cast_add,Rat.cast_mul,Rat.cast_sub,Rat.cast_neg]

theorem continuous_relative_scalar (l : Link) :
    Continuous (fun u : State => (relative u l).w) := by
  unfold relative readQ Q.mul
  fun_prop

theorem inverse_continuousAt : ContinuousAt inverseChart (point critical) := by
  apply continuousAt_pi.mpr
  intro i
  have hn (k : Fin 3) : Continuous (fun u : State => imag (relative u (slot i)) k) := by
    fin_cases k <;> unfold imag relative readQ Q.mul <;> dsimp <;> fun_prop
  let k : Fin 3 := ⟨i.val % 3, Nat.mod_lt _ (by norm_num)⟩
  change ContinuousAt (fun u => 2 * imag (relative u (slot i)) k / (1+(relative u (slot i)).w)) _
  apply ContinuousAt.div
  · exact continuousAt_const.mul (hn k).continuousAt
  · exact continuousAt_const.add (continuous_relative_scalar _).continuousAt
  · change 1 + (relative (point critical) (slot i)).w ≠ 0
    rw [relative_center]
    norm_num

theorem well_of_chart
    (hs : ∀ᶠ x : Vec in 𝓝 0, x ≠ 0 → action.value x < action.value 0) :
    ∀ᶠ u : State in 𝓝 (point critical), unitState u → u ≠ point critical →
      physical u < physical (point critical) := by
  have neighborhood : ∀ᶠ u : State in 𝓝 (point critical), ∀ l, 0 < 1+(relative u l).w := by
    apply eventually_all.mpr
    intro l
    apply continuousAt_const.eventually_lt
      (continuousAt_const.add (continuous_relative_scalar l).continuousAt)
    change 0 < 1 + (relative (point critical) l).w
    rw [relative_center]
    norm_num
  have ht := inverse_continuousAt.tendsto
  rw [inverse_center] at ht
  filter_upwards [neighborhood,ht hs] with u hden h hu hne
  have hc := reconstruct u hu hden
  have hx : inverseChart u ≠ 0 := by
    intro he
    rw [he,chart_zero] at hc
    exact hne hc.symm
  simpa only [value_chart,hc,chart_zero] using h hx



/-- Change just the orientation of M₀ in the first bottom face. The other
eight faces and all outer staples keep their original values. -/
def reversedAction : Expr :=
  let face (m : Q Expr) := (((chartLink 0).mul m).mul (chartLink 1).bar).w
  action + face (chartLink 8).bar - face (chartLink 8)

theorem reversed_gradient_support :
    (List.finRange 36).filter (fun i => !(reversedAction.grad i == 0)) =
      [0,1,2,3,4,5,24,25,26] := by
  simp only [reversedAction, action_eq, chartLink, unit_table_eq, ← WellCert.Sparse.d_eq]
  with_unfolding_all rfl

/-! Integer Bareiss certificates. A stage stores the previous pivot and the
active square. Entries outside the active size play no part in the proof. -/
namespace Bareiss

abbrev Table := List (List ℤ)
abbrev Stage := ℤ × Table

def cell (s : Stage) (i j : ℕ) : ℤ := (s.2.getD i []).getD j 0

def below : ℕ → (ℕ → Bool) → Bool
  | 0, _ => true
  | n+1, p => below n p && p n

theorem below_spec (p : ℕ → Bool) (n : ℕ) :
    below n p = true ↔ ∀ i < n, p i = true := by
  induction n with
  | zero => simp [below]
  | succ n ih =>
    rw [below, Bool.and_eq_true, ih]
    constructor
    · rintro ⟨h,hl⟩ i hi
      rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with hlt | rfl
      · exact h i hlt
      · exact hl
    · intro h
      exact ⟨fun i hi => h i (by omega), h n (by omega)⟩

def pos : ℤ → Bool
  | .ofNat (_+1) => true
  | _ => false

theorem pos_sound {z : ℤ} (h : pos z = true) : 0 < z := by
  unfold pos at h
  split at h <;> simp_all

/-- The evaluator proposes the next table. The checker below uses only
multiplication, subtraction, equality and signs. -/
def next (s : Stage) : Stage :=
  let p := cell s 0 0
  let row := (s.2.headD []).drop 1
  (p, s.2.tail.map fun r =>
    List.zipWith (fun a b => (p*a - r.headD 0*b) / s.1) (r.drop 1) row)

def valid (n : ℕ) (a b : Stage) : Bool :=
  pos a.1 && pos (cell a 0 0) && (b.1 == cell a 0 0) &&
    below n (fun i => (cell a (i+1) 0 == cell a 0 (i+1)) &&
      below n fun j => a.1 * cell b i j ==
        cell a 0 0 * cell a (i+1) (j+1) - cell a (i+1) 0 * cell a 0 (j+1))

/-- The sizes count down to zero. Each link in the chain checks the
previous-pivot denominator and the exact division at every active entry. -/
inductive Chain : ℕ → Stage → Prop
  | done (s) : Chain 0 s
  | step {n a b} (h : valid n a b = true) (tail : Chain n b) : Chain (n+1) a

noncomputable def quad (s : Stage) (x : Fin n → ℝ) : ℝ :=
  ∑ i : Fin n, ∑ j : Fin n, (cell s i j : ℝ) * x i * x j

theorem rank_one (u v : Fin n → ℝ) :
    (∑ i, u i*v i)^2 = ∑ i, ∑ j, (u i*u j)*v i*v j := by
  rw [sq, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem square_step {a b : Stage} (ok : valid n a b = true) (x : Fin (n+1) → ℝ) :
    (cell a 0 0 : ℝ) * quad a x =
      ((cell a 0 0 : ℝ)*x 0 + ∑ i : Fin n, (cell a 0 i.succ : ℝ)*x i.succ)^2
      + (a.1 : ℝ)*quad b (fun i => x i.succ) := by
  simp only [valid, Bool.and_eq_true, below_spec, beq_iff_eq] at ok
  let u (i : Fin n) : ℝ := cell a 0 i.succ
  let v (i : Fin n) := x i.succ
  let p : ℝ := cell a 0 0
  have sym (i : Fin n) : (cell a i.succ 0 : ℝ) = u i := by
    dsimp [u]
    exact_mod_cast (ok.2 i i.isLt).1
  have cross (i j : Fin n) : p * (cell a i.succ j.succ : ℝ) =
      (a.1 : ℝ) * (cell b i j : ℝ) + u i*u j := by
    have hc := (ok.2 i i.isLt).2 j j.isLt
    have hs := (ok.2 i i.isLt).1
    dsimp [p,u]
    exact_mod_cast (by rw [hc, hs]; ring :
      cell a 0 0 * cell a (i.val+1) (j.val+1) =
        a.1 * cell b i j + cell a 0 (i.val+1) * cell a 0 (j.val+1))
  let rest := ∑ i : Fin n, ∑ j : Fin n, (cell a i.succ j.succ : ℝ)*v i*v j
  let t := ∑ i, u i*v i
  have hr : p*rest = (a.1 : ℝ)*quad b v + t^2 := by
    unfold rest t quad
    rw [rank_one]
    simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    linear_combination v i * v j * cross i j
  have hx : quad a x = p*x 0*x 0 + 2*x 0*t + rest := by
    unfold quad
    rw [Fin.sum_univ_succ]
    simp only [Fin.sum_univ_succ, Fin.val_zero, Finset.sum_add_distrib, sym]
    have h1 : (∑ j : Fin n, (cell a 0 j.succ : ℝ)*x 0*x j.succ) = x 0*t := by
      dsimp [t]
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i _
      dsimp [u,v]
      ring
    rw [h1, ← Finset.sum_mul]
    change p*x 0*x 0 + x 0*t + (t*x 0 + rest) = _
    ring
  change p * quad a x = (p*x 0+t)^2 + (a.1 : ℝ)*quad b v
  rw [hx]
  linear_combination hr

theorem sound {n a} (chain : Chain n a) (x : Fin n → ℝ) (hx : x ≠ 0) :
    0 < quad a x := by
  induction chain with
  | done => exact False.elim (hx (funext fun i => i.elim0))
  | @step n a b ok _ ih =>
    have checks := ok
    simp only [valid, Bool.and_eq_true] at checks
    have hp : (0 : ℝ) < cell a 0 0 := by exact_mod_cast pos_sound checks.1.1.2
    have hd : (0 : ℝ) < a.1 := by exact_mod_cast pos_sound checks.1.1.1
    have hs := square_step ok x
    by_cases hv : (fun i : Fin n => x i.succ) = 0
    · have h0 : x 0 ≠ 0 := by
        intro h
        apply hx
        exact funext (Fin.cases h (fun i => congrFun hv i))
      have hz (i : Fin n) : x i.succ = 0 := congrFun hv i
      have qt : quad b (fun i => x i.succ) = 0 := by simp [quad, hz]
      rw [qt] at hs
      simp only [hz, mul_zero, Finset.sum_const_zero, add_zero] at hs
      have hpos := sq_pos_of_ne_zero (mul_ne_zero hp.ne' h0)
      exact (mul_pos_iff_of_pos_left hp).mp (hs.symm ▸ hpos)
    · have hpos := mul_pos hd (ih _ hv)
      have hfull : 0 < (cell a 0 0 : ℝ)*quad a x := by rw [hs]; positivity
      exact (mul_pos_iff_of_pos_left hp).mp hfull

end Bareiss

/-- Candidate entries for the denominator and the first integer table.
The compiled interpreter only writes data. The entry checks below tie the
integer table to the second derivative of the chart action. -/
def negativeEntries : List (List ℚ) := eval%
  List.ofFn fun i : Axis => List.ofFn fun j : Axis =>
    -(WellCert.Sparse.val (WellCert.Sparse.dd i j cachedAction))

def denominator : ℕ := eval%
  negativeEntries.foldl (fun d row => row.foldl (fun e q => e.lcm q.den) d) 1

def firstStage : Bareiss.Stage := eval%
  ((1 : ℤ), negativeEntries.map (List.map (fun q => q.num * (↑(denominator / q.den) : ℤ))))

theorem denominator_pos : 0 < denominator := by
  change 0 < (eval% denominator : ℕ)
  norm_num

/-- Check the signed rational value in the upper triangle. In the lower
triangle check that the integer table is exactly symmetric. -/
def entryCheck (i j : Axis) : Bool :=
  if j < i then Bareiss.cell firstStage i j == Bareiss.cell firstStage j i
  else
    let q := WellCert.Sparse.val (WellCert.Sparse.dd i j cachedAction)
    Bareiss.cell firstStage i j * (q.den : ℤ) == -(denominator : ℤ) * q.num

namespace Rows
macro "check_row " name:ident i:num : command =>
  `(theorem $name (j : Axis) : entryCheck $i j = true := by
      fin_cases j <;> as_aux_lemma => with_unfolding_all rfl)
check_row r00 0
check_row r01 1
check_row r02 2
check_row r03 3
check_row r04 4
check_row r05 5
check_row r06 6
check_row r07 7
check_row r08 8
check_row r09 9
check_row r10 10
check_row r11 11
check_row r12 12
check_row r13 13
check_row r14 14
check_row r15 15
check_row r16 16
check_row r17 17
check_row r18 18
check_row r19 19
check_row r20 20
check_row r21 21
check_row r22 22
check_row r23 23
check_row r24 24
check_row r25 25
check_row r26 26
check_row r27 27
check_row r28 28
check_row r29 29
check_row r30 30
check_row r31 31
check_row r32 32
check_row r33 33
check_row r34 34
check_row r35 35
end Rows

theorem checked_entries (i j : Axis) : entryCheck i j = true := by
  fin_cases i
  · exact Rows.r00 j
  · exact Rows.r01 j
  · exact Rows.r02 j
  · exact Rows.r03 j
  · exact Rows.r04 j
  · exact Rows.r05 j
  · exact Rows.r06 j
  · exact Rows.r07 j
  · exact Rows.r08 j
  · exact Rows.r09 j
  · exact Rows.r10 j
  · exact Rows.r11 j
  · exact Rows.r12 j
  · exact Rows.r13 j
  · exact Rows.r14 j
  · exact Rows.r15 j
  · exact Rows.r16 j
  · exact Rows.r17 j
  · exact Rows.r18 j
  · exact Rows.r19 j
  · exact Rows.r20 j
  · exact Rows.r21 j
  · exact Rows.r22 j
  · exact Rows.r23 j
  · exact Rows.r24 j
  · exact Rows.r25 j
  · exact Rows.r26 j
  · exact Rows.r27 j
  · exact Rows.r28 j
  · exact Rows.r29 j
  · exact Rows.r30 j
  · exact Rows.r31 j
  · exact Rows.r32 j
  · exact Rows.r33 j
  · exact Rows.r34 j
  · exact Rows.r35 j

theorem scaled_entry (i j : Axis) : (Bareiss.cell firstStage i j : ℚ) =
    (denominator : ℚ) * -action.hess i j := by
  have upper (k l : Axis) (h : k ≤ l) : (Bareiss.cell firstStage k l : ℚ) =
      (denominator : ℚ) * -action.hess k l := by
    let q := WellCert.Sparse.val (WellCert.Sparse.dd k l cachedAction)
    have hc : Bareiss.cell firstStage k l * (q.den : ℤ) = -(denominator : ℤ) * q.num := by
      simpa [entryCheck, not_lt_of_ge h, q] using checked_entries k l
    have eqn : (Bareiss.cell firstStage k l : ℚ) * (q.den : ℚ) =
        -(denominator : ℚ) * (q.num : ℚ) := by exact_mod_cast hc
    rw [action_eq, ← WellCert.Sparse.dd_eq]
    change _ = (denominator : ℚ) * -q
    rw [← q.num_div_den]
    have hd : (q.den : ℚ) ≠ 0 := by exact_mod_cast q.den_ne_zero
    field_simp [hd]
    linarith
  rcases le_or_gt i j with h | h
  · exact upper i j h
  · have hs : Bareiss.cell firstStage i j = Bareiss.cell firstStage j i := by
      simpa [entryCheck, h] using checked_entries i j
    rw [hs, hess_symmetric action i j]
    exact upper j i h.le

/- Store each proposed stage as integer literals. The separate conversion
proofs bound the kernel's working set. Each check covers the full active
square, including zero entries. -/
namespace Elimination
macro "bareiss_stage " t:ident " from " a:ident " size " n:num " check " ok:ident : command =>
  `(section
      def $t : Bareiss.Stage := eval% Bareiss.next $a
      theorem $ok : Bareiss.valid $n $a $t = true := by with_unfolding_all rfl
    end)
bareiss_stage s01 from firstStage size 35 check ok01
bareiss_stage s02 from s01 size 34 check ok02
bareiss_stage s03 from s02 size 33 check ok03
bareiss_stage s04 from s03 size 32 check ok04
bareiss_stage s05 from s04 size 31 check ok05
bareiss_stage s06 from s05 size 30 check ok06
bareiss_stage s07 from s06 size 29 check ok07
bareiss_stage s08 from s07 size 28 check ok08
bareiss_stage s09 from s08 size 27 check ok09
bareiss_stage s10 from s09 size 26 check ok10
bareiss_stage s11 from s10 size 25 check ok11
bareiss_stage s12 from s11 size 24 check ok12
bareiss_stage s13 from s12 size 23 check ok13
bareiss_stage s14 from s13 size 22 check ok14
bareiss_stage s15 from s14 size 21 check ok15
bareiss_stage s16 from s15 size 20 check ok16
bareiss_stage s17 from s16 size 19 check ok17
bareiss_stage s18 from s17 size 18 check ok18
bareiss_stage s19 from s18 size 17 check ok19
bareiss_stage s20 from s19 size 16 check ok20
bareiss_stage s21 from s20 size 15 check ok21
bareiss_stage s22 from s21 size 14 check ok22
bareiss_stage s23 from s22 size 13 check ok23
bareiss_stage s24 from s23 size 12 check ok24
bareiss_stage s25 from s24 size 11 check ok25
bareiss_stage s26 from s25 size 10 check ok26
bareiss_stage s27 from s26 size 9 check ok27
bareiss_stage s28 from s27 size 8 check ok28
bareiss_stage s29 from s28 size 7 check ok29
bareiss_stage s30 from s29 size 6 check ok30
bareiss_stage s31 from s30 size 5 check ok31
bareiss_stage s32 from s31 size 4 check ok32
bareiss_stage s33 from s32 size 3 check ok33
bareiss_stage s34 from s33 size 2 check ok34
bareiss_stage s35 from s34 size 1 check ok35
bareiss_stage s36 from s35 size 0 check ok36

theorem certificate : Bareiss.Chain 36 firstStage := by
  apply Bareiss.Chain.step ok01
  apply Bareiss.Chain.step ok02
  apply Bareiss.Chain.step ok03
  apply Bareiss.Chain.step ok04
  apply Bareiss.Chain.step ok05
  apply Bareiss.Chain.step ok06
  apply Bareiss.Chain.step ok07
  apply Bareiss.Chain.step ok08
  apply Bareiss.Chain.step ok09
  apply Bareiss.Chain.step ok10
  apply Bareiss.Chain.step ok11
  apply Bareiss.Chain.step ok12
  apply Bareiss.Chain.step ok13
  apply Bareiss.Chain.step ok14
  apply Bareiss.Chain.step ok15
  apply Bareiss.Chain.step ok16
  apply Bareiss.Chain.step ok17
  apply Bareiss.Chain.step ok18
  apply Bareiss.Chain.step ok19
  apply Bareiss.Chain.step ok20
  apply Bareiss.Chain.step ok21
  apply Bareiss.Chain.step ok22
  apply Bareiss.Chain.step ok23
  apply Bareiss.Chain.step ok24
  apply Bareiss.Chain.step ok25
  apply Bareiss.Chain.step ok26
  apply Bareiss.Chain.step ok27
  apply Bareiss.Chain.step ok28
  apply Bareiss.Chain.step ok29
  apply Bareiss.Chain.step ok30
  apply Bareiss.Chain.step ok31
  apply Bareiss.Chain.step ok32
  apply Bareiss.Chain.step ok33
  apply Bareiss.Chain.step ok34
  apply Bareiss.Chain.step ok35
  apply Bareiss.Chain.step ok36
  exact .done _

/-- Successive active squares before the pivot is removed. -/
def activeStages : List Bareiss.Stage := [
  firstStage, s01, s02, s03, s04, s05,
  s06, s07, s08, s09, s10, s11,
  s12, s13, s14, s15, s16, s17,
  s18, s19, s20, s21, s22, s23,
  s24, s25, s26, s27, s28, s29,
  s30, s31, s32, s33, s34, s35]

/-- Integer cross products bound the unscaled LDL pivot p / (d D).
All 36 exceed 0.0989. The 33rd is below 0.0990. -/
theorem pivot_bounds :
    (∀ s ∈ activeStages, 989 * s.1 * (denominator : ℤ) < 10000 * Bareiss.cell s 0 0) ∧
    1000 * Bareiss.cell s32 0 0 < 99 * s32.1 * (denominator : ℤ) := by
  let ok (s : Bareiss.Stage) :=
    Bareiss.pos (10000 * Bareiss.cell s 0 0 - 989 * s.1 * (denominator : ℤ))
  have hlo : activeStages.all ok = true := by with_unfolding_all rfl
  have hhi : Bareiss.pos (99 * s32.1 * (denominator : ℤ) - 1000 * Bareiss.cell s32 0 0) =
      true := by with_unfolding_all rfl
  constructor
  · intro s hs
    exact sub_pos.mp (Bareiss.pos_sound (List.all_eq_true.mp hlo s hs))
  · exact sub_pos.mp (Bareiss.pos_sound hhi)

end Elimination

theorem negative_hessian (v : Vec) (hv : v ≠ 0) :
    form (fun i j => (action.hess i j : ℝ)) v < 0 := by
  have entries (i j : Axis) : (Bareiss.cell firstStage i j : ℝ) =
      (denominator : ℝ) * -(action.hess i j : ℝ) := by
    exact_mod_cast scaled_entry i j
  have he : Bareiss.quad firstStage v =
      (denominator : ℝ) * -form (fun i j => (action.hess i j : ℝ)) v := by
    simp only [Bareiss.quad, form, entries, Finset.mul_sum, ← Finset.sum_neg_distrib,
      neg_mul, mul_neg, mul_assoc]
  have h := Bareiss.sound Elimination.certificate v hv
  rw [he] at h
  have hd : 0 < (denominator : ℝ) := by exact_mod_cast denominator_pos
  exact neg_pos.mp ((mul_pos_iff_of_pos_left hd).mp h)

/-- The remainder matrix is continuous in x. On the compact sphere of
directions, its strict sign at the center persists uniformly. -/
theorem strict_of_hessian (action : Expr) (gradient_zero : ∀ i, action.grad i = 0)
    (negative_hessian : ∀ v : Vec, v ≠ 0 → form (fun i j => (action.hess i j : ℝ)) v < 0) : ∀ᶠ x : Vec in 𝓝 0, x ≠ 0 → action.value x < action.value 0 := by
  have hc : Continuous (fun z : Vec × Vec => form (action.kernel z.1) z.2) := by
    unfold form
    apply continuous_finsetSum
    intro i _
    apply continuous_finsetSum
    intro j _
    exact (((action.continuous_kernel i j).comp continuous_fst).mul
      ((continuous_apply i).comp continuous_snd)).mul ((continuous_apply j).comp continuous_snd)
  have allDir : ∀ᶠ x : Vec in 𝓝 0, ∀ v ∈ Metric.sphere (0 : Vec) 1,
      form (action.kernel x) v < 0 := by
    apply (isCompact_sphere (0 : Vec) 1).eventually_forall_of_forall_eventually
    intro v hv
    apply hc.continuousAt.eventually_lt continuousAt_const
    have hv' : v ≠ 0 := by
      intro he
      simp [he] at hv
    simpa only [Expr.kernel_zero] using negative_hessian v hv'
  filter_upwards [allDir] with x h hx
  have hn := norm_pos_iff.mpr hx
  let v : Vec := ‖x‖⁻¹ • x
  have hv : v ∈ Metric.sphere (0 : Vec) 1 := by
    simp [v, norm_smul, hn.ne']
  have hscale : form (action.kernel x) v = (‖x‖⁻¹)^2 * form (action.kernel x) x := by
    simp only [v, form, Pi.smul_apply, smul_eq_mul, Finset.mul_sum, sq]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    ring
  specialize h v hv
  rw [hscale] at h
  have hneg := (neg_of_mul_neg_right h (sq_nonneg _))
  have ht := action.expansion x
  simp only [Expr.first, linear, gradient_zero, Rat.cast_zero, zero_mul,
    Finset.sum_const_zero, add_zero] at ht
  rw [Expr.value_zero]
  linarith

theorem chart_strict : ∀ᶠ x : Vec in 𝓝 0, x ≠ 0 → action.value x < action.value 0 :=
  strict_of_hessian action gradient_zero negative_hessian

/-- The strict local comparison is on the whole product of twelve real unit
quaternions. The rational competitor uses exactly the same exterior. -/
theorem CHIMNEY_WELL :
    unitState (point critical) ∧ unitState (point higher) ∧
    (∀ᶠ u : State in 𝓝 (point critical), unitState u → u ≠ point critical →
      physical u < physical (point critical)) ∧
    physical (point critical) + 218/10000 < physical (point higher) := by
  refine ⟨admissible_points.1,admissible_points.2,well_of_chart chart_strict,?_⟩
  rw [physical_point,physical_point]
  have hm : (218/10000 : ℝ) < (block staple higher : ℚ) - (block staple critical : ℚ) := by
    have h := (Rat.cast_lt (K := ℝ)).mpr height_margin
    simpa only [Rat.cast_div,Rat.cast_ofNat,Rat.cast_sub] using h
  linarith

/-- The matrix test controls the ordinary second derivative of the physical
action along every nonzero tangent direction in the right chart. -/
theorem physical_variations (v : Vec) (hv : v ≠ 0) :
    let F := fun t => physical (chart (ray v t))
    HasDerivAt F 0 0 ∧
    HasDerivAt (deriv F) (form (fun i j => (action.hess i j : ℝ)) v) 0 ∧
    deriv (deriv F) 0 < 0 := by
  change HasDerivAt (fun t => physical (chart (ray v t))) 0 0 ∧ _
  simp only [← value_chart]
  obtain ⟨d,hd,h0,hd'⟩ := line_derivatives action v
  have hz : d 0 = 0 := by simpa [Expr.first,linear,gradient_zero] using h0
  have he : deriv (fun t => action.value (ray v t)) = d := funext fun t => (hd t).deriv
  rw [he,hd'.deriv]
  exact ⟨by simpa only [hz] using hd 0,hd',negative_hessian v hv⟩

/-- The matrix is rational. Positive definiteness gives every leading minor
requested in the independent replay, including the full determinant. -/
def minusH : Matrix Axis Axis ℚ := fun i j => -action.hess i j

theorem rational_posDef :
    minusH.PosDef := by
  apply Matrix.PosDef.of_dotProduct_mulVec_pos
  · apply Matrix.IsHermitian.ext
    intro i j
    simp [minusH,hess_symmetric action j i]
  · intro x hx
    let v : Vec := fun i => (x i : ℝ)
    have hv : v ≠ 0 := by
      intro he
      apply hx
      funext i
      have h := congrFun he i
      change (x i : ℝ) = 0 at h
      exact_mod_cast h
    have he : ((star x ⬝ᵥ minusH.mulVec x : ℚ) : ℝ) = -form (fun i j => (action.hess i j : ℝ)) v := by
      simp only [Matrix.mulVec,dotProduct,Pi.star_apply,star_trivial,minusH,Finset.mul_sum,
        Rat.cast_sum,Rat.cast_mul,Rat.cast_neg,form,← Finset.sum_neg_distrib]
      apply Finset.sum_congr rfl
      intro i _
      apply Finset.sum_congr rfl
      intro j _
      dsimp [v]
      ring
    apply (Rat.cast_pos (K := ℝ)).mp
    rw [he]
    exact neg_pos.mpr (negative_hessian v hv)

theorem positive_leading_minors (n : ℕ) (hn : n ≤ 36) :
    0 < (minusH.submatrix (Fin.castLE hn) (Fin.castLE hn)).det := by
  let M := (Rat.castHom ℝ).mapMatrix minusH
  have hp : M.PosDef := by
    apply Matrix.PosDef.of_dotProduct_mulVec_pos
    · apply Matrix.IsHermitian.ext
      intro i j
      change star ((-action.hess j i : ℚ) : ℝ) = ((-action.hess i j : ℚ) : ℝ)
      rw [star_trivial,hess_symmetric]
    · intro v hv
      have he : star v ⬝ᵥ M.mulVec v = -form (fun i j => (action.hess i j : ℝ)) v := by
        simp only [Matrix.mulVec,dotProduct,Pi.star_apply,star_trivial,Finset.mul_sum,
          form,← Finset.sum_neg_distrib]
        apply Finset.sum_congr rfl
        intro i _
        apply Finset.sum_congr rfl
        intro j _
        change v i * (((-action.hess i j : ℚ) : ℝ) * v j) = _
        rw [Rat.cast_neg]
        ring
      rw [he]
      exact neg_pos.mpr (negative_hessian v hv)
  apply (Rat.cast_pos (K := ℝ)).mp
  change 0 < (Rat.castHom ℝ) _
  rw [RingHom.map_det]
  exact (hp.submatrix (Fin.castLE_injective hn)).det_pos


end ChimneyCert

#print axioms ChimneyCert.vertex_interior
#print axioms ChimneyCert.collar_off_coarse_path
#print axioms ChimneyCert.unit_table_eq
#print axioms ChimneyCert.field_table_eq
#print axioms ChimneyCert.action_eq
#print axioms ChimneyCert.chart_zero
#print axioms ChimneyCert.value_chart
#print axioms ChimneyCert.unit_points
#print axioms ChimneyCert.admissible_points
#print axioms ChimneyCert.admissible_chart
#print axioms ChimneyCert.inverse_axis
#print axioms ChimneyCert.relative_center
#print axioms ChimneyCert.inverse_center
#print axioms ChimneyCert.relative_unit
#print axioms ChimneyCert.reconstruct
#print axioms ChimneyCert.gradient_zero
#print axioms ChimneyCert.local_field_identity
#print axioms ChimneyCert.strength_pos
#print axioms ChimneyCert.staple_cap
#print axioms ChimneyCert.bottom_holonomy
#print axioms ChimneyCert.physical_wilson
#print axioms ChimneyCert.height_margin
#print axioms ChimneyCert.physical_point
#print axioms ChimneyCert.continuous_relative_scalar
#print axioms ChimneyCert.inverse_continuousAt
#print axioms ChimneyCert.well_of_chart
#print axioms ChimneyCert.reversed_gradient_support
#print axioms ChimneyCert.Bareiss.below_spec
#print axioms ChimneyCert.Bareiss.pos_sound
#print axioms ChimneyCert.Bareiss.rank_one
#print axioms ChimneyCert.Bareiss.square_step
#print axioms ChimneyCert.Bareiss.sound
#print axioms ChimneyCert.denominator_pos
#print axioms ChimneyCert.Rows.r00
#print axioms ChimneyCert.Rows.r01
#print axioms ChimneyCert.Rows.r02
#print axioms ChimneyCert.Rows.r03
#print axioms ChimneyCert.Rows.r04
#print axioms ChimneyCert.Rows.r05
#print axioms ChimneyCert.Rows.r06
#print axioms ChimneyCert.Rows.r07
#print axioms ChimneyCert.Rows.r08
#print axioms ChimneyCert.Rows.r09
#print axioms ChimneyCert.Rows.r10
#print axioms ChimneyCert.Rows.r11
#print axioms ChimneyCert.Rows.r12
#print axioms ChimneyCert.Rows.r13
#print axioms ChimneyCert.Rows.r14
#print axioms ChimneyCert.Rows.r15
#print axioms ChimneyCert.Rows.r16
#print axioms ChimneyCert.Rows.r17
#print axioms ChimneyCert.Rows.r18
#print axioms ChimneyCert.Rows.r19
#print axioms ChimneyCert.Rows.r20
#print axioms ChimneyCert.Rows.r21
#print axioms ChimneyCert.Rows.r22
#print axioms ChimneyCert.Rows.r23
#print axioms ChimneyCert.Rows.r24
#print axioms ChimneyCert.Rows.r25
#print axioms ChimneyCert.Rows.r26
#print axioms ChimneyCert.Rows.r27
#print axioms ChimneyCert.Rows.r28
#print axioms ChimneyCert.Rows.r29
#print axioms ChimneyCert.Rows.r30
#print axioms ChimneyCert.Rows.r31
#print axioms ChimneyCert.Rows.r32
#print axioms ChimneyCert.Rows.r33
#print axioms ChimneyCert.Rows.r34
#print axioms ChimneyCert.Rows.r35
#print axioms ChimneyCert.checked_entries
#print axioms ChimneyCert.scaled_entry
#print axioms ChimneyCert.Elimination.ok01
#print axioms ChimneyCert.Elimination.ok02
#print axioms ChimneyCert.Elimination.ok03
#print axioms ChimneyCert.Elimination.ok04
#print axioms ChimneyCert.Elimination.ok05
#print axioms ChimneyCert.Elimination.ok06
#print axioms ChimneyCert.Elimination.ok07
#print axioms ChimneyCert.Elimination.ok08
#print axioms ChimneyCert.Elimination.ok09
#print axioms ChimneyCert.Elimination.ok10
#print axioms ChimneyCert.Elimination.ok11
#print axioms ChimneyCert.Elimination.ok12
#print axioms ChimneyCert.Elimination.ok13
#print axioms ChimneyCert.Elimination.ok14
#print axioms ChimneyCert.Elimination.ok15
#print axioms ChimneyCert.Elimination.ok16
#print axioms ChimneyCert.Elimination.ok17
#print axioms ChimneyCert.Elimination.ok18
#print axioms ChimneyCert.Elimination.ok19
#print axioms ChimneyCert.Elimination.ok20
#print axioms ChimneyCert.Elimination.ok21
#print axioms ChimneyCert.Elimination.ok22
#print axioms ChimneyCert.Elimination.ok23
#print axioms ChimneyCert.Elimination.ok24
#print axioms ChimneyCert.Elimination.ok25
#print axioms ChimneyCert.Elimination.ok26
#print axioms ChimneyCert.Elimination.ok27
#print axioms ChimneyCert.Elimination.ok28
#print axioms ChimneyCert.Elimination.ok29
#print axioms ChimneyCert.Elimination.ok30
#print axioms ChimneyCert.Elimination.ok31
#print axioms ChimneyCert.Elimination.ok32
#print axioms ChimneyCert.Elimination.ok33
#print axioms ChimneyCert.Elimination.ok34
#print axioms ChimneyCert.Elimination.ok35
#print axioms ChimneyCert.Elimination.ok36
#print axioms ChimneyCert.Elimination.certificate
#print axioms ChimneyCert.Elimination.pivot_bounds
#print axioms ChimneyCert.negative_hessian
#print axioms ChimneyCert.strict_of_hessian
#print axioms ChimneyCert.chart_strict
#print axioms ChimneyCert.CHIMNEY_WELL
#print axioms ChimneyCert.physical_variations
#print axioms ChimneyCert.rational_posDef
#print axioms ChimneyCert.positive_leading_minors
