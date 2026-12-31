# LE308. The final adaptive Wilson disclosures

31 December 2026 UTC. Working proof using the transfer convention of [TA305](arms305.md), the elementary oscillation argument of [TL25.2](timeline25.md) and the logarithmic tuning supplied in [UV235 §1](outside235.md). Same-family work only. [Finite challenges](last308.py).

## 1. An arbitrary preceding raw history

Use stationary pure four-dimensional isotropic Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, $\beta>0$, spatial side $s\ge4$. Use both spatial halves and integrated temporal links in the row operator $P$, divided by the actual Perron value and conjugated by the positive unit Perron function. Retain temporal links in the path. Write $X$ for row zero. Let $v$ be any real stationary row unit at time $-M$, $M\ge1$, and put $f=P^M v$, $q=\|f\|^2$. This includes $v=P^u v_0/\|P^u v_0\|$ after any wait $u\ge0$ with positive denominator.

Disclose raw links of $X$ adaptively, choosing each question and the stopping decision from previous answers and independent randomness. At stopping let $H$ comprise the record and randomness. Require that at most $k$ edges are unobserved and no two such edges lie in a common spatial face. Complete the disclosure. The sum $J$ of the expected squared **remaining** prediction increments for $v$ equals $E\operatorname{Var}(f(X)\mid H)$ by martingale orthogonality. Define
$$
 \Phi(t)=\int_{S^3}e^{t x_1}dx,\qquad
 L_M=\langle f,(I-P^2)f\rangle\le
 \min\left\{\frac{1-q}{M},\frac{M^M}{(M+1)^{M+1}}\right\}.
$$
The upper bounds follow by applying $x^M(1-x)$ on $[0,1]$ to $P^2$. Then
$$
 \boxed{\quad J\le \tfrac12(1+\Phi(2\beta)^k)L_M.\quad}                 \tag{1}
$$
There is no volume or choice count. For the final single edge **of any adaptive ordering** the price is $O(e^{2\beta}(1+\beta)^{-3/2})$. This improves the $\cosh^2\beta$ price obtained by applying TL25.2 directly to one link against its neighboring row. That earlier argument fixes entire complementary time histories for its collective statement. Here only the earlier questions on row zero have been disclosed.

When the last edges are chosen from a prescribed pool of $N$ edges, for $2\le d<4$ we also have
$$
 \boxed{\quad J\le \tfrac12(1+e^{2k\beta/d})L_M
       +N\,c_\beta^{-4}e^{-\beta(4-d)},\qquad
 c_\beta=e^{-\beta}\Phi(\beta)\asymp(1+\beta)^{-3/2}.\quad}             \tag{2}
$$
The comparison follows by integrating $e^{-\beta(1-\cos t)}\sin^2t$ on $[0,\pi]$, using $1-\cos t\ge2t^2/\pi^2$ and restricting the lower bound to $0\le t\le (1+\beta)^{-1/2}$.

At inverse spacing $m\to\infty$, $M/m\to A>0$, and $\beta/\log m\to c=11/(3\pi^2)$ as in UV235 §1, (1) for $k=1$ gives $J\le m^{-1+2c+o(1)}(1-q)$. For $k\le5$, (2) tends to zero for $N\le m^a$ whenever $a<c(4-\max(2,2kc))$. Choose $\max(2,2kc)<d<4-a/c$. In particular $a=1/10$ works even for $k=5$. This uses the strict coefficient, not merely $\beta\asymp\log m$.

## 2. Integrate the missing variables between two copies

Let $Y,Z$ be the two adjacent full rows with their temporal links, oriented by reflection so the records are independently identically distributed conditional on $X$. Given $H$, the unknown links are ordinary free variables. For fixed random seed each ordered leaf event depends only on the disclosed coordinates, so it contributes no further relative likelihood among the missing values. Write $x_e$ for each missing unit quaternion, $S_e$ for its four spatial staples summed in its frame, $|S_e|\le4$, and $b_e(Y),b_e(Z)$ for its unit temporal staples. All of $S_e$ is known. No two unknown links interact at the middle row.

In the stationary three-row density both Perron factors are on the outer rows. The two half spatial actions of $X$ give its full spatial action. Up to a positive unary factor in each record the conditional density of $Y,Z$ is therefore
$$
       K(Y,Z)=\prod_{e}\Phi(\beta|S_e+b_e(Y)+b_e(Z)|).                \tag{3}
$$
There is no independence claim among staples in a given record.

We bound the cross ratio $K(Y,Z)K(Y',Z')/[K(Y,Z')K(Y',Z)]$ by $D^2$. For one edge call the four unit staples $b,b',c,c'$, put $z=S+(b+b'+c+c')/2$, $w=(b-b'+c-c')/2$. Numerator factors have arguments $\beta|z\pm w|$. The denominator is at least $\Phi(\beta|z|)^2$ by Cauchy-Schwarz for opposite perturbations of the vector parameter.

The function $F(t)=\log\Phi(\sqrt t)$ is increasing, concave and zero at zero. Indeed
$$
 \Phi(\sqrt t)=\sum_{l\ge0}\frac{t^l}{4^l l!(l+1)!}.
