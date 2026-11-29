# Repo search

Row 1837, checkout `01c726978`. Research text. The [lead’s November 8 search](prior/repo-search-2026-11-08.md) covered main and PRs 10114, 10133, 10134 and 10141. The target-specific prior card is absent. On PR 10114, `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–149 uses the fundamental multiplier to bound one centered loop correlation. The PR 10133 copy of that source has the same Git blob. PR 10114’s `HRP_LOG.md` 124–133 treats split-link reflection. On main at `8b11ae2bb`, `research/mass-gap/library/gap-phys-seed.md` 409–420 asks for a difference of two finite-volume free energies. These are different observables. The [registry](open-registry.md) assigns TWO-PER, VIR-DOWN and ANISO-TAIL to thermal or transport estimates. Row 1838 owns comparison with measured transitions and external mean-field models.

**CITED.** [Row 1833, equation (P)](gap-band-tool-astra62.md#a-physical-cell-with-a-quarter-of-the-central-face) supplies the open cap. [Row 1836, §7](gap-band-tool-astra62-check-opus.md) supplies four floating root locations and the change of signs under incidence sharing. The earlier two-patch kernel in row 1833 has no central face. The central-face shares and the sign benchmarks in this task select (P).

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the SU(2) Wilson one-bond coefficients at [outline GL3, lines 2197–2231](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2197-L2231). Their [CA-I 4.19, lines 56419–56460](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L56419-L56460) concerns first passage of an RG sequence subject to its hypotheses. The outline and CA indices supplied these source ranges. Neither cited result gives the cap threshold.

## Thresholds

**PROVED.** Divide each pair of endpoints by 100 to get the enclosure for $b_*$. Both inequalities in each enclosure are strict. The K7 slices use $d=4$, as in (P). The central power applies to the whole mixed action.

| Theory | $m$ | Matched $s=1/4$, $100b_*$ | Own $s$ | Own $100b_*$ |
|---|---:|---:|---:|---:|
| 4D SU(2) Wilson | 3 | $(214,215)$ | $1/4$ | $(214,215)$ |
| 5D SU(2) Wilson | 5 | $(195,196)$ | $1/6$ | $(217,218)$ |
| 3D SU(2) Wilson | 1 | $(252,253)$ | $1/2$ | $(149,150)$ |
| 4D compact U(1) Wilson | 3 | $(156,157)$ | $1/4$ | $(156,157)$ |
| 3D compact U(1) Wilson | 1 | $(211,212)$ | $1/2$ | $(147,148)$ |
| 5D compact U(1) Wilson | 5 | $(136,137)$ | $1/6$ | $(144,145)$ |
| 4D K7, $c=0$ | 3 | $(214,215)$ | $1/4$ | $(214,215)$ |
| 4D K7, $c=1/2$ | 3 | $(171,172)$ | $1/4$ | $(171,172)$ |
| 4D K7, $c=9/10$ | 3 | $(140,141)$ | $1/4$ | $(140,141)$ |

The [integer certificate](#certificate-for-the-endpoint-signs) proves opposite signs at all 24 endpoints.

**PROVED.** For the four matched Wilson tests in row 1836, the reported sign pattern holds precisely between the 5D SU(2) threshold and the 3D U(1) threshold, with both endpoints excluded for strict signs. The whole interval $[1.96,2.11]$ lies inside it. With geometric sharing the 5D SU(2) threshold exceeds $2.17$ and the 4D SU(2) threshold is below $2.15$. No common $b$ gives a 5D rejection and a 4D pass. For the mixed action there is another useful distinction. [Row 1834](gap-band-tool-neon.md) locates the change of the antipodal plaquette well at $b=8c/3$ from the derivative of the one-face action. On the two positive-$c$ slices these couplings are $4/3$ and $12/5$. Both lie outside the respective cap enclosures.

## The exact threshold

**PROVED by hand using the cited cap identity.** Write $d$ for space-time dimension, $m=2(d-2)-1$, $s$ for the central-face share, and $c=\beta_A$. Set $\alpha=4c/3$ and $w=\exp(bx+\alpha x^2)$. The omitted constant cancels from all ratios. Here $x=\tfrac12\operatorname{tr}g$ for SU(2) and $x=\cos\theta$ for U(1). Use Haar probability throughout. Set $f=w/\int w$, $p=w^s/\int w^s$, $k=f^{*5}$ (five convolutions), and $K=p\,k^m$ (ordinary products). The cap has free interior links and fixed end frames. Its row sum is $a=\int K$ and its trace is $K(1)$. Define
$$
 F(b)=K(1)-2a,\qquad 1-Q_m=-F(b)/a.
$$
Thus a pass has $F<0$. The threshold is the root on $b\ge0$.

Use real normalized characters $h_j=\chi_j/(j+1)$ on SU(2), labelled by highest weight $j\ge0$. On the circle use $h_j=\cos(j\theta)$ for $j\ge0$. In both cases $h_0=1$ and $h_1=x$. Put $D_j=(j+1)^2$ on SU(2). On the circle $D_0=1$, $D_j=2$ for $j>0$, counting both charges. Define $r_j=\int f h_j$ and $u_j=\int p h_j$. Then $k=\sum_j D_j r_j^5 h_j$ and $p=\sum_j D_j u_j h_j$. Positivity follows by expanding the exponential in powers of $x$ and multiplying characters. All resulting series converge absolutely even at the identity, since the exponential series does there. The exact threshold equation is
$$
 \sum_{(i,j_1,\ldots,j_m)\ne\mathbf0}
 D_i u_i\prod_{\ell=1}^m D_{j_\ell}r_{j_\ell}^5
 \left(1-2\int h_i\prod_{\ell=1}^m h_{j_\ell}\right)=1. \tag{1}
$$
This form exposes the sign of each term. In SU(2) a product of normalized characters is a convex combination of normalized characters by the tensor-product dimension formula. Select any nonzero label $j$ in a tuple. The Haar integral against the other factors is at most $1/(j+1)^2$ by orthogonality. On U(1) the integral is the probability that a signed sum of the labels is zero, with independent fair signs. Fix every sign except one attached to a nonzero label. At most one choice for that sign gives zero. Hence the bracket is nonnegative in both groups. The all-zero tuple contributes $-1$ to $F$.

### Why the root is unique

**PROVED by hand.** Every $r_j$ increases weakly with $b$ at fixed $\alpha\ge0$. The same holds for $u_j$ with parameters $(sb,s\alpha)$. Let $M_k=\int x^{2k}$, and let $L_j(n)=\int x^n h_j$. For $e=0,1$ and $k\ge0$,
$$
 \frac{L_{2h+e}(2k+e)}{L_e(2k+e)}
 =\prod_{i=0}^{h-1}\frac{k-i}{k+e+1+\sigma+i},\qquad
 L_e(2k+e)=M_{k+e}.
$$
The ratio is zero for $k<h$. Here $\sigma=1$ on SU(2) and $0$ on U(1). Indeed, expanding $(2\cos\theta)^n$ gives the binomial coefficient $\binom{n}{(n-j)/2}$ on the circle. For SU(2), multiply by the Haar factor and character, using $2\sin\theta\sin((j+1)\theta)=\cos(j\theta)-\cos((j+2)\theta)$. This subtracts the next binomial coefficient and divides by $j+1$ for $h_j$. Opposite parities integrate to zero. The displayed ratio increases weakly with $k$.

For $b>0$, expand both exponentials. The quotient $\int w h_{2h+e}/\int w h_e$ is the mean of this ratio at $k=t+v$, with positive weights proportional to
$$
 \frac{b^{2t+e}\alpha^v}{(2t+e)!\,v!}\,M_{t+v+e}.
$$
Passing from $t$ to $t+1$ tilts the conditional law of $v$ by $M_{t+v+e+1}/M_{t+v+e}$. This factor increases with $v$ by Cauchy–Schwarz on successive moments. A positive increasing tilt increases the mean of an increasing function, by the covariance formula with two independent copies. Hence the conditional mean of the ratio at $t+v$ increases with $t$ (the argument also shifts by one). Increasing $b$ tilts the marginal law of $t$ by an increasing geometric sequence. A second application gives the claim for the quotient. For odd labels multiply this quotient by $r_1=\int wx/\int w$, whose derivative is the strictly positive variance of $x$. The even labels have denominator $\int w$. Continuity at $b=0$ gives the endpoint in both cases.

For pure Wilson one can also read (1) in Bessel functions. On SU(2), GL3 divided by its constant coefficient gives $r_j=I_{j+1}(b)/I_1(b)$. On U(1), writing $z=e^{i\theta}$ and expanding $e^{bz/2}e^{b/(2z)}$ gives $r_j=I_j(b)/I_0(b)$. Use $sb$ for $u_j$ and continuous limits at zero. For the mixed weight use the moments $L_j$ above. The unnormalized moment is $\sum_{q,v\ge0}b^q\alpha^v L_j(q+2v)/(q!\,v!)$, and its $j=0$ value is the normalizer.

Every summand in (1) therefore increases weakly. The term with $i=1$ and all cap labels zero is $D_1u_1$, strictly increasing since $s>0$. Thus $F$ is strictly increasing. Continuity follows by integrating the bounded continuous weights on every compact parameter interval. Opposite signs at two endpoints now prove existence and uniqueness on the entire half-line. This argument requires no monotonicity assumption on a quotient of traces.

## How the normalization enters

**PROVED.** Fix the temporal face of the cell. A three-cube containing it uses one of the other $d-2$ axes and extends to one of its two sides. Thus $2(d-2)$ cubes meet this face. Equal division of its action among these incidences gives $s=1/[2(d-2)]=1/(m+1)$. Reserving one incident spatial page changes the number of caps retained in this experiment to $m$. It does not change the number of cubes incident on the original face. The matched experiment fixes $s=1/4$ and varies $m$. Adding a cap at fixed $s$ preserves all old tuples in (1) with the added label zero and adds positive terms for $b>0$. Therefore the matched threshold decreases strictly with the number of caps. Changing to the own share also changes the strength of the central factor. Row 1833 counts the uses of the other faces separately. Keeping them at full strength defines an isolated cell, even with its own central share.

**ARGUED.** Use the incidence share to compare the same geometric allocation rule across lattices. Use the matched share to isolate the change in the cap count at fixed central weight. At the threshold, exactly half of the normalized character weight of $K/K(1)$ lies in its trivial component. Equivalently the excited trace equals the constant-mode eigenvalue. The constant function survives on both sides.

**PROVED.** The eigenvalues of convolution by $K$ are nonnegative by its character expansion. At the threshold their nonconstant sum, with multiplicities, equals $a$. Each nonconstant eigenvalue occurs at least four times on SU(2), and at least twice on U(1) because opposite charges have the same eigenvalue. Thus even the largest is at most $a/4$ or $a/2$, respectively, at the crossing. Each mode still contracts in units of $a$. The bound lost at the threshold sums every nonconstant mode on an unprojected link.

**GUESSED if used for bulk physics.** Identifying this one-link crossing with a phase boundary or a loss of stability of a self-consistent infinite-tree solution would require another equation. The finite fan has no incoming message to solve for. Row 1833’s comparison with the open law reached after lattice integration remains open.

## Certificate for the endpoint signs

**PROVED by hand for the reduction and by the Lean kernel for the integer inequalities.** The input is $b=B/100$, $c=C/10$ and $s=1/n$. The two endpoint tests suffice by (1). The following bounds explain every rounding in the checker.

1. Replace each exponential by $T(V)=\sum_{j=0}^{20}V^j/j!$, where $V=bx+\alpha x^2$ on a cap face and $V=(bx+\alpha x^2)/n$ on the center. All endpoints have $|V|\le b+\alpha=(3B+40C)/300\le3$. Taylor's theorem gives $|T(V)e^{-V}-1|\le e^6 3^{21}/21!<10^{-6}$, using $e<3$. In particular the polynomial weight is positive. The diagonal and row integral each integrate a product of $5m+1\le26$ positive face weights, with the boundary fixed or integrated as appropriate. For the ratio diagonal/row the error factor in either direction is at most $[(1+10^{-6})/(1-10^{-6})]^{26}<10001/10000$. The checker proves the two integer inequalities for these bounds. Each group of identical faces may be rescaled by a common positive scalar since that scalar cancels in the ratio.

2. Write $z=e^{i\theta}$, $x=(z+z^{-1})/2$. The Laurent numerator of $V$ over $600n$ has coefficients $40C$ at zero, $3B$ at each of $\pm1$ and $20C$ at each of $\pm2$ ($n=1$ on the cap). These are nonnegative. Horner's rule, with divisors $20,19,\ldots,1$, computes $T(V)$ exactly through degree 40 in $z$. The checker stores the nonnegative half of a symmetric Laurent polynomial as integers with one common positive denominator omitted. For the full cap-face polynomial $W$, let $W_j$ denote this numerator at frequency $j$. Its unscaled character moment $t_j$ is $W_j$ on U(1) and $(W_j-W_{j+2})/(j+1)$ on SU(2), by the Haar formula above. These moments are nonnegative since each power of $x$ has a nonnegative character expansion. Dividing by $t_0$ cancels the omitted denominator.

3. Set $S=10^{12}$ and $\ell_j=\lfloor S(t_j/t_0)^5\rfloor$. The scaled exact polynomial cap has coefficients $D_j S(t_j/t_0)^5$ in the $h_j$ basis. Keep $L=\sum_{j=0}^8 D_j\ell_j h_j$. The checker verifies $\ell_9=\cdots=\ell_{40}=0$ at each endpoint. All moments above 40 vanish. The omitted kernel has nonnegative character coefficients and value at the identity at most $E=\sum_{j=0}^{40}D_j$. Let $v=L(1)$ and let $P$ be the central polynomial numerator. Compute
$$
 D=P(1)v^m,\qquad A=\int P L^m,\qquad H=P(1)\big[(v+E)^m-v^m\big].
$$
Restoring the omitted terms adds at most $H$ to the diagonal and between zero and $H$ to the row. In fact the difference has nonnegative character coefficients by the product rule, and its constant coefficient is at most its value at the identity. In Laurent form $\int P L^m$ is its product coefficient at zero on U(1). On SU(2) subtract the product coefficient at two. This is integration against $1-\cos(2\theta)$ with uniform class angle on $[0,\pi]$.

4. Write $\rho=K(1)/a$ for the original exponential weights. The preceding steps give
$$
 \frac{10000}{10001}\frac{D}{A+H}\ \le\ \rho\ \le\
 \frac{10001}{10000}\frac{D+H}{A}.
$$
Here $A>0$ because the central and retained cap polynomials each have a positive constant character coefficient. At each lower endpoint the checker proves $10001(D+H)<20000A$. At each upper endpoint it proves $10000D>20002(A+H)$. These are strict signs for the original test.

**Verification.** All twelve pairs passed under Lean 4.33.1, commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`, with `decide +kernel`. A combined run hit its memory limit. The saved replay passed with each pair in a fresh process under a 1400 MB Lean limit. The tail theorem prints no axioms. Each bracket theorem prints only `propext`. The trusted computation is Lean kernel reduction of naturals. The Haar identities, tail comparison and monotonicity above are written proofs. A separate `python3 -I` calculation with `fractions.Fraction` expanded the ordinary powers of $x$, used the binomial moments $L_j$, and multiplied normalized characters by their fusion rules. It confirmed the same 24 strict signs. Its output supplies no premise to Lean.

