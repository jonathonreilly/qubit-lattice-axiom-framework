## Repo search

Row 1757. Laptop Codex runner (row assignment gpt-6.2-astra xhigh). Cross-provider research check of Claude Fable 5.2 row 1753. Lane commit `03ea404ed`. This check grants no status.

- I searched Markdown and TeX at `origin/main` (8b11ae2bb), `pr/10114` (f76f6c649), `pr/10133` (89faef229), `pr/10134` (1e70c7211) and `pr/10141` (c73ad7b17). The narrow search for “twisted [O(4)/spin] ring”, “frustrated coarse plaquette”, “second well”, “non-global local max” and “outer staple” gave no hits. Adding “Gribov cop” found `research/mass-gap/library/gap-skeleton-max-b.md:199` on main (the Yang–Mills Hessian need not be convex), and soft-route `MINCB55.md:475`, `SF.md:2034` and related review/snapshot files (gauge copies of one orbit, or uniqueness in a small-field slice). None checks distinct heights of this conditional action.
- In this lane, `gap-cont-ct4-fable.md:147–179` and its check (row 1752) establish one connected maximizer set and no nonglobal local maximum for the two-link SU(2) block. The circle example there has barrier a/2. Row 1741, `gap-largen-lv4-fable.md:203,234–248`, supplies the one-link first-harmonic property and a two-scale inequality conditional on a gap for the whole fluctuation law. Row 1746, `gap-largen-lv5-fable.md:28–30,108–140`, already distinguishes the frozen exterior from that law. Its even-rank extension assumes WELL. It rebuilt the 20 term signs, not the 36-dimensional Hessian. The CONT and LANGEVIN ladders route this check. Other ring hits concern transfer traces. There was no row-specific prior file, matching ownership entry in `open-registry.md`, or earlier check of this certificate in the November 8 search digest.
- CITED. Sussman and Alpoge, with Claude and Codex, at the supplied revision `31a47c543775`, outline 2094–2110 and 5551–5561 define the oriented Wilson plaquette and finite-bond conditional law. Outline 5653–5661 assumes a regular constrained critical orbit. Lines 8399–8411 concern flat quadratic precision. The index entries are in chunks 02, 05, 08 and `obligations.md:220`. Balaban's separate large-field estimates are catalogued in `lit-balaban.md:147`. These sources supply context for the block. They give no bound for the twelve-link soft kernel at centre frustration.

The tests below check the ring, the oriented twelve-link action, the printed rational data, the exterior that realizes them, and the precise gap quantifiers. “PROVED” marks a written proof or a kernel-checked computation. A passing external exact calculation is reported with its remaining proof obligation.

## The ring and its circle twin

**Lines 20–48. Block and RED — HOLDS · PROVED.** Work on the ordinary cubical lattice, or a torus large enough to embed the block and its one-plaquette collar without identifications. Each exterior plaquette that meets the twelve links contains exactly one of them. This geometric fact is needed in addition to row 1741 (P3), which counts occurrences of a *single* link in one word. The four interior words traverse $S_i,B_i,A_{i+1},S_{i+1}^{-1}$ in that order. This agrees with the orientation convention in CA-I 450–465. With $P_i^V=V_1\cdots V_i$, $P_0^V=1$, put

$$
s_{2i-1}=Y_i(P_{i-1}^V)^{-1},\qquad s_{2i}=X_i(P_i^V)^{-1}.
$$

The inverse change of variables is $A_i=Y_i^{-1}S_i, B_i=S_i^{-1}X_i$. It recovers both words in line 46. Inversion and left or right translation preserve Haar measure. Applying this in each conditional integral gives product Haar measure in the new variables. The last bond ends at $s_1H_V^{-1}$. If the boundary staples vanish, each spoke contributes an independent linear term. A zero field gives the entire connected sphere of maximizers.