$$
The even coordinate moments start at one and successive ratios are $(2l+1)/(2l+4)$ by integration by parts against $\sqrt{1-x^2}$. The coefficient ratio of the differentiated series to the original at degree $l$ is $1/(4(l+2))$. Its average with weights proportional to the original monomials decreases with $t$ since the derivative in $\log t$ is the covariance with $l$. Hence the log cross ratio is at most
$$
 2[F(\beta^2(|z|^2+|w|^2))-F(\beta^2|z|^2)]\le 2\log\Phi(2\beta).
$$
Here $|w|\le2$ and we used subadditivity by concavity. Alternatively $|(\log\Phi)'|\le1$. When $r=|S|\ge2$, put $u=(|b+b'|+|c+c'|)/4$. Then $|z|\ge r-2u$ and $|w|\le2\sqrt{1-u^2}$ by concavity. Hence
$$
 \sqrt{|z|^2+|w|^2}-|z|
 \le \sqrt{r^2-4ru+4}-r+2u\le 2/r.
$$
The last bound follows by squaring or maximizing at $u=1/r$. Thus one may take $D=\Phi(2\beta)^k$ always, or $D=e^{2k\beta/d}$ if all remaining staples have length at least $d$.

The conditional operator from $Y$ to $Z$ has centered norm at most $(D-1)/(D+1)$. Two rows of this probability kernel have likelihood ratio range $[a,b]$ with $b/a\le D^2$. Its mean is one, so convexity bounds total variation by $(b-1)(1-a)/(b-a)\le(D-1)/(D+1)$ with identical rows trivial. Hence oscillations contract by that factor. The conditional operator is compact, self-adjoint and positive because it factors as $A A^*$, where $A$ maps functions of $X$ to conditional predictions given $Y,H$. Compactness and continuous versions of nonzero eigenfunctions follow from the smooth positive kernel over compact records at each fixed history. Apply oscillation contraction to each real nonconstant eigenfunction, as in TL25.2. Thus the **squared** centered norm of $A$ has that upper bound. Consequently
$$
  \operatorname{Var}(f\mid H)\le \tfrac12(1+D)
     E[\operatorname{Var}(f\mid Y,H)\mid H].
$$
Averaging the variance on the right costs at most $L_M$, since disclosing the adjacent spatial row alone gives $L_M$. This proves (1), and proves (2) on good histories.

For restricted records one also has
$$
 0\le\nabla_z^2\log\Phi(\beta|z|)\le
 2\beta^2 F'(\beta^2|z|^2)I\le (\beta/|z|)I \qquad(z\ne0).           \tag{4}
$$
The lower is covariance positivity, the upper drops the nonpositive $F''$ term. If $d>2$, integrate (4) on the two interpolation segments joining the respective staples. The absolute log cross ratio in (3) is at most $\beta\sum_e|b_e-b'_e||c_e-c'_e|/(d-2)$. For each arm restricted to squared Euclidean radius $\lambda$ around a common center in the product coordinates, this is $4\beta\lambda/(d-2)$. This restricted comparison alone does not bound the unconditional prediction.

## 3. The bad histories under a normalized signal

For any fixed edge $e$ let $B_e$ be the event $|S_e|<d$. The four incident spatial plaquette costs **without** $\beta$ sum to at least $4-d$ there since their sum is $4-x_e\cdot S_e$. We claim
$$
 E[f(X)^2 1_{B_e}]\le c_\beta^{-4}e^{-\beta(4-d)}.                   \tag{5}
$$
Use the positive operator $P^M 1_{B_e}P^M$. In the trace of its $l$th power, for $l$ sufficiently large, the marks are on one ordinary Wilson circle of length $2Ml$, every $2M$ rows. Bound each marked weight by $e^{-\beta(4-d)}$ times the weight with those four plaquette factors deleted. The deleted sets are disjoint. Rotate the axis of $e$ to time on this finite torus. Every deleted plaquette crosses **one and the same** step of this new transfer. The $4l$ associated transverse links are distinct.

On that step each deletion replaces the one-link convolution $C$ with kernel $e^{-\beta(1-x\cdot y)}$ by the constant projection $\Pi$. We have $\Pi\le C/c_\beta$ in positive operator order. Indeed $C$ is positive by the power series in $x\cdot y$ with positive tensor coefficients, and is $c_\beta$ on constants. Tensor the inequalities on distinct links. The modified product and the original commute with simultaneous vertex gauge action, since each kernel is invariant under simultaneous endpoint transformations. Compress to gauge invariants to integrate temporal links, then sandwich by the unchanged spatial half weights. Tracing against the positive remaining power of the ordinary rotated transfer bounds the deletion ratio by $c_\beta^{-4l}$. The original normalization cancels. Taking $l$th roots gives (5), as the trace root of the ordinary Perron-normalized power tends to one. No infinite-volume or long-wait limit was exchanged.

On a bad history some missing edge in the pool satisfies $B_e$. Bound that part of $E\operatorname{Var}(f\mid H)$ by $E[f^2 1_{\mathrm{bad}}]$ and use (5) and a union bound. This proves (2).

**Decision.** The final single disclosure cannot carry a surviving parity on this tuning. A parity resampled with one-step retention $e^{-E/m}$ and recovered only on the last raw bit gives $J=e^{-2EM/m}$, violating (1) both for fixed $E>0$ and for $E=2\pi m/s\to0$. A tensor factor invisible to the entire row under test still passes. The proof does not handle an arbitrary growing correlated remainder, GA30.5, a nontrivial interacting match, or unselected vacuum simplicity.
