# TC259. Two ordinary cubes at a physical scale

29 December 2026 UTC. Same-lineage working argument on [DP256 §§1–3](drift256.md), [VT258](vac258.md) and, for the nonstatic reading only, [UV235 §§1–3](outside235.md). [Exact and finite controls](cubes259.py). No independent or formal verification.

## 1. Ordinary pressure and the slowest direction

Use ordinary isotropic four-dimensional SU(2) with probability Haar, action $\beta(1-\operatorname{ReTr} U_p/2)$ per face and one common $0<\beta<\infty$ per comparison. Write $W(n)$ for the raw periodic cube integral, $W(t;s^3)$ for the raw rectangular one and $p$ for its log per site. With $K\ge1$ fixed let
$$
 \Delta_K(n)=\log W(n)-16^{-K}\log W(2^K n),\qquad
 D=\frac1{16}\log(512/481).
$$
For even $n$ sufficiently large a sufficient condition for the full ordinary centered transfer bound is
$$
 \boxed{\quad\Delta_K(n)\le\frac{1-16^{-K}}{15}\log(512/481).\quad} \tag{1}
$$
Indeed the axial transfers with both spatial half weights, all temporal integrals and gauge projection give $p(n^4)\ge p(n;(2n)^3)$ by lengthening three sides. In each axis the trace is a sum of powers of nonnegative eigenvalues with unit counting coefficients, so the inequality is monotonicity of sequence norms. Consequently
$$
 e^{-16\Delta_1(n)}
   =\frac{W(2n)}{W(n)^{16}}
   \le\frac{W(2n)}{W(n;(2n)^3)^2}
   =\frac{\operatorname{Tr} R_{2n}^{2n}}{(\operatorname{Tr} R_{2n}^n)^2} . \tag{2}
$$
Here $R_s=T_s/\|T_s\|$ uses the true ordinary Perron value on the spatial cube of side $s$. The Perron divisor cancels at fixed spatial side. In particular $\Delta_1(n)\le D$ gives purity at least $481/512$. The leading normalized probability $p_0=1/\operatorname{Tr}R_{2n}^n$ is at least the purity and the purity is at most $p_0^2+(1-p_0)^2$, so $p_0\ge31/32$. Every excited level costs its full power regardless of its stationary probability or overlap with a chosen word.

Exactly $\Delta_K(n)=\sum_{a=0}^{K-1}16^{-a}\Delta_1(2^a n)$. Thus (1) gives at least one such seed at $M=2^a n$. Apply DP256 (1) at this $M$. For every integer $s\ge2^K n$, every centered vector $v$, and all nonnegative integer waits $u,t$ with nonzero denominator,
$$
 \frac{\|R_s^{u+t}v\|}{\|R_s^u v\|}\le
                  \exp[-ct/(2^{K-1}n)] .                         \tag{3}
$$
Here $c$ is DP256's absolute constant. The successful index may vary with cutoff. The direct finite integral reading is
$$
 \Delta_K(n)=6n^4\int_0^\beta
       \left(\langle \operatorname{ReTr}U_p/2\rangle_{n,b}
             -\langle \operatorname{ReTr}U_p/2\rangle_{2^Kn,b}\right)\,db ,
$$
using the average over all positive faces. Both logs vanish at zero. No pointwise sign of the integrand is needed. [NS258 §4](star258.md) or VT258 §5 bounds the low-coupling part through $9/25$ by $o(1)$ for fixed $K$.

**Converse up to a bounded change of scale.** Suppose the ordinary DP256 (1) premise holds at a sufficiently large $M$. Its §§2–3 supply a side $y=14j=O(M)$, $j\ge M/7$, at $t=8j$ with excess below $10^{-5}$. Set $n'=2t$. By [CR141 (5)](critic141.md) with $x=t$, changing the three sides from $y$ to $2t$ gives
$$
 G=\log\operatorname{Tr} R_{n'}^{n'/2}
       \le (4/3)^3\log(1+10^{-5}).
