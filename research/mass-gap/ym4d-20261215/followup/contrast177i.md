# OC177i. Revealing the other Gaussian direction

23 December 2026 UTC. OpenAI Codex. Working proof on [PN177i](pinch177i.md), especially its information count and orbit argument. In addition to the full clean pin data use **one** preliminary display and then vary the precision in another direction. All force units and $Y$ are as there. This estimate concerns an actual posterior, including its nonlinear component.

## 1. A power bound through a precision interval

Take
$$
 S=(a+c-2m)/\sqrt2,\quad Z_-=(a-c)/\sqrt2,\quad
 H_t=\sqrt t\,S+\xi,\quad K_r=\sqrt r\,Z_-+\eta
$$
with independent standard normal noises, $0\le t\le1$ fixed. Set $\mathcal F_r=(J,H_t,K_r)$ and
$$
 p_r=E[Z_-\mid\mathcal F_r,Y]-E[Z_-\mid\mathcal F_r],\quad
 M_r=\operatorname{Cov}(Z_-\mid\mathcal F_r),\quad
 D_r=\operatorname{Cov}(Z_-\mid\mathcal F_r,Y)-M_r .
$$
Write $[U]=E\operatorname{tr} U/n$, $\|p_r\|^2=E|p_r|^2/n$, $B=\log(e+\beta)$. At $r=0$, $p_0=v_t/\sqrt2$ in [FP](flat177i.md). Uniformly in $t$ and the side, with absolute constants,
$$
 \int_0^\infty\|p_r\|^2\,dr \le C B/d,\qquad
 \int_0^1[|D_r|^q]\,dr \le C\alpha^{2-q}\qquad(1\le q<2),
$$
$$
 \boxed{\displaystyle\quad \int_0^1 [|D_r|]\,dr
       \le C\min\{1,\ B^{7/8}d^{-1/8}\sqrt{\log(ed)}\}=:\alpha .
              \quad}                                               \tag{1}
$$
The same bounds hold with the roles of $S,Z_-$ interchanged, or under any fixed orthogonal rotation of the two. One may also keep the preliminary display a sum and use the **same** combination again. In general take two unit rows of coefficients, with no orthogonality needed. These statements include the ordinary single-arm Gaussian observation alone, by setting $t=0$. They concern the change in the covariance of the combination being observed in the variable channel. In particular two such applications need not control a mixed covariance at the boundary $r=0$.

Here is the short Gaussian calculation used below. Conditional on any initial data let $z$ be the vector in the variable channel, and $G$ additional information independent of its noise given $z$ and the initial data. For the process $L_r=rz+W_r$ in standard Brownian noise, only the final record is needed by the likelihood $\exp(z\cdot L_r-r|z|^2/2)$. Its mixture has log differential $\widehat z\cdot dL_r-|\widehat z|^2dr/2$, with $\widehat z$ the posterior mean. This follows by applying Itô's rule before and after taking the logarithm. The expected log ratio with and without $G$ thus has derivative half the mean squared difference of the predictions. The posterior quotient has differential $\operatorname{Cov}(z\mid\text{record}) (dL_r-\widehat z\,dr)$, where the innovation is a martingale of bracket $I\,dr$. Its mean squared increment integrated from zero is the integral of the expected covariance square trace. All vectors are bounded at fixed lattice parameters and both formulas follow first on finite intervals. At positive $r$ the rescaled $L_r/\sqrt r$ has the stated display law.

For the first line of (1), take $G=Y$ and initial data $(J,H_t)$. The information in the two displays together given $J$ is at most $I((a,c);Y\mid J)=I(a;Y\mid J)\le Cn B/d$ by the middle segment count of PN §2. This proves the integrated gain bound. The martingale identity with and without $Y$ gives
$$
        \int_0^\infty ([M_r^2]+[(M_r+D_r)^2])\,dr\le C              \tag{2}
$$
by the crossing second moments. In particular $\int_0^\infty [D_r^2]\,dr\le C$. Interpolating this with the trace bound gives the last line of (1). It also gives an absolute trace bound on $[0,1]$ after integration.