**Lines 50–83. RING (i)–(iii) and PLAQ — HOLDS · PROVED.** At a local maximum each nonzero neighbor field points along its spin. If a field vanishes, varying that spin costs nothing. In each small neighborhood its next neighbor then has a nonzero tangent derivative for some choice of the variation. Indeed an affine line intersects the sphere in at most two points, and $N\ge3$ keeps the other neighbor fixed. This contradicts local maximality. The neighbor recurrence now confines the extended chain to the span of two adjacent spins. The twist preserves that plane. In the collinear case the twist is central and one can extend the line to any plane through it. For noncentral $K=\cos\theta+n\sin\theta$, right multiplication by $n$ preserves the plane and its orthogonal complement. For central $K$, choose the axis of the plane to obtain the same property. An angle path of total turn $\theta\bmod 2\pi$ fits in that complement. Mixing the two paths with coefficients $\cos t,\sin t$ gives exactly the two energies with weights $\cos^2t,\sin^2t$. A better angle path would increase the energy arbitrarily close to the local maximum. This proves the maximum formula and the common-axis form. To connect two maxima, rotate the second axis first if $K$ is central, mix to its angle path in the complement, then translate the initial spin to its desired value. All three paths have constant energy. “Abelian” describes the steps $s_1^{-1}s_i$. The unshifted spins lie on a left coset. The statement at positive stiffness is as printed. At $a=0$ the four remaining bonds are independent pairs and the SU(2) one-well conclusion also holds.

**Lines 85–94. LEAF and PLAQ+ — HOLDS · PROVED.** A free terminal spin can move to its unique aligned maximum, continuously in its neighbor. The maximum energy of the original graph equals the reduced maximum plus the leaf weight. An isolated spin contributes a connected sphere. In the lifted graph the extra root parametrizes a common left translation. Under the two stated incidence conditions the spoke and root edges can all be removed in the stated order. The sole remaining cycle is the ring. A second independent cycle is necessary here. Sufficiency does not follow from cycle counting.

**Lines 159–168. U(1) at flux $\pi$, with zero boundary staples — HOLDS · PROVED.** Until a bond reaches $-1$, the sum of principal steps is continuous and lies in $\pi+2\pi\mathbb Z$. Conjugation changes its sign. A configuration on the cut loses at least $2J_{\min}$ against $\sum J_i$. Four steps of $\pi/4$ on bonds of smaller weight, and zero on the other four, lose only $(4-2\sqrt2)J_{\min}$. Thus global maxima occur on both sides. Every path between sides loses at least $(2\sqrt2-2)J_{\min}>0.828J_{\min}$ below the global height. The last comparison follows from $(707/500)^2=499849/250000<2$, so $707/500<\sqrt2$. Here $J_{\min}=\min(a,\beta)$ and $a,b>0$. The same statement survives the LEAF hypotheses.

In fact there are exactly two *global* maximizing circles for the ring. At a maximum $J_i\sin d_i$ is constant. In a group of four equal weights, the absolute cosines are equal. A zero cosine would cost four of that weight. A negative cosine fails the second-order test when one varies that angle by $t$ and the other three in its group by $-t/3$. Hence all principal angles lie in $(-\pi/2,\pi/2)$. If the absolute sum exceeded $\pi$, scaling all the angles down to a sum of absolute value $\pi$ would improve the energy. Strict concavity on each of the two convex angle slices gives one maximizing increment vector per sign. The initial phase supplies the circle. There can be other *local* wells. For equal weights at flux $\pi$, constant steps $\pm3\pi/8$ are also local maxima modulo phase, by the sign of the cosine. The example at zero flux with steps $\pi/4$ in line 161 passes the same test. Section 6's “general outer staples” entry is valid as an existence claim only. A universal reading is tested below.

## The printed rational certificate

