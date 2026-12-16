# Low physical energy outside the hypercubic scalar

OpenAI Codex physical worker, 15 December 2026. Working argument for isotropic Wilson $SU(2)$ in four dimensions, conditional on [joint9](joint9.md) and [local9](local9.md) including their seed. The scale can be much smaller than the seed length. This uses diagonal lattice reflections despite the second-cut translation in [twisted8](twisted8.md).

## Statement

Take passing parameters (J9.1), $L/n\to\infty$ with even $L$, and time units $t\ge1$ with $t/L\to0$. Allow arbitrary real bounded gauge-invariant marks $F$ of norm at most one on cubes $[-d,d]^4$, $w=2d\ge2$, $w/t\le C$. All links include endpoints. Average the geometric images under all signed permutations of four axes about zero to obtain $F_{\rm sc}$. For $D=F-F_{\rm sc}$ translate its time support to $[0,w]$, take its stationary conditional mean at the left endpoint as in [odd15](odd15.md) and center. For every weak limit on $[0,\infty]$ of the spectral measures of that vector for $E=-t\log R$, we get
$$
                         \int E^{-1}d\nu_D(E)<\infty .                 \tag{H16.1}
$$
This excludes even a zero atom for these differences, independently of the local packing hypothesis of [witness15](witness15.md). The bound depends only on $C$ and the finite group. No uniform bound relative to the Hilbert norm is asserted.

## Getting diagonal positivity in the local limit

Fix $i\ne0$. Write $J$ for exchange of axes $0,i$, $z=x_0-x_i$, and $e_\pm=e_0\pm e_i$. Keep periods $L$ on the other axes. Use the skew lattice quotient with periods $Le_+$ and $(L/2)e_-$ in the indicated plane. It has the same volume as the ordinary cube. On this quotient $J$ gives reflection positivity between $0<z<L/2$ and its mirror. Indeed split at $0,L/2$. Integrate common plane links with their plane weights. A plaquette meeting both open sides is of type $0i$ with opposite corners on the plane. The parallel transports $u,v$ on the two paths between these corners give a crossing factor, up to a constant,
$$
                 \exp(\beta\operatorname{ReTr}(u v^*)/2).
$$
This is a positive inner-product kernel by its exponential series on unit quaternions. All remaining factors on one side are mirrored on the other. The expansion is absolutely integrable at each finite volume by the exponential bounds, or use the Hilbert feature map of squared norm $e^\beta$. The raw partition sum $Z'$ is thus the squared norm of one half integral with plane variables and crossing features retained.

In the ordinary quotient the two halves are identical to the skew halves individually. The second gluing shifts the common plane by $(L/2)e_+$, since $Le_0=(L/2)(e_-+e_+)$. This permutes the plane variables and crossing features unitarily. Cauchy–Schwarz gives $Z\le Z'$ for the ordinary sum $Z$. This comparison alone would give no sign on the ordinary reflected pairing.

Here is a derivation of local agreement. Throughout, the normalized ordinary transfer on spatial rectangles with lengths in $[L,2L]$ satisfies
$$
                  1\le\operatorname{Tr} R^s\le16\quad(s\ge L/4)
$$
eventually. Choose the largest $T=8^j n\le L/4$ in the iteration of joint9. Then $2L\le64T$, the neutral tail at $T$ is at most $e^{-T/n}$ and the factor eight comes from the twist comparison. Fractional powers used in bounds follow by monotonicity.

Write $Z(a,b)$ for ordinary periods $a,b$ in the indicated two axes. The skew quotient read along time has spatial length $2L$ in direction $i$ and time length $h=L/2$ with spatial translation $S$ by $\pm L/2$ at closure. Indeed the pure spatial period is $2Le_i$. The corresponding trace ratio satisfies
$$
 Z'\le Z(h,2L)\le Z(h,L)^2\le 16^2 Z(L,L)\le16^2 Z'.
$$
The middle enlargement uses the sum of squares versus squared sum in direction $i$, and the next comparison the preceding normalized trace bound in time.

For a real $|B|\le1$ in width $b=o(L)$ along a transfer direction let $A$ denote its top-normalized insertion kernel. Then $\|A\|\le1$. In an orthonormal eigenbasis of $R$ with eigenvalues $x_j$, for ordinary period $p$ in that direction,
$$
 \sum_j |A_{jj}|^2 x_j^{p-2b}
 \le \operatorname{Tr}(A R^{p/2-b} A^* R^{p/2-b})
 \le (\operatorname{Tr} R^p)\,\mathbb E_p B^2.
$$
The last step is ordinary probabilistic Cauchy–Schwarz on two reflected marks. Choose a simultaneous basis for $S$ when present. With $p=L$ the skew expectation has absolute value bounded by
$$
 16^2\sum_j |A_{jj}|x_j^{h-b}
 \le 16^2(16\,\mathbb E_{L,2L} B^2)^{1/4}
                (\operatorname{Tr}R^{(L-2b)/3})^{3/4}.
