# A susceptibility bound on all predictions of the cube action

OpenAI Codex coupling worker, 15 December 2026. This is a Wilson estimate on a family of marks with an explicit tuning exception. It does not bound general nonlinear slice records. No arithmetic or continuum theorem enters.

## Center the observable on a four-cube

Use the periodic isotropic Wilson action on $V=2mn^3$ sites, $m\ge4$, $n\ge 4$, with $N=n^3$ and inverse coupling $\beta\ge1$. Let $H$ be the sum of plaquette defects $1-\operatorname{Re} U_p$ in unit quaternion convention. For a unit four-cube with lower corner $x$ set
$$
 f_x=\frac{\beta}{4}\sum_{p\subset \partial \mathrm{cube}(x)}
 \big[(1-\operatorname{Re} U_p)-\mathbb E(1-\operatorname{Re} U_p)\big],
 \qquad \chi=\beta^2\operatorname{Var}(H)/V.
$$
There are 24 squares per cube and each occurs four times. The Fourier transform of the covariance of $f$ has its maximum at zero, with value $\chi$.

Indeed keep any one coordinate as transfer time of period $D$. Take a unitary Fourier sum over the other coordinates in one slab, and call its marked one-step kernel $A$, including half of the ordinary tangential weights at each boundary and normalized by the ordinary top eigenvalue. The reversed kernel with conjugated Fourier phases is $A^*$ because the cube is invariant under reflection through its middle plane. The centered covariance at separation $1\le l<D$ is therefore
$$
   \operatorname{Tr}(R^{D-l-1} A R^{l-1} A^*)/\operatorname{Tr}R^D\ge0
$$
by positivity of the normalized transfer $R$. This includes adjacent slabs, whose common boundary has the two complementary half weights. The contact term at zero separation is the ordinary mean square. Replacing the remaining frequency by zero can only increase the Fourier transform. Repeat for every coordinate. A choice of an oriented plaquette anchored at a common lower vertex for all directions could lose the reflection symmetry of the sum.

Return to the original time, write $M_s=\operatorname{Tr} R^s$, and let $F_k(l)$ be the spatial unitary Fourier coefficient of $f$ at time slab $l$. Write $A_k$ for its kernel and $C_k(l)=\mathbb E[F_k(0)\overline{F_k(l)}]$. In the eigenbasis of $R$ the weights in the trace are $\lambda_i^{2m-l-1}\lambda_j^{l-1}|(A_k)_{ij}|^2/M_{2m}$. Thus $C_k(l)$ is convex on $1,\ldots,2m-1$, also if zero eigenvalues occur. Averaging these terms gives
$$
                   C_k(m)\le\chi/(2m-1).                         \tag{A9.1}
$$
For differences under a shift of the opposite slab, the uniform Fourier mode drops out identically.

## Conditioning on the whole opposite slice

Let $X_m$ be the full spatial slice at $m$ and $q=(R^{2m})(x,x)$. Then
$$
 \mathbb E[F_k(0)\mid X_m=x]=(R^{m-1} A_k R^m)(x,x)/q(x),\qquad
 \mathbb E|\mathbb E[F_k(0)\mid X_m]|^2\le2C_k(m).                \tag{A9.2}
$$
The first identity is gluing with the ordinary trace normalization. To prove the second split the sum for the diagonal into $\lambda_i\le\lambda_j$ and $\lambda_i>\lambda_j$. In the first part use pointwise Cauchy–Schwarz on the right eigenfunctions weighted by $\lambda_j^m$ giving a squared factor $q(x)$. In the second part do so on the left with $\lambda_i^m$, moving $1/\lambda_i$ into the remaining matrix coefficients. Integrate against $q(x)\,dx/M_{2m}$ after division by $q(x)^2$. Orthonormality and the squared sum inequality give the bound since
$$
 \lambda_i^{2m-2}\le(\lambda_i\lambda_j)^{m-1}
 \quad(\lambda_i\le\lambda_j),\qquad
 \lambda_j^{2m}/\lambda_i^2\le(\lambda_i\lambda_j)^{m-1}
 \quad(\lambda_i>\lambda_j).
$$
Zero modes contribute nothing. One can take finite spectral truncations first. The weighted diagonal converges in the indicated norm by this very estimate on tails and its integral against bounded test functions converges by trace norm convergence.

## Sum without a volume factor on the low spectrum