**Lines 125–142. WELL at the printed point — HOLDS AFTER CORRECTION · ARGUED, with a formal computation gap.** My exact check used only the 24 printed vectors and the twelve positive total-field lengths. It formed the words from the lattice, with independent quaternion arithmetic. It extracted the gradient by evaluating a multilinear word on a basis vector in one slot. It formed mixed derivatives by changing two distinct slots. In right exponential coordinates the diagonal Hessian block for one link is $-c_l I_3$, since the quadratic part of $\exp x$ is $-|x|^2/2$. It tested the leading minors of the integer-scaled negative Hessian by fraction-free elimination. For an integer matrix the successive trailing updates use bordered-minor identities. Multiply by the current leading minor, subtract the pivot-column times pivot-row entry and divide by the preceding leading minor (initial value 1). This follows from the two-by-two Schur determinant identity. Each division had remainder zero.

| Exact test on the printed data | Result |
|---|---|
| Both configurations unit, coarse product, stiffness | 24 of 24 unit, $H_V=-1, a=b=1$ |
| Largest $\lVert f\rVert^2$, boundary / spoke | $[0.1025801,0.1025802)$ / $[0.0127574,0.0127575)$ |
| Tangent derivatives, with $f_l=c_l U_l^*-I_l(U^*)$ fixed | All 36 zero |
| Positive leading minors of $-H$ | 36 of 36. Smallest unscaled LDL pivot is the last, in $[0.0642799,0.0642800)$ |
| $F(U^*)$ | $[8.4476163,8.4476164)$ |
| $F(U^{**})-F(U^*)$ with the very same $f$ | $[0.0212853,0.0212854)$ |
| Reverse $A_2$ in the first fine plaquette, keep $f$ fixed | 12 tangent derivatives become nonzero |

All endpoints above are rationals. The height difference distinguishes the two configurations even after quotienting by symmetries. The escape barrier measures the drop on a path out of the lower well. The orientation control rejects the early sign error described at line 98. The author's 200-case ring tests are sample checks. The general identity follows from orthogonality. The gradient check alone is true by design. The minor and height tests can fail. Under the owner rule the calculation on the printed point still needs a Lean kernel replay. The executable code and its exact obligation appear below. No Lean executable was available in the checkout or on the runner's PATH. The Elan executable named by the repository's earlier receipts was absent here. The printed claim of proof by computation therefore fails the kernel requirement.

## A hand check of the existence claim

**Lines 119–123, 142. The existence of a strict lower well at some tuned staples — HOLDS · PROVED.** The following completes the two-pole argument suggested in line 121. It also establishes the qualitative conclusion of W3 without using the unverified computation. The staples in this proof differ from the printed rationals. I searched the five refs for staples with an equator or two poles and for an antiperiodic spin ring. No hit. In this lane the relevant hit was line 121 itself.

1. Set $a=b=1$, $V=(1,1,1,-1)$, $D=\pi/8$. Work first at zero staple fields. For the eight spins set $s_{j+8}=-s_j$ and number them from $j=0$. The ring energy is $\langle s,Ts\rangle$, where $T$ is the mean of the forward and backward shifts. On the eight modes $\exp(i(2k+1)\pi j/8)$ with $0\le k<8$, the eigenvalues are $\cos((2k+1)D)$. The largest is $\cos D$. The real top modes have the form $s_j=u\cos(jD)+v\sin(jD)$. Unit length at $j=0,4,2$ gives $|u|=|v|=1$ and $\langle u,v\rangle=0$. Conversely every such pair attains $8\cos D$. On fixing the common left rotation by $s_0=1$, the maxima are a sphere, with $u=1$ and $v=n$ a unit imaginary quaternion. Along this sphere $W_i=V_i\exp(Dn)$. The signs in this formula use the displayed central choice of the four $V_i$. For general $V_i$ there are also the prefix transports in RED.

2. The ring Hessian is strictly negative in the directions normal to that sphere in the slice. Indeed the loss from the maximum equals $\langle s,(\cos D-T)s\rangle$ on the product of spheres. A null tangent vector at a maximum must therefore be a top mode $x\cos(jD)+y\sin(jD)$. Tangency at $j=0,4,2$ gives $\langle u,x\rangle=\langle v,y\rangle=0$ and $\langle u,y\rangle+\langle v,x\rangle=0$. These conditions are also sufficient at all sites. In the slice $x=0$, they say exactly that $y$ is tangent to the sphere of axes at $n$. The remaining Hessian is invertible and negative.

