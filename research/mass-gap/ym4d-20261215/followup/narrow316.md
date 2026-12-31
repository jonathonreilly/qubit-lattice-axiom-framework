# NC316. Narrowing the complex Wilson test on every fixed initial interval

31 December 2026 UTC. Working comparison with [controls](narrow316.py). [BK316 (2)](bulk316.md) forces extensive zeros for symmetric mapped domains of half-width at least $9\pi/8$. We remove any need for that width on a prescribed compact real interval, keeping the physical rate up to a fixed factor. This does not establish the resulting zero estimate. No empirical premise or independent verification.

## 1. A positive rate after narrowing

Use exactly [OZ316 §1](ordinary316.md)'s ordinary isotropic Wilson SU(2) integral and true Perron normalization. Let $m$ be inverse spacing and $A_m=\beta_m/\log m$ stay in a compact interval $0<A_-\le A_m\le A_+<\infty$. Fix **any** $X>0$, $h>0$ and $\Delta>0$. One can test [OZ316 (4)](ordinary316.md) within
$$
 \begin{cases}
 -h<\Re z\le X,\quad |\Im z|<h,\\
 X<\Re z\le \beta_m+\Delta,\quad |\Im z|<\pi A_m/2,
 \end{cases}                                                        \tag{1}
$$
where these are alternative regions. The lower rate stays uniformly positive in $m$ for a fixed margin, with constants allowed to depend on all the displayed choices. No width away from this region is required.

Write $A=A_m$. Choose $0<a<A_-$ and $0<\delta<1$ independent of $m$, in that order. On the disk let
$$
 u=\frac{1+w}{1-w}, \qquad
 L_A(w)=a\log\frac{1+u}{2}+(A-a)\log\frac{1+\delta u}{1+\delta}
       =-A\log(1-w)+(A-a)\log(1-\tau w),\quad
 \tau=\frac{1-\delta}{1+\delta}.
$$
These are principal logs, with the identity by continuation from zero. Both summands in the first expression use positive real parts in their arguments, hence $|\Im L_A|<\pi A/2$ and
$\Re L_A\ge-a\log2-A_+\log(1+\delta)$. If $\Re L_A\le X$ then
$$
 |u|\le1+2\exp((X+A_+\log2)/a)=C_a .
$$
Thus $|\Im L_A|\le\pi a/2+A_+\delta C_a$ by the bound on the argument of $1+\delta u$. Choose $a$ so $\pi a/2<h/2$ and then $\delta$ so both the required narrow bounds are strict. The resulting constant may be extremely small. The map is injective. In the right half-plane the derivative with respect to $u$ is $a/(1+u)+(A-a)\delta/(1+\delta u)$ with strictly positive real part. Integrate along any segment there.

The series coefficients of positive order $n$ are $(A-(A-a)\tau^n)/n>0$. Let $r_\alpha\in(0,1)$ be the unique real solution $L_A(r_\alpha)=\alpha$ for $\alpha>0$. Use the bounded map
$$
 f(w)=L_A(r_{\beta_m+\Delta}w),\qquad q=r_{\beta_m}/r_{\beta_m+\Delta}.
$$
Positive coefficients give the upper real bound in (1). Directly,
$$
 1-r_\alpha=e^{-\alpha/A}(1-\tau r_\alpha)^{1-a/A},\qquad
 m\log(1/q)=(1-\tau)^{1-a/A}(1-e^{-\Delta/A})+O(1/m),                 \tag{2}
$$
uniformly over the stated running. Indeed $1-r_\alpha\le \exp(-\alpha/A)$ and the last factor is uniformly Lipschitz in $r_\alpha$ with $\tau$ fixed. The right side in (2) has strictly positive lower limit. If the initial width is allowed to vanish or the narrow interval to grow with the cutoff this proof gives no such uniformity.

Thus $\liminf_b J_b/b\le(2-\eta)\log(1/q)$ for one $0<\eta\le2$, at every sufficiently late cutoff and every sufficiently large spatial side there, would give a full centered contraction factor $q^{2\eta j}$ over every next $j$ steps after any wait, by OZ316. The period limit is at fixed cutoff and side. Use its stationary, spatial and then matched Gram limits with constants, strong continuity and totality. Alternatively apply [SW316 (2)](switch316.md) to the very same maps on $s=2b$ for even $b$ with $b/m\to B>0$ sufficiently large. This version still needs the signed cost there and the finite-size propagation inputs of SD311. The actual Wilson comparisons and a total interacting construction remain open.

## 2. What can and cannot be avoided

For an analytic control fix $A$ and write $c=1/(2A)$, $v=\tanh(cz)$. Let $P$ project onto the square root of any strictly positive two-point probability. Take an integer $n\ge1$ and
$$
 H_y(z)=\tfrac12(1+\exp(-\pi z/y)),\quad 0<h<y<\pi A/2,\qquad
 T_z=H_y(z)^n e^{-4cz}\cosh^4(cz)\,[P+v^4(I-P)] .
$$
The scalar clears the poles in the bracket. Its first factor represents $n$ independent identical scalar integrals per step. It cancels from the true eigenratio, but each zero at $\pm iy$ contributes at least $nb$ zeros of the ordinary period-$b$ trace. On the symmetric OZ316 map these two inverse images stay in a fixed smaller disk at all large $\beta$. Their Green cost divided by $b$ is at least $c_y n(1-q)$, so $n\to\infty$ defeats the unsubtracted test. On (1) no zero of $H_y$ is encountered. Moreover $|\tanh(cz)|<1$ throughout (1) for this choice of $h$, so $1+v^{4b}$ has no zeros there either. The narrowed test passes, even as $n$ grows. This transfer is a control and has no Wilson identification.

Replacing $v^4$ by $v^4(5-4v)$ and clearing poles with $e^{-5cz}\cosh^5(cz)$ gives the rare slow control of OZ316. The real ratio differs from one by order $m^{-2}$ at $\beta=A\log m$. Its normalized physical energy vanishes, so (2) and OZ316 (1) force failure of the narrowed test at every fixed positive margin. This remains true for arbitrarily small positive stationary mass. Domain choice has not removed the need to discriminate a slow state.

**Comparison and decision.** Alexander Barvinok's [Computing Partition Functions by Polynomial Interpolation, exercise 1](https://simons.berkeley.edu/sites/default/files/docs/11170/barvinok.pdf#page=1) suggests a single logarithm to fit a thin rectangle. Here two logarithms control the initial and asymptotic widths separately. Neither a polynomial truncation nor a zero-free theorem for a spin system is used. Main and open PR queries on tapered strip estimates and Wilson Fisher zeros returned no corresponding estimate. A broader query located [PR 10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114), whose description leaves the full continuum problem open. No input imported.

Test the weighted ordinary zero sum on (1), first looking for a limiting volume contribution **inside** the narrow portion by combining further Wilson coefficients, then on the tail with the same map. A positive density per site in any compact interior subdisk defeats this choice. The large-width count in BK316 alone does not imply such a density there. Keep the exterior subtraction in SW316 and the real CT315 test separate. No vacuum or positive edge is established.