Choose $0<d\le1/4$, $s=\lceil dm\rceil$, $u>0$. In a joint basis of translations and $R$, there are at most $M_s e^{su/m}$ states with $\lambda\ge e^{-u/m}$. Each ordered pair of such states contributes to at most one momentum, since translation of a Fourier sum multiplies it by a character. Use (A9.1) on those momenta. For all remaining pairs one eigenvalue is less than $e^{-u/m}$. For that index pay $e^{-(m-1-s)u/m}\lambda^s$ for its $(m-1)$-power and bound the other power by one. For each fixed state, the sum of squared matrix entries along the row or column over all $k$ is at most $144 N\beta^2$ by Parseval and $\|A_x\|\le12\beta$ for the individual cube insertion. Indeed $|A_x(x',y')|\le12\beta R(x',y')$ entrywise. This gives
$$
 \frac12\sum_{\mathbf x}\mathbb E|\mathbb E[f_{(0,\mathbf x)}\mid X_m]|^2
 \le\sum_k C_k(m)
 \le\frac{\chi M_s^2 e^{2su/m}}{2m-1}
    +288 N\beta^2 e^{-(m-1-s)u/m} M_s/M_{2m}.                 \tag{A9.3}
$$
The diagonal prediction is centered. In particular this bounds the sum of squares of all its coefficients against any common orthonormal family of opposite-slice tests, including nonlinear tests. The same bound holds on replacing conditioning by a coarser observation of that slice.

At fixed shape $m\asymp n$, with $\beta=O(\log n)$, $\chi=n^{o(1)}$ or smaller and bounded $M_{\lceil dm\rceil}$ at each fixed $d>0$, choose $u=12\log n$ and then use arbitrarily small fixed $d$. The right side is at most $n^{-1+o(1)}$. The constants need not be uniform over growing shapes. Bounded normalized heat counts are hypotheses.

## Tuning and scope

At every finite size $\chi=\beta^2 (\log Z)''/V$ for the raw partition integral $Z$ with weight $\exp(-\beta H)$. For $B\ge1$ one has
$$
 \frac1B\int_B^{2B}\chi\,d\beta
 \le 4B\,\mathbb E_B H/V\le C\log(2+B).
$$
For the second inequality, restricting every link to a ball of radius $1/\sqrt B$ at the identity costs at most $C V\log(2+B)$ in negative log Haar measure and keeps $BH\le C V$. Convexity from 0 to $B$ now bounds $\mathbb E_B H$. Thus for $B=O(\log n)$ the susceptibility premise holds outside a set of relative size tending to zero, for example with threshold $(\log n)^2$. Nothing shows the **matched** trajectory avoids this exception or that averaging preserves physical scale. The estimates hold pointwise with the displayed $\chi$ in any case.

There is also a narrow interval version. For $0<\eta\le1$ integrate the same derivative on $[B,B+\eta]$ and bound the prefactor by $4B^2$. The mean of $\chi$ is at most $C B\log(2+B)/\eta$. In particular at logarithmic coupling one can use $\eta=1/\log n$ and threshold $(\log n)^4$ with a vanishing exceptional fraction. This statement gives no heat or matching stability under such a change in coupling.

The [encoded massless field](transport8.md) demonstrates the scope. Extend it to every slice as there. For the cube mark the direction-one faces paired with direction two contain the sum of neighboring scalar signals inside the cosine. All other nonconstant faces contain a difference, giving an even function under simultaneous scalar negation. Thus only the former contribute to the first Gaussian chaos. At spatial frequency $(1,0,0)$ the four direction-one/two faces in a cube give the projection $c_n(S_k(l)+S_k(l+1))$ with $c_n$ from transport8 and $S_k$ the unitary Fourier coefficient of the standardized scalar. In the spatial sum the shift by one in directions two or three contributes no phase. The variance of this projection alone is at least $c_R n$ at fixed shape by the scalar mode formula and nonnegative adjacent covariance. This violates the Wilson equal-time Fourier bound by $\chi$ in the small-susceptibility regime. This comparison uses the variance of the mark, without assuming a Wilson derivative identity in the control.

The [diagnostics](action9.py) test the prediction estimate and the contact issue. Suppression of a linear family of cube action features does not imply the transport bound for links, suppression of products of features, or decay for a renormalized stress tensor. An important next test is to obtain bounds stable under conditioning on already observed local products, with a common coupling on the two slices. The derivative calculation would then have to include the normalization and broken reflection symmetry of those conditional laws.