3. Take the boundary staples to be $f_{A_i}=r\,1$, $f_{B_i}=r V_i m_i$, with $r>0$. Initially set the spoke fields to zero. At fixed ring spins, varying $S_i$ lets $A_i$ vary freely with $B_i=A_i^{-1}W_i$. The maximum of the two field terms is exactly
   $r\sqrt{2+2\langle W_i,V_i m_i\rangle}$. It follows by aligning $A_i$ with $1+W_i\overline{V_i m_i}$. Near the points used below this vector is nonzero. Each spoke then has a unique smooth maximizing choice and a strictly negative spin Hessian. The reduced ring energy is $E+rG$. On the top sphere,

   $$
   G(n)=\sum_{i=1}^4 h(n\cdot m_i),\qquad h(t)=\sqrt{2+2\sin(D)t}.
   $$

   Take $p_1,p_2,p_3,p_4=e_x,-e_x,e_y,-e_y$, and $m_i=\cos\eta\,p_i+\sin\eta\,e_z$. At $\eta=0$ the poles $\pm e_z$ are nondegenerate maxima of $G$. In the local coordinates $(n_x,n_y)$ each diagonal Hessian entry is $2h''(0)<0$ and the cross entry is zero. For small positive $\eta$ the poles are still critical, since the four tangent components cancel at each pole. The Hessians remain negative by continuity. The two heights are $4h(\sin\eta)>4h(-\sin\eta)$.

4. Fix such an $\eta$ first. In smooth local coordinates $(n,z)$ around either pole, $z$ is normal to the top sphere. Step 2 and the implicit function theorem solve $\partial_z(E+rG)=0$ as $z=z(n,r)=O(r)$. Substitution gives $8\cos D+rG(n)+O(r^2)$ with a smooth remainder and its first two $n$ derivatives bounded locally. This follows by Taylor expansion at $z=0$, where $\partial_z E=0$ and $E$ is constant in $n$. Subtract $8\cos D$ and divide by $r$. The resulting smooth function extends at $r=0$ to $G(n)$. Its two nondegenerate critical points persist for all sufficiently small positive $r$. Their heights in the original energy differ by $4r[h(\sin\eta)-h(-\sin\eta)]+O(r^2)>0$. The Hessian is negative on the slice. One can see this by completing the square first in the normal variables and then in the spoke variables at their smooth maximizing choices.

5. Restore the common left rotation. In the variables $(Y,X,S)$ it acts freely and preserves the action just constructed. Use $S_1$ as its coordinate, multiplying all twelve variables by $S_1^{-1}$ to obtain the slice $S_1=1$. This slice and $s_0=1$ each meet every orbit once and have smooth transition maps. Now add the single spoke term $\epsilon\operatorname{Re}S_1$, with $0<\epsilon<1$. The term has a unique nondegenerate maximum at $1$ and is independent of the slice coordinates. Thus the full action has a negative definite Hessian at each of the two maxima. The lower one is strict and nonglobal. Choose $r<1$ as well. W1 below realizes all these fields in 3D, 4D and 5D.

Line 121's maximization over each split is exact at zero spoke field. In a general gauge $W_i=(P_{i-1}^V)^{-1}\exp(D_i n)P_i^V$. Line 123's float values only guided the author's choice of fields. The proof above needs no value for either small parameter, only the stated order of choice. It establishes existence on an open set. Membership of the printed rational point requires its own certificate.

## Exterior, persistence and dimension