<details>
<summary>Exact Lean certificate and replay</summary>

The first block contains the common definitions followed by the twelve cases. The second block runs each case with the common definitions, keeping peak memory bounded. Pass this Markdown file as its argument and set `LEAN` to the Lean 4.33.1 executable if needed.


```lean
import Init

namespace CapCell

set_option maxRecDepth 100000
set_option maxHeartbeats 0
abbrev Poly := List Nat

def coeff (p : Poly) (i : Nat) := p[i]?.getD 0
def dist (i j : Nat) := (i-j) + (j-i)
def build (deg : Nat) (f : Nat → Nat) := (List.range (deg+1)).map f
def ident (p : Poly) := coeff p 0 + 2 * p.tail.sum

-- Integer Laurent coefficients, with the common denominator omitted.
def face (B C n : Nat) : Poly := Id.run do
  let mut p : Poly := [1]
  let mut den := 1
  for t in List.range 20 do
    den := den * (20-t) * 600*n
    let prev := p
    p := build (2*(t+1)) fun i =>
      (if i == 0 then den else 0) + 40*C*coeff prev i +
      3*B*(coeff prev (dist i 1) + coeff prev (i+1)) +
      20*C*(coeff prev (dist i 2) + coeff prev (i+2))
  return p

def multNum (su : Bool) (p : Poly) (j : Nat) :=
  if su then coeff p j - coeff p (j+2) else coeff p j

def dimension (su : Bool) (j : Nat) :=
  if su then (j+1)^2 else if j == 0 then 1 else 2

def scale : Nat := 10^12

def modes (su : Bool) (w : Poly) := Id.run do
  let z := multNum su w 0
  return build 40 fun j =>
    scale * (multNum su w j)^5 / ((if su then j+1 else 1)*z)^5

-- Kept convolution coefficients, converted back to Laurent form.
def cap (su : Bool) (u : Poly) :=
  build 8 fun i => if su then
    ((List.range 9).map fun j =>
      if i ≤ j ∧ (j-i)%2 == 0 then (j+1)*coeff u j else 0).sum
    else coeff u i

-- Ordinary product of two symmetric Laurent polynomials.
def times (p k : Poly) (i : Nat) :=
  coeff k 0 * coeff p i + ((List.range (k.length-1)).map fun t =>
    coeff k (t+1)*(coeff p (dist i (t+1)) + coeff p (i+t+1))).sum

def power (k : Poly) : Nat → Poly
  | 0 => [1]
  | t+1 =>
    let prev := power k t
    build ((k.length-1)*(t+1)) (times prev k)

def endpoint (su : Bool) (m C n B : Nat) (upper : Bool) : Bool := Id.run do
  let w := face B C 1
  let p := face B C n
  let u := modes su w
  let k := cap su u
  let km := power k m
  let row := times p km 0 - (if su then times p km 2 else 0)
  let v := ident k
  let e := ((List.range 41).map (dimension su)).sum
  let diag := ident p * v^m
  let err := ident p * ((v+e)^m-v^m)
  return u.drop 9 == List.replicate 32 0 && (B*3+40*C ≤ 900) &&
    (if upper then 10000*diag > 20002*(row+err)
     else 10001*(diag+err) < 20000*row)

def bracket (su : Bool) (m C n B : Nat) : Bool :=
  endpoint su m C n B false && endpoint su m C n (B+1) true

theorem tails : 10^6 * 3^27 < (List.range 21 |>.map (·+1)).prod ∧
    10000 * (1000001:Nat)^26 < 10001 * 999999^26 := by decide +kernel

-- Cases
theorem su4 : bracket true 3 0 4 214 = true := by decide +kernel
theorem su5m : bracket true 5 0 4 195 = true := by decide +kernel
theorem su5o : bracket true 5 0 6 217 = true := by decide +kernel
theorem su3m : bracket true 1 0 4 252 = true := by decide +kernel
theorem su3o : bracket true 1 0 2 149 = true := by decide +kernel
theorem u4 : bracket false 3 0 4 156 = true := by decide +kernel
theorem u3m : bracket false 1 0 4 211 = true := by decide +kernel
theorem u3o : bracket false 1 0 2 147 = true := by decide +kernel
theorem u5m : bracket false 5 0 4 136 = true := by decide +kernel
theorem u5o : bracket false 5 0 6 144 = true := by decide +kernel
theorem kHalf : bracket true 3 5 4 171 = true := by decide +kernel
theorem kNine : bracket true 3 9 4 140 = true := by decide +kernel
```

```python
from pathlib import Path
import os
import subprocess
import sys

note = Path(sys.argv[1]).read_text()
source = note.split("```lean\n", 1)[1].split("\n```", 1)[0]
definitions, cases = source.split("-- Cases\n")
for case in cases.splitlines():
    name = case.split()[1]
    program = definitions + case + "\n#print axioms tails\n#print axioms " + name + "\nend CapCell\n"
    subprocess.run([os.environ.get("LEAN", "lean"), "-j1", "-M", "1400", "--stdin"],
                   input=program, text=True, check=True)
```

</details>

RESULT: Every enclosure is for b* itself, with exact decimal endpoints. Matched / own share — 4D SU(2) (2.14,2.15) / (2.14,2.15) | 5D SU(2) (1.95,1.96) / (2.17,2.18) | 3D SU(2) (2.52,2.53) / (1.49,1.50) | 4D U(1) (1.56,1.57) / (1.56,1.57) | 3D U(1) (2.11,2.12) / (1.47,1.48) | 5D U(1) (1.36,1.37) / (1.44,1.45) | 4D K7 c=0 (2.14,2.15) / (2.14,2.15) | c=1/2 (1.71,1.72) / (1.71,1.72) | c=9/10 (1.40,1.41) / (1.40,1.41).
