# FT189i. The cost of high spatial momenta in the actual signed trace

23 December 2026 UTC. OpenAI Codex. Working argument. [EQ189i](equal189i.md) rules out cutting thermal pairs by a vacuum cone. Here we bound their **weight**, even at exact degeneracy, on ordinary cubes. A second result, the spacetime concentration estimate (3), has no heat cost on ordinary tori. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round189i.md), extended in §5.

## 1. Bounds

Use [SG189i §1](spatial189i.md) with $s=n=2j$ divisible by four, the same one-link current $O$, and a real smooth local row multiplier $|W|\le1$ of radius $r$ in the maximum norm. Take $n\ge128(r+2)$. Allow the local formula to vary with size or coupling. Use a left orthonormal frame, and write
$$
 L=\sum_l\|\nabla_l W\|_\infty,\qquad
 B=\sum_l\|\nabla_l\operatorname{div}_e W\|_\infty,\qquad
 K=1+\beta(1+L)+B
$$
with the sums over input links of the row. The divergence is the Riemannian divergence on the active sphere. For each spatial momentum $p$ put
$$
                     w_p=n^{-3}\widehat C(j,p).
$$
These are the contributions to $C(j,0)$, positive including after any restriction to positive transfer eigenvalue pairs.

Use ordinary unnormalized Wilson partitions $\mathcal Z$, including **identical** constants per face. Put $Z=\mathcal Z(n,n,n,n)$. In the time and first spatial coordinates let $Z_d$ have periods $(n,n),(j,-j)$, other two lengths $n$. Define
$$
 R={Z_d\over Z},\qquad D={\mathcal Z(j,2n,n,n)\over Z},\qquad
 H=1+\log R+\log(1+\log(D/R)).
$$
By isotropy either of the other spatial axes gives the same values. Then $1\le R\le D$, and for absolute $c,C>0$
$$
 \boxed{\quad
 w_p\le {C K\over n^4}
    \min\{1,\ R(1+\log(D/R)) e^{-c n|p|}\},\qquad
 C(j,0)\le C K\min\{n^{-1}, H^3/n^4\}.
 \quad}                                                            \tag{1}
$$
The bound on a pair subset uses domination by the full $w_p$. In particular for $h\ge0$
$$
        \sum_{|p|\ge h}w_p
          \le C K n^{-4} R(1+\log(D/R)) e^{-c n h/2}.             \tag{2}
$$
Here $|p|$ is maximum principal angle. For orientation, $D\le Z_{n/2}^2/Z_n$ in the positive ordinary transfer normalized by its Perron value on the $n^3$ spatial volume. The ratio $R$ in the exponential cost may be kept separately. Even the elementary cut estimate $\log D\le C\beta n^3$ costs only a logarithm in $H$ apart from $\log R$. To see the elementary estimate tile the ordinary cube and the $j$ by $2n$ rectangle by the same two $j$ by $n$ pieces and change only the boundary faces. For the transfer upper, read the doubled length as time, use $\operatorname{Tr} A^{2n}\le(\operatorname{Tr} A^n)^2$, then permute coordinates and divide by $Z$.

The main missing estimate in this comparison is on $R$, and the zero and smallest momenta still require more than (1) even if both ratios are bounded. The values in (1) are bounds with actual finite partition functions. We have no sublinear bound for $\log R$ at arbitrary fixed coupling here.

## 2. A spacetime estimate from unitary changes at every row

On any ordinary torus of sufficient widths for the support, for **all** real arrays $q_{t,x}$ and the translates $O_{t,x}$,
$$
  \boxed{\qquad E\exp\Big(\sum_{t,x} q_{t,x} O_{t,x}\Big)
               \le \exp\Big(C K\sum_{t,x}q_{t,x}^2\Big).\qquad}      \tag{3}
$$
This includes adjacent times, nonconstant arrays, and overlapping supports. On the skew torus of $Z_d$, presented as $j$ ordinary rows of spatial dimensions $(2n,n,n)$ closed with a spatial shift by $n$, multiply the right side by $D/R$. For that presentation use the actual translated links on closing the seam. In particular any linear combination with complex coefficients has squared second norm at most
$$
        C K(1+\log(D/R))\sum |q_{t,x}|^2                             \tag{4}
$$
there, by optimizing (3) on each real part and integrating the tail cut off at probability one. On an ordinary torus omit the logarithm. Here and below a negative coordinate on the cover uses the corresponding periodic or shifted representative.