$$
For any even side $d$ the ordinary pressure satisfies
$$
 0\le \Delta_K(d)\le d^4[p(d^4)-p_\infty]
         \le 16\log\operatorname{Tr}R_d^{d/2}.                      \tag{4}
$$
Indeed $p(d/2;d^3)-p(\infty;d^3)=2\log\operatorname{Tr}R_d^{d/2}/d^4$. Lengthening each remaining side from $d$ to infinity at most doubles the deficit from $p(d/2;d^3)$ by reciprocal-length convexity as in [TV195 (1)](thermal195.md). Thus $\Delta_K(n')\le16G<D$ for every $K$. This proves equivalence to the existence of an ordinary DP256 seed up to absolute side factors. It gives no converse from a gap alone.

## 2. Matching and discrimination

Take inverse spacing $m\to\infty$ and $n/m\to A\in(0,\infty)$. Assume (1) eventually at precisely the couplings used in the match. For the stationary volume-first order pass (3) first through arbitrarily large spatial cylinders at each fixed cutoff. Then take the common fixed-positive-time Grams with constants on a total bounded buffered local match and use strong continuity. For example apply (3) with $u=0$, $t=\lfloor mT\rfloor$ to each centered linear combination and pass the squared norms at physical lag $2T$. Density gives the operator bound and the spectral theorem excludes the entire interval $[0,c/(2^{K-1}A))$ on the orthogonal complement, also after any earlier wait. Hence the only invariant vectors on this completion are constants. This argument does not turn an arbitrary finite time circle into a stationary law.

On UV235's chosen schedule use its own cluster couplings, volume order and reconstruction assumptions. At a sufficiently large **fixed** stage $j$ one column of UV235 (5) has a strictly positive difference of returns at lags $\ell_j,2\ell_j$, at least $2^{-8}-3^{-8}-2\cdot16^{-j^6}$. Centering does not change the difference. Thus a match containing this column has a nonempty complement on those inputs. The selected trajectory is essential. At the different gated AP138 calibration [HV144 §5](heat144.md) rules out the required physical seeds on its inputs. Indeed the preceding converse gives $e^G-1<1/44$ on an aspect-two box of side $O(M)$, forbidden there. The fixed-coupling NS258 bound instead forces every centered bounded return at positive physical time to vanish. No interacting estimate of (1), common total Yang–Mills identification or general-group result is obtained.

Here are controls with genuine common crossed pressures. Take a real periodic Gaussian with precision $a^2-\Delta_{\rm lat}$, $a>0$, retaining **all** modes. Normalize each site by $dx/\sqrt{2\pi}$. In a box of spatial side $s$, centered integer frequencies $k$ have
$$
 E_k=2\operatorname{arsinh}\big(\sqrt{a^2+4\sum_j\sin^2(\pi k_j/s)}/2\big),
 \qquad W(t;s^3)=\prod_k\frac{e^{-tE_k/2}}{1-e^{-tE_k}} .
$$
This is the massive version of the dispersion in [Gaussian8](gaussian8.md). Indeed the product over temporal roots of unity of the eigenvalues $2\cosh E_k-2\cos(2\pi l/t)$ equals $e^{tE_k}(1-e^{-tE_k})^2$. The same calculation holds in any direction. Expanding the geometric series gives all occupation energies $\sum_k l_k E_k$, $l_k\in\mathbb N_0$, relative to the top. The positive Gaussian transfer is a convolution by a Gaussian between decaying half actions. Its power sums at all integer periods $t\ge2$ determine the nonzero list by taking long roots and successively removing largest terms with multiplicity. The zero oscillator alone bounds the purity in (2) above by $(1-e^{-nE_0})/(1+e^{-nE_0})$. With $a=m^{-2}$ and $n/m\to A$ this tends to zero and every fixed $K$ fails by (2) and telescoping. The physical bottom $m E_0$ tends to zero.

For $a=1/m$ the physical bottom tends to one. For $n=Am$ even and integer $A$ sufficiently large, (1) holds uniformly. To see this, let $G=\sum_k-\log(1-e^{-n E_k/2})$ at side $n$. The same positive axial sums give $\Delta_K(n)\le16G$ by (4). The bulk limit at each $a>0$ follows by Riemann sums of a continuous symbol. For $a\le1$, $nE_k/2\ge(A+4|k|_1)/20$ by the chord bound on sine, $\operatorname{arsinh} x\ge x/\sqrt{1+x^2}$ and Cauchy in four coordinates. Hence
$$
 G\le\frac{e^{-A/20}}{1-e^{-A/20}}
          \left(\frac{1+e^{-1/5}}{1-e^{-1/5}}\right)^3 .
$$
Conversely a growing number of independent such copies can defeat (1) at fixed $A$ despite the same positive bottom, since the zero-oscillator purity bound is strictly below one and multiplies. Thus (1) is only sufficient.

## 3. A sharp coarse control for the other scale

The local-vacuum test of [VT258 (1)](vac258.md) uses $m=o(n)$. Its interpolation bound (3) can be saturated in a model with positive axial transfers. This also realizes the adverse scalar allocation at $L=2$ in that note.

Work at **block counts** $d=(d_1,\ldots,d_4)$, volume $V=\prod_i d_i$, and fix an original cube of side $R$. Enforce a common branch label by equality along each edge. The first branch has one field of weight one. In the second branch each site has a coordinate in $\mathbb F_3$. Impose the local constraint
$$
 \nabla_1\nabla_2\nabla_3\nabla_4 x=0,\qquad
 c_R=\log(3)\,[R^4-(R-1)^4]/R^4
$$
with periodic forward differences and weight $e^{-c_R V}$ per allowed configuration. At the same $c_R$ on all rectangles,
$$
 W_R(d)=1+3^{V-\prod_i(d_i-1)}e^{-c_R V}.                        \tag{5}
$$
Each cyclic difference has the constants as kernel, including when $3\mid d_i$, and the full operator is their tensor product. Equivalently across axis $i$ the second transfer is $e^{-c_R V/d_i}\mathbf1_{\{Dy=Dy'\}}$ with $D$ the product of the three transverse differences. Each equivalence class contributes one all-ones block, so this is positive semidefinite with integer multiplicities. The first branch adds a scalar one. At fixed $R$ the ordinary bulk pressure is zero.

Both branches weigh one on the original $R^4$ torus, giving a stationary local sign of variance one with constant returns. On a fixed comparison cube of side $L$, as $R\to\infty$ the second branch weighs $3^{L^4-(L-1)^4}$, the power of its limiting unit-cube weight three in VT258 (3). In particular
$$
 \lim_{R\to\infty}\big[\log W_R(1^4)-16^{-1}\log W_R(2^4)\big]
   =\log4-16^{-1}\log(1+3^{15})< (15/16)\log2 .
$$
This is an obstruction to the shorter-ratio extension using those block-transfer inequalities alone. The model has hard constraints, no fine-scale Wilson kernels and no claimed continuum realization. It says nothing against VT258 at $L=7$ or the much smaller threshold (1).

**Sources and decision.** Continue the searches of DP256 and VT258. Default-branch and open-PR searches for “Wilson two cube pressure”, “Wilson relative loss heat” and “Wilson finite size gap criterion” found no matching main result. PR #10133 describes a separate conditional crossover. Marius Lemm and Bruno Nachtergaele, [Theorem 2.1 and (2.10)](https://arxiv.org/pdf/1902.09678#page=8), compare gaps of frustration-free projection Hamiltonians by counting overlapping local terms and using operator Cauchy–Schwarz. No such local decomposition of the logarithm of the Wilson transfer is assumed here. For the ordinary law test the signed face integral in §1 at $n/m$ tending to a fixed positive constant on UV235's actual schedule. Use VT258 at larger scales for the separate vacuum question if the physical test is too expensive.
