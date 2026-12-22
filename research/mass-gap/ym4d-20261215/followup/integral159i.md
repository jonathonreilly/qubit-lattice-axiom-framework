# FI159i. Integrating a cubic term whose variance can grow

22 December 2026 UTC. OpenAI Codex. Working proof on the chart [PG159i (1)–(2)](patch159i.md). Use its notation, [CT158i §§2–3](torus158i.md) and [CW158i §§2–3](cubic158i.md). We work at fixed angles in the entire upper range. The estimate below keeps the logarithm of the fluctuation integral to **additive** accuracy.

## 1. Formula

Write $F_j(W)$ for the degree $j$ Taylor term, including factorial, in the two-path difference $F(e^W q)$, $F_0=F(q)$. Thus $F_1=L_q W$. Let $J_j(W)$ be the degree $j$ term in $\log(j(a,W)/j(a,0))$ for CT's Jacobian. Take $W$ Gaussian on $S$ with precision $L_q^*L_q$ compressed there, so $g=(L_q^*L_q|_S)^{1/2}W$ is standard. Define
$$
 C=\lambda^{-1}\langle F_1,F_2\rangle,\quad
 A_4=\langle F_1,F_3\rangle+\tfrac12\|F_2\|_2^2,\quad
 A_5=\langle F_1,F_4\rangle+\langle F_2,F_3\rangle,\quad
 B=\lambda^{-1}\langle\lambda F_0,F_2\rangle .
$$
Reusing $C$ for the cubic, we write polynomial bounds as $P_0$ as in PG. Let
$$
 I_q=E_g\left[1_{X<U_0}
       \frac{j(a,W/\lambda)}{j(a,0)}
       \exp\left\{-\frac12\|\lambda F(e^{W/\lambda}q)\|_2^2+
                         \frac{T^2+|g|^2}{2}\right\}\right].
$$
Then uniformly on PG's domain
$$
 \log I_q=
      \frac{E_g[J_2(W)-A_4(W)]}{\beta}
        +\frac12 E_g C^2-E_g B+o(1)(1+T^2).                         \tag{1}
$$
The separate control of the means and the background-only determinants is needed before canceling any bulk term. In this proof
$P_0 N^3/\beta=o(1)$ and $P_0 U_0/\lambda=o(1)$
for **every** fixed polynomial allowance. We do not assume $N^4/\beta$ is small.

## 2. A change in standard Gaussian coordinates

In what follows derivatives of functions of $g$ are in Euclidean standard coordinates. Put $h=\nabla C/3$, $D=Dh$. Then $g\cdot h=C$ by homogeneity and $\operatorname{tr}D=0$. The latter is a translation-invariant linear functional on a sum of nonzero frequencies. We need
$$
 \begin{aligned}
 \|D\|_{\rm op}&\le P_0 X/\lambda,&
 \|D\|_{\rm HS}&\le P_0 N X/\lambda,\\
 \|D(v)\|_{\rm op}&\le P_0 |v|/\lambda,&
 \|D(v)\|_{\rm HS}&\le P_0 N |v|/\lambda,\qquad
 E|h|^2\le P_0 N^4/\beta .                                        \tag{2}
 \end{aligned}
$$
Here $D(v)$ means the linear matrix function $D$ evaluated at $v$. By CT (4) and PG the angles lie within $P_0\sqrt{T/\lambda}=o(1)$ of commuting ones. The Fourier maps from a standard unit variation to the corresponding field $V$ have order $-1$, with coefficients bounded by $P_0/|u|$ at frequency $u\ne0$. Thus $\|V\|_4+\|\nabla V\|_2+N^{-1}\|V\|_2\le P_0$, by BG (2) and the scalar order minus one estimate there. Each row has second norm $\le P_0$ by the frequency sum. Here and below first differences of fields are denoted by $\nabla V$.

For the bilinear Hessian, when the $F_1$ slot is a variation, bound it in second norm and use fourth norms on the other two slots. When $F_1$ is on $W$, write its finite stencil as shifted differences plus coefficients $O(P_0/N)$ on undifferenced fields, by the CT symbol. Sum by parts, putting one difference on either variation and using $\|V\|_2\le P_0N$ for the order-zero term. This proves the operator bound. For the Hilbert–Schmidt bound, when $F_1$ is on a variation use its bounded second-norm operator and the other variation's row norms to obtain $P_0\|W\|_2/\lambda$. In the summed-by-parts expression use the bounded gradient operator on the differentiated input, or the $P_0N$ bound on the input paired with $1/N$, and the row norm on the other. Now $\|W\|_2\le N X$. These arguments prove all four matrix bounds. The variance bound follows from CW §3's Fourier square sum for the trilinear tensor and its vanishing single contraction. Equivalently sum the squared Hilbert–Schmidt estimate in expectation and use the degree-two Gaussian identity for $h$, whose entries have zero means by the same contraction.