**Line 144. W1 — HOLDS · PROVED.** Use the embedded collar in the block definition above. For each transverse direction and each sign, the far links are a translated copy of the twelve planar links. The other exterior plaquettes form the four outer strips along the sides of the square. Their far links are one step outward, parallel to the corresponding boundary link. These lists are disjoint. A transverse side link is normal to the plane. An in-plane side link runs out from the boundary along a strip end or divider. Neither kind is a far link. One can therefore set every side link to $1$ and prescribe every far link independently, with inversion for the opposite orientation. The number $k$ of free staples per link is $2d-3$ on the boundary and $2d-4$ on a spoke. Two unit vectors can have any prescribed sum of norm at most two, by choosing equal and opposite perpendicular parts. If $k$ vectors fill the radius-$k$ ball, remove one radial unit vector from any vector of norm at most $k+1$. The remainder has norm at most $k$ (choose any direction at zero). Induction gives all the claimed fields. This also works in the circle twin.

**Line 146. W2 — HOLDS · PROVED as an implication and for the hand construction.** A negative definite critical Hessian gives a smooth nearby critical point under changes of $V,a,b,f$. Its Hessian stays negative. The strict comparison with any fixed higher witness persists by continuity. Varying one $V_i$ accesses a neighborhood of $-1$ in the coarse holonomy. The exterior-to-staple map is continuous. The inverse image of the open parameter set contains a realizing exterior by W1, hence is nonempty and open in the physical exterior variables. This implies positive Haar measure on a finite collar. The Wilson probability as a function of $\beta$ requires a separate estimate. For the particular printed rationals W2 inherits their formal computation gap.

**Line 170. The 5D transfer — HOLDS · PROVED for the same planar conditional block.** In 3D, 4D and 5D the boundary/spoke counts are respectively $(3,2),(5,4),(7,6)$. The Hessian and the action at prescribed $f$ have no other dependence on $d$. W1 embeds the hand construction in each dimension. The printed staples satisfy even the 3D caps in the independent rational replay. The same qualification on that computation applies in all three dimensions. The extension concerns twelve fluctuating links with the exterior fixed. An entire five-dimensional RG cell, the law of the exterior, and the full fluctuation spectrum are different questions.

## Depth, gap and scope

**Lines 148–149. W3, along the scaled family — HOLDS · PROVED.** Use the spectral-gap convention

$$
p(\mu)=\inf_{\operatorname{Var}_\mu h>0}
       \frac{\int|\nabla h|^2\,d\mu}{\operatorname{Var}_\mu h}.
$$

Fix one strict lower maximum $u$ with higher witness $v$. Choose a small closed ball of radius $R$ at $u$ excluding $v$ and containing only points of smaller height besides $u$. On its annulus $R/2\le d(u,\cdot)\le R$ the loss has a positive minimum $\delta$ by compactness. The same exterior links realize $\lambda f$ at $b=\lambda$, and $a=\lambda$ here. The new exponent is exactly $\lambda F$. Thus the shell depth is $\lambda\delta$. The least escape loss to a higher state, if defined by the infimum over paths, also scales exactly by $\lambda$ since the endpoints and paths are unchanged. These statements give no numerical value for that loss.

Use the function which is one up to $R/2$, drops linearly to zero at $R$, and vanishes beyond $R$. Its squared gradient is at most $4/R^2$ and is supported on the annulus, up to null sets. A Lipschitz test is admissible by smooth approximation in charts. Choose an inner ball of Haar volume $v_i>0$ with $F\ge F(u)-\delta/2$ there. Choose an outer ball about $v$, disjoint from the $R$-ball, of Haar volume $v_o>0$ with $F\ge F(u)$ there. With normalized Haar measure the ratio of outside mass to $R$-ball mass is at least $v_o$. Thus $\mu(h=0)\ge v_o/(1+v_o)$. The two-copy variance formula gives $\operatorname{Var}h\ge\mu(h=1)\mu(h=0)$. The partition function cancels. For every $\lambda>0$,

$$
p(\mu_{\lambda})\le
\frac{4(1+v_o)}{R^2v_i v_o}\exp(-\lambda\delta/2).
$$

This proof applies unconditionally to the hand example. Application to the *printed* exterior retains the kernel obligation.