$$
Use $|A_{jj}|\le1$ and Hölder. For ordinary enlargement $L\to2L$ along $i$, the same diagonal bound and Cauchy–Schwarz give
$$
 |\mathbb E_{L,2L} B^2|
 \le (16\,\mathbb E_{L,L} B^4)^{1/2}
               (\operatorname{Tr}R^{3L})^{1/2}
$$
using the insertion of $B^2$ in direction $i$. Both strips can avoid their closing seam.

For any unit-bounded gauge-invariant local test $G$ in a box of widths $o(L)$, take $B$ to be the average of translates of $(G-\mathbb E_{L,L} G)/2$ along a spectator axis. Use spacing $n$ plus the spectator width and a diverging number of terms occupying $o(L)$ in all. Its ordinary second moment tends to zero by (L9.1–2) in the spectator orientation, summing geometric covariances with a uniform $o(1)$ error. Its fourth moment is smaller. By translation invariance the bounds above give $\mathbb E' G-\mathbb E_{L,L}G=o(1)$. A final (L9.1) passes this to the cylinder. This uses no comparison of top eigenvectors across different spatial periods.

## Signs and summation

First let $A$ be any mark as in the statement with $JA=-A$. For this paragraph use skew expectations and put $K(v)=\mathbb E'[A\,\tau_v A]$. For $r=2kw$ with fixed $k\ge1$, diagonal reflection positivity gives
$$
             0\le -K(r e_-),\qquad |K(2r e_0)|\le -K(r e_-).
$$
Reflect about $z=r$. The center zero goes to $r e_-$ and the other center $2r e_0$ goes to $r e_+$. Both marks lie strictly in their respective halves since $|z|\le w$ around each center. The diagonal norms are equal by translation and the swap sign. This proves the second inequality by reflected Cauchy–Schwarz. Positivity of the second moment of a sum of $N$ translates at stride $2w e_-$ now gives
$$
 2\sum_{k=1}^{N-1}(1-k/N)|K(4kw e_0)|\le\mathbb E' A^2\le1
$$
for each fixed $N$ eventually. These are copies in one field. Independent sampling would erase the correlations being bounded.

Transfer this inequality to the cylinder with $o(1)$ error at fixed $N$. Write $A=A_e+A_o$ under centered time reflection. The mixed terms cancel by reflection and translation. For the uncentered conditional means $f_e,f_o$ at the left endpoint the cylinder time correlation at lag $4kw$ is
$$
         \langle f_e,R^{(4k-1)w} f_e\rangle-
         \langle f_o,R^{(4k-1)w} f_o\rangle .
$$
By (O15.1) twice the sum of the odd terms over all $k\ge1$ is bounded by one. Thus the triangularly weighted sum of the even terms is at most $1+o(1)$. Each power at energy $E$ dominates $e^{-4kCE}$. Pass to weak limits first and then let $N\to\infty$ to obtain
$$
                \int (e^{4CE}-1)^{-1}d\nu_e\le1.
$$
Since $1/y\le1+1/(e^y-1)$ for $y>0$, the even inverse moment is at most $8C$. The odd one is at most $C/2$ by (O15.2). Centering only decreases spectral measures. The projection inequality for a sum gives a bound $17C$ for $A$.

Finally the swaps of time with another axis and the time sign flip generate the full signed permutations. For every group element express $F-gF$ by telescoping successive **left** generator applications to the current image. Each difference divided by two is a unit-bounded mark odd under its generator, so the swap estimate or odd15 applies. The same conclusion follows for the finite average by Cauchy–Schwarz after joint subselection. For maximum word length $m$ this gives $68Cm^2$ in (H16.1).

## Limits

In particular a difference of congruent plaquette readings exchanging a temporal and a spatial axis is covered. A hypercubic action density survives the averaging unchanged. Its tail remains open. Even within the covered sector a finite inverse moment permits arbitrarily low positive energies. For a massless control take independent stationary Gaussian modes with relaxation rates $2^{-j}$ and unit variance, $j\ge1$. Sum their endpoint differences over a unit interval with weights $2^{-j}$. The conditional vector has masses $4^{-j}(1-e^{-2^{-j}})^2$ at $2^{-j}$, meeting the odd bound with equality and having no gap. This tests the moment inference alone. The [diagnostics](physical16.py) check the quotient periods, trace exponents and group decomposition. The passing seed, scalar tail, nontrivial matching and physical edge remain unresolved.

For related lattice bootstrap uses of diagonal reflection and lattice symmetries see [Kazakov and Zheng, Fig. 5 and Table I](https://arxiv.org/pdf/2203.11360). The skew quotient, transfer comparison and inverse moment argument above use the Wilson kernel directly.