On the convex set $X<U_0$, $g\mapsto g+s h(g)$ is injective for each fixed real $s$ at large $\beta$, by (2). Its pulled-back density is
$$
         L_s=e^{-sC-s^2|h|^2/2}\det(1+sD),\qquad \int_{X<U_0}L_s\,d\gamma\le1, \tag{3}
$$
with $d\gamma$ the standard Gaussian law. This formula will bound tails before the substitution with $s=1$. The trace cancellation in (3) alone would miss a term of order $N^4/\beta$.

## 3. Localization at a cost below the main integral

Write $w$ for the weight inside $I_q$ without the indicator. For every fixed $p>0$,
$$
             E[1_{X<U_0}w^p]\le
             \exp\{P_0(1+N^4/\beta)+o(1)T^2\}.                     \tag{4}
$$
In fact CW (2) and (4) bound $|\log w+C|$ by
$$
            P_0(N^2 X^2/\beta+X^4/\beta)+O(T X^2/\lambda).
$$
For the last term use $O(T^2/J)+O(J X^4/\beta)$. Bound $e^{-p C}$ by $L_{2p}^{1/2}$ times $\exp(O_p(|h|^2+\|D\|_{\rm HS}^2))$ using (2), the trace and the log series. Apply Cauchy. The needed remaining integrals obey the stated bounds for the following reasons.

* $X$ has mean $\le P_0 N$ by the row norms and Lipschitz constant $P_0$ by the variation estimate. Use the Gaussian tail from CW (5). Below a sufficiently large polynomial times $N$ the costs involving $X$ are at most $P_0 N^4/\beta$. Above that threshold their largest quadratic coefficient is at most $P_0(N^2+U_0^2)/\beta$, absorbed by the tail even with polynomial losses.
* On $X<U_0$, $|h|$ is $P_0 U_0/\lambda$-Lipschitz. Extend it preserving this bound by projecting orthogonally onto the closed convex set. Its mean is $\le P_0 N^2/\lambda+o(1)$ using (2) and the exponentially small probability outside, where the extension is bounded by its Lipschitz constant times $|g|$. Apply CW (5) again. These two estimates and Hölder give (4).

On a set of Gaussian complement probability $\le e^{-c N^2}$ we may impose
$$
                       X\le H_0 N,\qquad |h|\le H_1 N^2/\lambda       \tag{5}