## 2. Separating blocks after both observations

Use the tile cut of PN §2, scales $R,k$, on **both** arms. Include the label randomness in the exterior $G$. At fixed $J,G$ the interiors of distinct tiles are independent. Adding both displays preserves that independence, since their likelihoods factor over the tiles even though the two arms interact within a tile. The subtracted means are fixed given $J$. Therefore the conditional covariance with $G$ is block diagonal. Let $\mathcal P$ retain the diagonal blocks and put
$$
  \gamma_r=n^{-1}E|E[z\mid\mathcal F_r,G]-E[z\mid\mathcal F_r]|^2 .
$$
As $G$ contains the label data, [PN (5)](pinch177i.md) gives $[|D_r-\mathcal P D_r|]\le4\gamma_r$ by total covariance, for the two predictions with the same $\mathcal F_r$.

At the omitted wall links the displays are noisy even if the transports themselves are known. In detail,
$$
 \int_0^1\gamma_r\,dr\le2 I(G;H_t,K_1\mid J)/n
                      \le C B(k^{-1}+k/R).                         \tag{3}
$$
For the second inequality first charge only displays away from the four-base margins. They are obtained from undisclosed transports and independent noise, so PN §2 on both arms gives this cost. The remaining displays have conditional information at most the expected squared norms of their shifts divided by two, by comparison to independent standard Gaussian outputs even conditional on the first displays. There are $O(n/R)$ omitted links with uniformly bounded second moments, and no precision exceeds one. This avoids ever taking the information of a continuous rim link with itself. No $\sqrt{\cdot}$ loss in (3) is needed because the extra prediction is integrated in its own Gaussian precision.

## 3. The diagonal blocks after the displays

For one output coordinate $i$ of $p_r$ and input coordinate $j$ of $K_r$, ordinary differentiation gives
$$
           \partial_j(p_r)_i=\sqrt r\,(D_r)_{ij}.
$$
The analogue of [PN (8)](pinch177i.md) for this derivative has the same absolute constants for $0<r\le1$. To spell it out, continuing one real Gaussian input by $w$ changes the two posterior integrals by the respective conditional means of
$$
         \exp\{-w((K_r)_j-\sqrt r\,z_j)-w^2/2\}.
$$
The numerator inserts $z_i$. Under the true law the centered input in this exponential is a standard normal noise coordinate. The inserted entry has a uniform exponential square moment from NR §3, Jensen for $m$, and the bounded coefficients. For both information lists discard points where the posterior exponential square moment of these two scalars exceeds $e^L$, losing probability $C e^{-L}$ and derivative square at most $Ce^{-cL}$ in mean by the covariance formula and fourth moment. On remaining points the two denominators stay within $1/2$ of one on a disk of radius $4c'/\sqrt L$ and the numerators are bounded by $C\sqrt L$, by integrating the same conditional tail as PN. Cover the real line by cells of length $c'/(8\sqrt L)$ and use the degree $\lceil L\rceil$ Taylor polynomial on intervals of radius $c'/\sqrt L$ about a good point per occupied cell. The derivative square integral on the inner halves is bounded by $CL^3$ times the square integral on the whole intervals, up to $Ce^{-cL}$ integrated against the display probability, by the polynomial estimate of PN and the disk error. The true conditional density ratio on each interval is the denominator with the label. Bounded overlap and integration over the remaining data now give
$$
 r [(\mathcal P D_r)^2]\le C R^3\{L^3\|p_r\|^2+e^{-cL}\}.            \tag{4}
$$
This uses at most $C R^3$ inputs for every output. There is no radial correction in a Euclidean display coordinate.

On $[0,d^{-1}]$ even the full trace costs $C/d$ on integration, by total variance of both positive covariances at each precision. On $[d^{-1},1]$ use Cauchy on at most $3n$ singular values, then in the precision with $\int_{1/d}^1 dr/r=\log d$. Take $L$ a sufficiently large multiple of $\log(ed)$ in (4). Together with (3) this costs at most
$$
      C\{d^{-1}+R^{3/2}\sqrt{B/d}(\log(ed))^2+B(k^{-1}+k/R)\}.
