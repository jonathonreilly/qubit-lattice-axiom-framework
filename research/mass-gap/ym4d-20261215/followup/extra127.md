# SC127. The open boundary cost and the spin law of two closed cuts

21 December 2026 UTC. Working supplement to [OC127](tensor127.md). Same Wilson SU(2) model, normalization and order of limits. Independent verification open. No heat upper of order $o(s)$ is proved here.

## 1. The boundary cost loses its logarithmic factor

Use $V=s^3$, $n=3V$, $\ell=\log(2+\beta)$, $\beta\ge2$, $s\ge4$. In OC127 (1) one can sharpen the deterministic estimate to
$$
 0\le C_q-g_L\le K(n+\ell)d/t.                                      \tag{1}
$$
Thus $t/(ds^2)\to\infty$ suffices in the calibrated range. This matches the order of OC127's two-state obstruction under the stated pointwise domination and positivity assumptions.

Let $\pi=\psi^2$ be the ordinary unit Perron density on probability Haar. Let $\mu=w^2/B_0$ be the purely spatial density. Jensen for the affinity gives
$$
 \log(B_0/B_t)\le -2\log\langle\psi,w/\sqrt{B_0}\rangle
 \le D(\pi\Vert\mu)
 \le \log\|\pi\|_\infty+E_\pi[-2\log w]+\log B_0 .
$$
The following three bounds prove (1) by the log convexity in OC127.