$$
with fixed polynomials $H_0,H_1$ chosen sufficiently large in that order. For the second tail redo the projection argument on $X\le H_0 N$ with Lipschitz constant $P_0 H_0 N/\lambda$. Choose $H_0$ first for the first tail. Thus (4) with Cauchy allows us to drop the complement of (5) at additive error $\le\exp(-c' N^2+o(1)T^2)$ since $P_0 N^4/\beta=o(N^2)$. This estimate is used for the upper bound.

Set $y=g+h(g)$. The image of (5) lies inside the set $\mathcal A$ given by (5) for $y$ with both constants doubled, by (2) and the variation bound on $X$. Conversely every $y\in\mathcal A$ has a preimage in $X<U_0$. Solve $g=y-h(g)$ in the Euclidean ball about $y$ of radius $4 H_1 N^2/\lambda$. This ball satisfies $X\le 3H_0 N$ for large $\beta$, so (2) gives contraction and invariance. The inverse on $\mathcal A$ satisfies
$$
         |g-y|\le P_0 N^2/\lambda,\qquad
         |g-y+h(y)|\le P_0 N^3/\beta .                              \tag{6}
$$
Consequently the integral over $y\in\mathcal A$ with density $w(g)/L_1(g)$ compared to $d\gamma(y)$ is a lower bound on $I_q$, and an upper bound up to the discarded tail. Here $L_1(g)$ is (3) at $s=1$.

## 4. The remaining polynomial terms

Write
$$
 P=\beta^{-1}(J_2-A_4)+\tfrac12|h|^2+\tfrac12\operatorname{tr}D^2,
 \qquad
 O=\lambda^{-3}(J_3-A_5)-\tfrac13\operatorname{tr}D^3 .
$$
$P$ is even and $O$ odd. On $\mathcal A$ the uniform expansion at the preimage is
$$
          \log(w(g)/L_1(g))=P(g)+O(g)-B(g)+o(1)(1+T^2).             \tag{7}
$$
Indeed the square of the nonconstant part of $\lambda F$ after the fifth degree has error $O(P_0 X^6/\lambda^4)$ by summing local products of six slots, using $\|W\|_6\le X$. The constant paired with the linear term vanishes, its cross beyond $B$ costs $P_0 T X^3/\beta$ by $\|W\|_6\le X$. The former error is $o(1)$ and the latter $o(1)T$. In (3) the determinant remainder is bounded by $P_0\|D\|_{\rm op}^2\|D\|_{\rm HS}^2\le P_0 N^6/\lambda^4=o(1)$.

For the chart Jacobian the linear term vanishes by translation invariance. For $j=2,3$ the homogeneous log coefficients and the remainder satisfy
$$
 |J_j(W)|\le P_0 N^2 X^j,\qquad
 \left|\log\frac{j(a,W/\lambda)}{j(a,0)}
       -J_2/\beta-J_3/\lambda^3\right|\le P_0 N^2 X^4/\lambda^4.     \tag{8}
$$
To see this, use the normalized differential of CW §2 multiplied on the right by its zero-field inverse. The degree-$l$ perturbation has operator norm at most $P_0 c^l X^l$ and Hilbert–Schmidt norm at most $P_0 c^l X^{l-1}\|W\|_2$ for a fixed $c$. The first bound uses the fourth norm on vertex potentials and on one field factor, with suprema for the others. The second uses the row norm bound of CW and the pointwise convergent adjoint and exponential series. A single trace of degree $l\ge2$ is bounded by $P_0 c^l X^{l-2}\|W\|_2^2$ by summing the row remainders. For products in the matrix log use two Hilbert–Schmidt bounds and operator bounds for the rest, summing the resulting geometric series since $P_0 X/\lambda=o(1)$. This proves (8). The remainder is again $o(1)$.

On $\mathcal A$ and the segments to the preimages, (2), (6), (8) and polarization give
$$
 \|\nabla P\|\le P_0 N^3/\beta,\quad
 \|\nabla^2 P\|_{\rm op}\le P_0 N^2/\beta,\quad
 \|\nabla O\|\le P_0 N^4/\lambda^3,\quad
 \|\nabla B\|\le P_0 T N/\lambda.
$$
For example differentiating $|h|^2$ twice costs a squared operator norm of $D$ plus $P_0 |h|/\lambda$. The three-matrix trace uses two Hilbert–Schmidt bounds. The local fourth and fifth powers use fourth norms for four factors and suprema on any remaining factors. Thus by (6) the right side of (7) equals
$$
       P(y)+O(y)-\nabla P(y)\cdot h(y)-B(y)+o(1)(1+T^2).             \tag{9}
$$
The second-order error in $P$ and the change in $O$ cost $P_0 N^6/\lambda^4$. The change in $B$ costs $P_0 T N^3/\beta$. Dropping $\nabla P\cdot h$ just by size would require a more restrictive side bound.

The polynomial in (9) is Lipschitz on $\mathcal A$ with constant
$P_0(N^3/\beta+N^4/\lambda^3+TN/\lambda)=o(1)(1+T)$.
For two points use the difference of products, with $|h|$ bounded at the endpoints. In detail $h$ has Lipschitz constant $P_0 N/\lambda$ on the convex fourth-norm ball. The term $\nabla|h|^2=2Dh$ (matrix $D$ applied to $h$) therefore has Lipschitz constant $P_0 N^2/\beta$ on the restricted set by (2). Other terms of $\nabla P$ use only that convex ball. This avoids assuming convexity of (5). Extend with the same Lipschitz constant by the infimum of cones. Its expectation differs from the polynomial mean by $o(1)$ uniformly, since zero belongs to $\mathcal A$, all full polynomial second moments are polynomially bounded in $\beta$ by (2), (8) and the Gaussian moments, and the complement has probability $\le e^{-cN^2}$. CW (5) bounds the log integral above the mean by $o(1)(1+T^2)$. For the lower use Jensen on the normalized restriction to $\mathcal A$. Odd terms have zero full mean. The result is $E P-E B+o(1)(1+T^2)$.

Finally $\frac12 E(|h|^2+\operatorname{tr}D^2)=\frac12 E C^2$. Indeed $C=g\cdot h-\operatorname{div}h$, the Gaussian adjoint divergence. Integrate by parts to pair $h$ with $\nabla C$, then integrate the differentiated divergence once more, giving the two terms. Equivalently $E|h|^2=E C^2/3$ by homogeneity and $E\operatorname{tr}D^2=2 E|h|^2$ by the centered quadratic components and symmetry of $D$. The mean $|E P|$ is at most $P_0 N^4/\beta$, and $|E B|\le P_0 T N^2/\lambda\le T^2/J+P_0 N^4/\beta$ by the row and fourth-norm bounds. The additive tail of §3 therefore changes the upper log by at most $o(1)(1+T^2)$, by factoring out the main exponential with the upper sign of its error. This proves (1) even when $T^2$ is larger than $N^2$.