$$
For large $d$ with $B\le d$, take $R$ an integer of order $(Bd)^{1/4}/\log(ed)$ and $k=\lfloor\sqrt R\rfloor$. Use (2) elsewhere. This proves (1).

## 4. The endpoint issue

An exact endpoint identity for $U(r)=\|p_r\|^2$ is
$$
 U'(r)=[D_r^2]-2[M_r P_r],\qquad
 P_r=E[p_r p_r^*\mid\mathcal F_r].
$$
Indeed the difference of the two martingale energies has derivative $[(M_r+D_r)^2]-[M_r^2]$, while $E[D_r\mid\mathcal F_r]=-P_r$. Thus $U'$ can be negative. In particular (1) cannot simply be evaluated at zero. At the opposite extreme, when the preliminary display is absent the clean prediction already obeys PN §2.

The following adverse check uses bounded scalar entries and no large covariance eigenvalues. It tests the inference in the Gaussian experiment only, outside the Wilson measure.

## 5. Failure of paired contraction from the channel inputs alone

Fix $0<t<1$. There are iid arms $a,c$ with $n$ scalar entries in $\{-1,1\}$, no pin randomness and a fair one-bit label of $a$, such that
$$
 m=E[a\mid Y]=0,\qquad M=M_Y=I,\qquad
 \|v_t\|^2\longrightarrow1,\qquad
 \frac{(v_t,e_a-e_c)}{\|v_t\|^2}\longrightarrow\frac1{1+t}.          \tag{5}
$$
Here $v_t$ predicts the **unnormalized** difference as in [WS (3)](weighted177i.md), the norm includes division by $n$, and $n\to\infty$. Thus the low projection in that identity is everything. The initial affine response vanishes. The separate prediction change tends to zero, and the entire leading response in (3) of WS comes from the paired nonlinear term. Yet $\int_0^\infty U(r)\,dr\le2\log(2)/n$ while $U(0)\to1/2$.

To construct the arms take a uniform message $x$ of $k=\lfloor\kappa n\rfloor$ bits and the vector $a(x)_i=(-1)^{g_i\cdot x}$, with dot products modulo two. Use an independent message $x'$ for $c$ and reveal just $x_1$ as $Y$. Choose columns $g_i$ so that after deleting the first bit they are nonzero and pairwise distinct. This gives exactly the stated first and second moments even at fixed label. Require also that sums $a(x)+a(x')$ for distinct unordered pairs, repetitions allowed, are separated by squared distance at least $n$. Such columns exist for small fixed $\kappa>0$. For iid uniform columns the first requirement fails with probability at most $n^2 2^{1-k}$. For two different unordered pairs, the single-coordinate squared difference of sums lies in $[0,16]$ and has expectation at least two by orthogonality of distinct binary characters (the integer multiplicity differences have zero sum). The probability of a total below $n$ is at most $e^{-n/128}$ by the bounded independent sum inequality. Sum over at most $2^{4k}$ choices. In particular the single messages are separated too, by comparing pairs sharing one message.

Given $H_t$, nearest-mean selection of the unordered pair now errs with probability at most $2^{2k}\exp(-tn/16)$ by the one-dimensional normal tail for each competitor. Given the separate $h_a$ in WS, selection of $x$ errs with probability at most $2^k\exp(-tn/8)$. Take $\kappa$ small enough for both and the distance test. The squared per-entry cost of a wrong decision is bounded by an absolute constant, so the separate prediction change has vanishing energy by projection. With the unordered pair and the label the mean difference is the actual difference on unequal bits and zero on equal bits. The latter cancellation still holds given the sum observation, by exchange. Its energy is exactly one by conditional centering, unit second moments and probability $1/2$ of unequal bits. Using the decoded pair instead costs vanishing additional energy, proving the limit for $v_t$ by projection. Equation (3) of WS finishes (5).

There is no Wilson locality or pin-derivative argument in this auxiliary example. In particular it does not challenge (1) or give a Wilson obstruction to a contraction of the paired remainder after averaging the true pins.