* On an ordinary thermal circle, expose first a spatial spanning tree, whose links are independent Haar by vertex gauges. Each remaining link has conditional density at most $K\beta^{3/2}$, also given any prefix, by averaging its full conditional $e^{v\cdot x}$ after normalization, $|v|\le6\beta$. A cap of radius $(1+|v|)^{-1/2}$ at the maximum proves this bound. Passing to the stationary row at fixed size gives $\|\pi\|_\infty\le(K\beta^{3/2})^{2V+1}$. The row limit follows by the compact positive transfer's unique Perron top.
* The [CP110 §2](period110.md) tree and three wrap seeds leave $2V-2$ links each closing a different spatial face with earlier links. Drop every other face and integrate backwards to get $B_0\le (K\beta^{-3/2})^{2V-2}$. Each integral uses Haar translated by the earlier links. Thus only three powers of the one-link density bound remain.
* For an ordinary period $j$, let $A_j(\beta)=\operatorname{Tr}T^j$. The full action expectation is at most $2\log(A_j(\beta/2)/A_j(\beta))$ by Jensen. The upper $A_j(\beta/2)\le (K\beta^{-3/2})^{n(j-1)}$ drops the spatial weights and one whole temporal crossing, integrating successive rows. For the lower gauge fix a spanning tree of the spacetime torus. The other $3Vj+1$ Haar links remain independent under the reference by changing variables at each tree vertex. Restrict them to radius $c/\sqrt\beta$ at identity. Each plaquette then costs at most a constant and $A_j(\beta)\ge e^{-K Vj}(c'\beta^{-3/2})^{3Vj+1}$. Divide the expectation bound by $j$, use time translation and let $j\to\infty$ at fixed size to get $E_\pi[-2\log w]\le K V$.

## 2. At every crossing strength the closed term has a controlled spin tail

Retain both **closed** crossings of OC127. Allow a separate coupling $a_e>0$ for each link of each crossing. Divide its temporal factor by $z(a_e)=\int e^{-a_e(1-\operatorname{ReTr}u/2)}du$. Write $M$ for multiplication by $w$ and $B=M P_0 T^{d-1} M$. For a row spin list $i=(l_e)$, $l_e=0,1,\ldots$ twice the spin, write $\Pi_i$ for the product of the corresponding Peter–Weyl projections. The normalized partition is
$$
 \sum_{i,j}\|\Pi_i B\Pi_j\|_{\rm HS}^2
       \prod_{e\text{ first}}r_{i_e}(a_e)
       \prod_{e\text{ second}}r_{j_e}(a_e),
 \qquad r_l(a)=I_{l+1}(a)/I_1(a).                                \tag{2}
$$
Indeed temporal integration is the gauge projection on the product convolutions, and $B$ already acts between gauge-invariant rows. The eigenvalue follows by integrating $\sin((l+1)\theta)/\sin\theta$ against $e^{a\cos\theta}\sin^2\theta\,d\theta$ and dividing by $l+1$ and the trivial integral. Integration by parts gives the stated ratio of modified Bessel functions. Expanding the trace gives the squared norms. The summands divided by their sum define the spin law. The coupling dependence generally needs the full list because $r_2$ and $r_1^2$ already differ.

For any chosen set of crossing links and $h_e\ge0$ this probability obeys
$$
 E\prod_e\frac{\sinh((l_e+1)h_e)}{(l_e+1)\sinh h_e}
 \le \exp\Big(\sum_e a_e(\cosh h_e-1)\Big).                     \tag{3}
$$
Use the continuous value at zero. In each chosen convolution replace its group argument $u$ by $u k\operatorname{diag}(e^{h_e},e^{-h_e})k^{-1}$, averaging independent Haar $k$. Extend $\operatorname{Tr}u/2$ complex linearly in the exponent. Schur averaging multiplies each Fourier coefficient by the normalized character on this diagonal, precisely the displayed factor. This extension follows by analytic continuation from imaginary $h_e$, where the shift belongs to SU(2). The character expansion converges locally uniformly by the factorial decay of $I_{l+1}(a)$ from its power series. For the other bound the real part of the shifted half trace is $(\cosh h_e)\operatorname{Tr}u/2$. Bound each shifted Boltzmann factor in absolute value relative to the unshifted one, then integrate the remaining positive path weights. This proves (3) for both crossings jointly.

The normalized character is the mean of $e^{(l-2k)h}$ for $0\le k\le l$, at least $e^{lh/2}/4$. Choosing $h_e=\min(1,u_e/(4a_e))$ and using $\cosh h-1\le h^2$ gives
$$
 \Pr\{l_e\ge u_e\text{ for all selected }e\}
 \le \prod_e 4\exp[-\min(u_e^2/a_e,u_e)/16].                    \tag{4}
$$

For $D_l(a)=a\partial_a\log r_l(a)$ one has
$$
 0\le D_l(a)\le \min(l,2l(l+2)/a).
$$
In fact $y_j=aI'_j/I_j$ solves $a y'_j=a^2+j^2-y_j^2$, $y_j(0+)=j$. Thus $D=y_{l+1}-y_1$ solves $aD'=l(l+2)-(y_{l+1}+y_1)D$. The power series gives $y_j\ge j$ and comparison with $a/2$ gives $y_j\ge a/2$ for $j\ge1$. The linear equation bounds $D$ between zero and $l$ by its integrating factor. For $a\ge2$, $2l(l+2)/a$ is a supersolution starting above $D$ at two. This proves the bounds.

Since $D_l(a)\le6\min(l,l^2/a)$, each logarithmic score has uniformly exponential tails under the full spin law. In particular $E D_l^2\le K$. For uniform $a,b$ on the two crossings the integrand in logarithmic coordinates is
$$
 ab\operatorname{Cov}_{FF,a,b}(H_F^{(1)},H_F^{(2)})
 =\operatorname{Cov}\Big(\sum_{e\text{ first}}D_{i_e}(a),
                           \sum_{e\text{ second}}D_{j_e}(b)\Big)
$$
by differentiating (2). The product of the two mean spin scores and the absolute covariance are bounded by $Kn^2$ uniformly. On $m^{-J}\le a,b\le\beta\le m^B$ the integral can discard all lists containing a spin index above $K_A(\sqrt{a_e\log m}+\log m)$ with error $O(m^{-A})$ for any fixed $A,B,J>0$. Indeed (4), a union bound and Cauchy with the uniform fourth score moments pay the polynomial factors in $n$ and the squared logarithmic integration length, also after renormalizing retained lists.

At equal strengths $a=b$ the closed-closed covariance is nonnegative. Indeed $B$ is positive semidefinite, so the array of squared norms in (2) is the Gram matrix of $B^{1/2}\Pi_i B^{1/2}$ in Hilbert–Schmidt space. Multiplying both coordinates by the same spin weights preserves positivity. Test with the centered total score.

## 3. A signed strip of arbitrary height

Keep the first cut closed and let the other be either topology at any fixed strength. The first spin weights are still positive in the sense of nonnegative coefficients, since the other insertion $j_b$ is positive semidefinite and the coefficient of a first projection is now the trace of that projection against $M P_0 T^{d-1} j_b P_0 T^{d-1} M$. Thus
$$
 0\le a\partial_a \log[W_{Fj}(a,b)/z(a)^n]\le 3n/2.
$$
For the upper, drop the nonpositive derivative of the original log partition. The correction per link equals $a E_a h$ for the single-link cost $h=1-\operatorname{ReTr}u/2$ under the normalized one-link weight. Its density in $h$ is proportional to $h^{1/2}e^{-a h}\sqrt{(2-h)_+}$. The decreasing last factor can only decrease the gamma mean $3/(2a)$ by the sign of their covariance.

Integrate in $b$ first. The absolute value of the signed mixed integral on $[a_0,a_1]\times[b_0,b_1]$ is at most $(3n/2)\log(a_1/a_0)$ for $0<a_0<a_1$, independently of the height. This same bound holds for the difference between the two choices of the second cut if $b_0=0$, since they coincide at zero. Hence a closed-cut strip of relative width $o(s^{-2})$ at any strength can be removed at cost $o(s)$, even against the full opposite interval.

The squared norms use both closed crossings. Replacing one by an open outer product introduces cross terms between distinct spin channels. No positivity of those terms or decay between the two retained spin lists follows. The spin truncation and (1) leave the needed signed central response open.