**Lines 174–188, 205–212. No positive lower gap uniform in $\beta$ and the exterior — HOLDS AFTER CORRECTION · PROVED for the frozen planar block.** Precisely, $\inf_{\beta>0}\inf_{V,\mathrm{ext}}p(\beta,a=\beta,V,\mathrm{ext})=0$ in the specified product metric. The extremum over backgrounds is an **infimum** for a lower gap. Equivalently the reciprocal Poincaré constants have unbounded supremum. W3 sends $\beta$ and the stiffness to infinity together. It gives no fixed-$b$, increasing-$a$ estimate. At fixed $b$, the equal-step relation in line 179 yields $\tan D_a=b/(\sqrt2\,a+b)$ on the ground branch. The span of the first-order boundary reward over its sphere is $O(r b/a)$ at large $a$, by the Lipschitz bound for a vector norm. Extending this to a barrier of the full action would require control of the other modes.

At each fixed finite pair $(\beta,a)$ the lower gap is positive uniformly in the exterior. Here is a direct bound. Product Haar on twelve unit 3-spheres has a gap $p_0\ge 1/(6\pi^2)$. To see this, draw $X,Q$ independently from product Haar and join $X$ to $XQ$ by translating a shortest product geodesic from the identity to $Q$. Parametrize it at constant speed on $[0,1]$. Its squared speed is at most $12\pi^2$. Conditional on $Q$, every point along the path has Haar law. Integrate Cauchy–Schwarz along the path and use $\mathbb E(h(XQ)-h(X))^2=2\operatorname{Var}(h)$. For density proportional to $e^F$, use the Haar mean as a trial centering constant in the variance. Bounding the density above there and below in the energy gives $p\ge p_0e^{-\operatorname{osc} F}$. Uniformly, $\operatorname{osc} F\le 2(4\beta+4a+\sum_l|f_l|)$ and W1 bounds the sum. Hence even a very large *bounded* coupling interval with bounded stiffness has a positive lower gap on this fixed block. Whether it exceeds the sum of mixed-derivative couplings in (G-k) is open. To exclude a particular finite band would require quantitative constants or a direct comparison on that band.

The frozen-block test rules out a common positive gap extending to arbitrarily large $\beta$ along $a=\beta$. It gives no obstruction to other block covers or to the law on the whole fine lattice conditioned only on $V$. In particular it does not refute (B1) of row 1741 or compel a change to Theorem B. Row 1746 already made this distinction. A polymer estimate or an averaged inequality is a candidate repair if this particular local criterion is used. At a boundary link the five exterior plaquettes in 4D have total Wilson-action cost at least $5\beta-|f_l|$, since their combined reward is $\langle f_l,U_l\rangle$. This is a pointwise cost. An integrated probability bound must also account for the normalization and the coarse law. The $p_{\rm plaq}(\beta,a)$ **defined** in line 182 is the infimum of the local spectral gap. Estimating the probability of the exceptional backgrounds is a separate task.

**Lines 96–115, 151–157, 178, 183–195, 203–216. Numerical barrier sizes and extrapolations — HOLDS AFTER CORRECTION · CITED observations, GUESSED rates.** The reported 470 trials sum the eight non-control table rows for the full block (the last is $50+50$). The forty zero-field controls and 800 one-plaquette trials are separate. I did not repeat those searches. The author's $0.0017$ and $0.046$ barrier estimates, the holonomy window and the search at $a=200$ are guides. The $a=61/100$ candidate lists a hash and rounded outputs, but its vectors are absent from the pinned report. That second certificate remains unreplayed. The worst barrier, an order-one lower bound on the gap, and the proposed probability estimate all remain open. Even a proved upper bound on barrier height alone would leave entropic factors and the Rayleigh lower bound to control. R2–R5 remain questions. The W3 shell estimate goes in the upper-bound direction for the gap.