**Proof.** At each row run the smooth vector field with components $q_{t,x}W_x$ on the translated active links, zero in the two other directions. At time parameter $u$ write the flow as $f_t^u$ with Haar Jacobian $J_t^u$. Evaluate each temporal step with its starting row replaced by $f_t^u X_t$ and its ending row by $f_{t+1}^{-u} X_{t+1}$. Include at every row the factor $(J_t^u J_t^{-u})^{1/2}$. At closure, shift the transformed initial row. Leave temporal links unchanged. In the logarithm of this integrand the derivative at zero is exactly $\sum q_{t,x} O_{t,x}$. The two Jacobian derivatives cancel. Spatial half weights are included on their respective sides.

The absolute second derivative at all $u$ is bounded by $C K\sum q_{t,x}^2$. Indeed speeds on the spheres are at most $|q_{t,x}|$. Ambient accelerations are bounded by
$$
 C q_{t,x}^2+C |q_{t,x}|\sum_y |q_{t,y}|\,\|\nabla_{e+y} W_x\|_\infty .
$$
Sum by $2|ab|\le a^2+b^2$ and translation of the derivative list. Face functions have bounded first and second derivatives with bounded incidence, also across the seam. For the log Jacobian, the first derivative is the divergence along the flow. Differentiating the sum of $q_{t,x}\operatorname{div}_{e+x} W_x$ there gives the identical estimate with the derivative list of the divergence. This gives the asserted constant with no count of times. Taylor at one bounds the transformed integral below by the desired exponential integral times $\exp(-C K\sum q^2)$.

After temporal integration each modified step is the usual positive transfer between unitary changes of variables on row Haar space. Indeed $h\mapsto\sqrt J\,h\circ f$ is unitary, and the two square roots are exactly the endpoint factors. This works on the full row even with a transfer kernel off the physical subspace. The closing translation is unitary as well. For $b$ time steps the trace of the product has modulus at most $\operatorname{Tr}T^b$ by Schatten Hölder with exponent $b$ on every step. This is the ordinary partition of that shape. Divide by the original partition. This proves (3)–(4).

In particular the raw spatial density of a single time current on the ordinary cube is bounded by $C K$ by the second-order expansion of (3) at zero against spatial Fourier sums. SG (1)'s time variance inequality now gives the first, flat, bound on $w_p$ in (1).

## 3. A weighted diagonal reflection

Write $S$ for swapping time $t$ and one spatial axis $x$, $J$ for time reversal, and $U,V$ for the unit translations in $t,x$. For real functions $A,B$ supported strictly in $0<t-x<j$ read the same formulas in this slab on both tori. Then
$$
 |E_{\rm ord}(SA) B|\le R
   \big(E_d (SA) A\big)^{1/2}\big(E_d (SB) B\big)^{1/2}.            \tag{5}
$$
The expectation $E_d$ uses $Z_d$. This is the diagonal seam calculation of [AD48 §2](adverse48.md). For clarity, cut at levels zero and $j$. Split each crossing plaquette using
$e^{\beta s\cdot t'}=e^{-\beta}E e^{\sqrt\beta N\cdot s}e^{\sqrt\beta N\cdot t'}$
for a private standard four-normal $N$ and ordered two-edge transporters $s,t'$ via the two corners off the plane. The endpoints are fixed under the reflection of the lifted plane. Keep tangential variables on the plane in common, splitting their weights equally. The two half integrals pair on these boundary data. On the ordinary torus the identification at $j$ has the tangential shift by $j$ in both coordinates, preserving the product boundary measure. Cauchy drops this shift in both squared norms, giving exactly the two identical halves of the $(n,n),(j,-j)$ lattice. Normalization gives (5) and $R\ge1$ on constants. Reading the latter torus along $t$ and dropping the closing unitary gives $R\le D$.

Choose the selected axis where $|p_x|=|p|>0$, and an integer $\ell$ a power of two with $\pi/2\le\ell|p_x|\le\pi$. Set $k=\lfloor n/(16\ell)\rfloor$ and
$$
  Q(U,V)={(1+U^\ell)(1-V^\ell)\over 2},\qquad
  m=\lfloor n/64\rfloor,\qquad a=n/4.
$$
Make a short average $F$ of $O$ at translates with all four indices between zero and $m-1$, weights $m^{-4}$, with spatial modulation by the phase for $p$. Use the cosine and sine averages separately and add their final inequalities. Thus the sum of their squared spatial multipliers at $p$ is at least $1/2$, by recombining into the complex average with the sign selecting $p$. For each real average put
$$
                 G=U^a Q(U,V)^k F .
$$
Both $G$ and $SJG$ fit strictly in the slab of (5). Indeed the positive displacements in either axis beyond the center are at most $m+k\ell$ plus the support radius and two links, giving both $0<t-x<j$ and $0<t+x<j$ on $G$. All displayed translates are read on the common lift without a periodic identification inside the support.