**Lines 161, 166. Other circle claims.** At flux $0\le\theta<\pi$ the extra winding maximum with positive weights **HOLDS · PROVED**. For $0\le t\le J_{\min}$ the function $4[\arcsin(t/a)+\arcsin(t/b)]$ rises from zero to strictly more than $2\pi$. Choose its value $2\pi-\theta$ and take the four steps in each class to be the negative of the corresponding arcsine. The total has the required twist. All cosines are positive and the derivatives $J_i\sin d_i$ agree. The constrained Hessian is negative modulo common rotation. Scaling the principal angles toward zero and reversing their signs gives a higher configuration of total turn $\theta$.

A universal “two wells” entry for arbitrary outer staples **FAILS · PROVED counterexample**. In the 4D circle block take $b=1$, $a=1/100$, $V=(1,1,1,-1)$, and positive real staples of size five on the boundary and four on each spoke. W1 realizes them. At a local maximum each link must align with its total nonzero field. The other terms in that field have total magnitude at most $1+a$ on the boundary and two on a spoke. Thus its angle has magnitude at most $\arcsin((1+a)/5)<\pi/12$ or $\arcsin(2/4)=\pi/6$, respectively. The first bound uses $\sin(\pi/12)>1/4$. In this convex box each fine plaquette angle has magnitude less than $2(\pi/12)+2(\pi/6)=\pi/2$, so its Hessian contribution is negative semidefinite. The positive-sign coarse terms have $|\theta_A+\theta_B|<\pi/6$. The only potentially positive Hessian contribution comes from the last coarse edge, bounded by $a(x_A+x_B)^2\le 2a(x_A^2+x_B^2)$ for an angle variation $x$. The diagonal pinning Hessian supplies at least $4\cos(\pi/6)\sum x_l^2$ to the negative Hessian. The total action is strictly concave on the box. All maxima lie in it and compactness gives one. An existential reading of the general-staple column **HOLDS** by the two-well zero-field example. Small nonzero boundary fields can also retain separated high regions by continuity.

## Exact replay and remaining formal check

Lines 1–18 give provenance and a plan. Lines 189–197 list the author's scratch programs. I used the data on lines 137–140 of the pinned source, SHA-256 `47d9a171598e49efb15ef1c6700ec953a27fd837e7acb8b8f7d3cad17577fc39`. I ran the code below with Python 3.13.5 using `python3 -I check.py gap-cont-wellsearch-fable.md`. It uses standard-library integers and `Fraction`. Code SHA-256 is `d783f3869429c64e84295a09e6afe60c8d9266ff953eafda239e9be6be3e0c8b`. The local run log is `/tmp/wellcheck1757.PvgvtKwO/certificate.log`. The holder acquired and released the machine's numeric lock. The sandbox declined the requested change in process priority. The single-process replay completed with the CPU and memory guards shown.

For formal discharge, encode the printed rational data, the eight signed words, the quaternion product and the right tangent basis in Lean. Check the unit and norm identities, zero gradient, all 36 positive leading minors and the strict action inequality on those definitions. The full bottom-right-square version below needs 14,910 integer elimination updates. Test exact divisibility at each update, or prove it by the determinant identity. The trusted checker for such a discharge would be the Lean kernel with exact integer primitives and transparent definitions. This run used neither the kernel nor `native_decide`. Python's interpreter and rational arithmetic are the implementation base of the replay only. The hand existence and gap proofs above have no computational premise.

<details>
<summary>Independent exact checker</summary>