Take $A=SJG$, $B=G$. The left member is $|E_{\rm ord}(JG)G|$. The right squared pairings before their roots are $E_d (SJG)JG$ and $E_d(SG)G$. In the second one move all translations onto one side in the raw second norm. The modulus of the resulting polynomial multiplier at unitary frequencies $u,v$ is
$$
    |Q(u,v) Q(v,u)|^k
        =\left({|1-u^{2\ell}||1-v^{2\ell}|\over4}\right)^k\le1.
$$
For the first pairing use $U^{-1}$ for $U$ under $J$, giving $|Q(\bar u,v) Q(\bar v,u)|^k\le1$ too. The fixed translations have modulus one. Time reversal need not preserve $E_d$. Apply (4) separately to $F$ and the lifted $JF$, which uses just reversed times and a minus sign on the basic marks. The swap itself preserves $E_d$. Cauchy in raw norm in (5) therefore gives
$$
             |E_{\rm ord}(JG)G|\le C K R(1+\log(D/R)) n^{-4}.      \tag{6}
$$

## 4. Read the left side before taking the momentum sum

The ordinary pairing is positive. Resolve the two positive transfer eigenvalues and the spatial characters as in [OL188i §2](link188i.md) and SG §1. Before modulation and filtering, with center at $a$, the separation $2a=j$ gives the weight of each pair in $w_p$. A further time displacement $d$ of the right mark and reflected displacement of a left mark by $d'$ multiplies that pair by $z^{d+d'}$, where $z$ is the ratio of the eigenvalue on the inner arc to that on the outer arc. The sign from reflecting the odd mark cancels the skew sign. The separation stays strictly between two and $n-2$, so the transfer kernel at eigenvalue zero makes no contribution. Spatial displacements give conjugate phases at the two ends. Thus after summation each weight is multiplied by the squared modulus of the filter at $z,e^{ip_x}$ including the other two spatial phases.

At least half the weight at $p$ has $z\ge1$. In a joint eigenbasis closed under conjugation, exchanging the pair and conjugating both vectors preserves the momentum difference and squared entry by reality and skewness, and inverts $z$. One may choose such a basis by using real vectors on the real characters. On $z\ge1$ the time average has multiplier at least one and
$$
       |Q(z,e^{ip_x})|^{2k}\ge |1-e^{i\ell p_x}|^{2k}\ge2^k .
$$
The two spatial modulations retain at least half as above. Thus the sum of the left sides in (6) is at least $2^k w_p/4$. Since $k\ge n|p|/(16\pi)-1$ this proves (1)'s per-mode estimate. For $p=0$ the flat bound suffices.

The number of modes with $l\le n|p|<l+1$ is at most $C(1+l)^2$. Summing the exponential with half its exponent reserved gives (2). Summing the flat bound through $n|p|\le 2H/c$ and (2) thereafter proves the cubic cost in (1). Summing the flat bound everywhere gives the other bound. The same argument works for a different fixed orientation of the active link without changing the maximizing momentum axis.

## 5. Failed cancellation and scope

One temptation is to exponentiate a sum of translated pairings in (5), hoping to divide the log partition price over the centers while retaining the polynomial cancellation. There is a specific error in doing this by pointwise summation by parts. If $G_{b,d}$ is a translated time average with a spatial difference, $SG_{b,d}$ uses the values of the swapped mark at physical locations $(d,b)$. Its difference is **still** in the parameter $d$ and its average in the parameter $b$. Moving a $d$ difference from $G_{b,d}$ onto $SG_{b,d}$ differentiates another difference. It gives no inverse averaging length. For instance arrays of the form $X(b,d)=(-1)^d$, $Y(d,b)=(-1)^d$ survive every time average in $b$ with their full alternating differences in $d$. Cancellation in §3 uses translation invariance of a single raw expectation after taking the two half norms. That argument does not bound the exponential of a sum of products by the same multiplier norm.

The earlier [CE43 §2](cone43.md) bounds high derivatives by complex shifts in the two diagonal directions with cost $Z_{n/2}^2/Z_n$. [MA53 §1](match53.md) uses reciprocal multipliers on an infinite law. [OR147i §3](turn147i.md) inserts rotations at two cuts. Search also covered the diagonal seam, opposite plane, translated closures, spacetime score estimates, flows and Haar Jacobians. Here (3) uses real unitary row changes throughout the time circle, and (5)–(6) use a finite polynomial and averaging on the unshifted diagonal double. No uniform heat bound has been substituted. Neither a weighted exponential inside the smallest momentum window nor a nontrivial continuum matching follows. Independent review pending.