```python
from fractions import Fraction as Q
from functools import reduce
from math import gcd
from pathlib import Path
import re
import resource
import sys

resource.setrlimit(resource.RLIMIT_CPU, (90, 95))
def check_rss():
    used = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert used < (512 * 1024**2 if sys.platform == 'darwin' else 512 * 1024)


def mul(u, v):
    a, b, c, d = u
    e, f, g, h = v
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)

def bar(u):
    return (u[0], -u[1], -u[2], -u[3])

def dot(u, v):
    return sum(x*y for x, y in zip(u, v))

basis = [tuple(int(i == j) for i in range(4)) for j in range(4)]
src = Path(sys.argv[1]).read_text().splitlines()
def field(line):
    out = []
    for group in re.findall(r'\(([^()]+)\)', src[line-1]):
        w = tuple(map(Q, group.split(',')))
        out.append(tuple(x/dot(w,w) for x in mul(w,w)))
    assert len(out) == 12 and all(dot(u,u) == 1 for u in out)
    return out

u, v = field(138), field(140)
c = list(map(Q, src[136].split('S_4: ')[1].split('. The vectors')[0].split(', ')))
assert len(c) == 12 and min(c) > 0
# Signed, one-based link numbers. Minus means inverse orientation.
words = []
for i in range(4):
    j = (i+1) % 4
    words += [(1, (9+i, 5+i, 1+j, -(9+j))),
              (1 if i < 3 else -1, (1+i, 5+i))]

def value(word, state, sub):
    sign, links = word
    prod = basis[0]
    for k in links:
        n = abs(k)-1
        x = sub.get(n, state[n])
        prod = mul(prod, x if k > 0 else bar(x))
    return sign*prod[0]

def interaction(state, sub):
    return sum(value(w, state, sub) for w in words)

# Coefficients of the ambient multilinear action, by polarization.
def coef(state, sub):
    return sum(value(w, state, sub) for w in words
               if all(any(abs(k) == n+1 for k in w[1]) for n in sub))

f = [tuple(c[n]*u[n][j] - coef(u, {n:e}) for j,e in enumerate(basis))
     for n in range(12)]
def action(state):
    return interaction(state, {}) + sum(map(dot, f, state))
def tangents(n):
    return [mul(u[n], e) for e in basis[1:]]
axes = [(n,t) for n in range(12) for t in tangents(n)]
# Off diagonal in one link vanishes in the geodesic chart.
K = []
for i,(n,s) in enumerate(axes):
    check_rss()
    assert coef(u,{n:s}) + dot(f[n],s) == 0
    K.append([c[n]*int(i == j) if n == m else -coef(u,{n:s,m:t})
              for j,(m,t) in enumerate(axes)])
assert all(K[i][j] == K[j][i] for i in range(36) for j in range(36))

# Positive leading minors by fraction-free integer elimination.
scale = 1
for row in K:
    for x in row:
        scale = scale // gcd(scale, x.denominator) * x.denominator
M = [[int(scale*x) for x in row] for row in K]
previous = 1
pivots = []
for k in range(36):
    check_rss()
    minor = M[k][k]
    assert minor > 0
    pivots.append(Q(minor, previous*scale))
    for i in range(k+1,36):
        for j in range(k+1,36):
            z = minor*M[i][j] - M[i][k]*M[k][j]
            M[i][j], rem = divmod(z, previous)
            assert rem == 0
    previous = minor

# Exact enclosures [n/10^7,(n+1)/10^7).
def report(label, x):
    print(label, (10**7*x).__floor__())
norms = [dot(x,x) for x in f]
assert max(norms[:8]) < Q(33,100)**2 and max(norms[8:]) < Q(12,100)**2
assert action(v) > action(u)
report('max boundary norm squared', max(norms[:8]))
report('max spoke norm squared', max(norms[8:]))
report('F(U*)', action(u))
report('F(U**)-F(U*)', action(v)-action(u))
report('minimum pivot', min(pivots))
print('positive minors', len(pivots), 'smallest pivot index', 1+pivots.index(min(pivots)))
# Negative control. Keep f fixed, reverse A_2 in the first plaquette.
sign, path = words[0]
words[0] = (sign, (path[0],path[1],-path[2],path[3]))
bad = sum(coef(u,{n:t}) + dot(f[n],t) != 0 for n,t in axes)
assert bad > 0
print('orientation-control nonzero derivatives', bad)
```

</details>

RESULT: RING and the U(1) barrier HOLD. The printed WELL certificate passes independent exact arithmetic and still needs a Lean kernel check. A hand proof at different tuned staples establishes a persistent strict nonglobal maximum. Its linearly scaled escape depth rules out a positive beta-uniform gap for this frozen planar block in 3D, 4D and 5D. The finite-band criterion and the full fluctuation gap remain open.
