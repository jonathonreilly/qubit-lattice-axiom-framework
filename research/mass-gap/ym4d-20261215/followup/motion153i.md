# TM153i. A sharp one-step bound and the spectral law of the polar loop

22 December 2026 UTC. OpenAI Codex. Working argument using [TP153i](tube153i.md), pending independent verification. The main issue is the variation of the framing links shared by consecutive sections. Polynomial normalization on separate segments is used in [FW43 §§2–3](fan43.md). Here we also damp each polynomial by a small multiple of the section variance, to pay for products of exceptional derivative terms.

## 1. Claim

Keep exactly TP153i (1)–(2), the infinite-time stationary Wilson law, $f=\chi_\ell(W)$, $\ell\ge1$ fixed and $\lambda=\ell(\ell+2)$. Let $\sigma_f$ be the spectral measure of $f$ for $E=-\log P$ in lattice steps, putting any kernel at infinity. Then
$$
 \begin{aligned}
 E_{\rm law}|f(X_1)-f(X_0)|^2 &= (2\lambda+o(1))r,\\
 (E/r)_*\sigma_f&\Rightarrow\delta_\lambda,\qquad
 \|P^{\lfloor T/r\rfloor}f-e^{-\lambda T}f\|_2\to0
                                      \quad(0\le T<\infty).          \tag{1}
 \end{aligned}
$$
These also hold after centering. Thus the normalized half trace has variance tending to $1/4$ and, after division by its standard deviation, concentrates at $3r$ in the relative sense of (1). No other fields are assumed to share these energies.

## 2. Polynomial substitute at the actual crossing

In this proof expectation is written $\mathbb E$. For a real row polynomial $g$, extended to ambient quaternion variables, use
$$
 \mathbb E|g(X_1)-g(X_0)|^2
 \le \mathbb E\sum_{k\ge1}\frac{\beta^{-k}}{k!}
                                     \|\partial^k g\|_{\rm HS}^2.    \tag{2}
$$
Use gauge-invariant $g$ here. For open paths the comparison uses temporal gauge on the crossing. This is [LM152i (3)](motion152i.md) at one step, first on ordinary tori and then in the stationary limit. All derivatives are ordered and include the radial coordinate. All links in (2) on the right are on one row.

For the dispersion $u_i=1-|M_i|^2$ in one section of either tube,
$$
  u_i=K^{-1}\sum_z |X_{i,z}^{\rm link}-M_i|^2,\qquad
          \mathbb E u_i^p\le C_p (w/\beta)^p\quad (p=1,2,3).        \tag{3}
$$
Indeed replace the mean in the squared deviation by the anchor link, increasing the average. The difference of the two transports is a difference of copies of one transverse path of length at most $2w$ on a single crossing in direction 1, in that crossing gauge. For completeness here is the higher moment variant suggested by the reader smear. In the Gram proof of LM (3) take $q_x(z)=(g(z)-g(x))^p$ for a real coordinate $g$ of that path and $p=3$ odd. Applying $q_x(\partial_x/\beta)$ and $q_y(\partial_y/\beta)$ to the two exponential features with coefficients frozen, the term without matched derivatives is $-|g(x)-g(y)|^{2p}$. Order $k\ge1$ gives $\beta^{-k}/k!$ times the inner product of $\partial^k q_x(y)$ and $\partial^k q_y(x)$. Integrating the new Gram against the positive complementary power with both spatial weights gives a nonnegative result as in LM. Each derivative of the path of order $j$ has Hilbert–Schmidt norm at most $(8w)^{j/2}$ by multilinearity and unit inputs. Assigning the $k$ derivatives among the $p$ factors, the norm for $q_x(y)$ is at most
$$
       (C_p\sqrt w)^k |g(y)-g(x)|^{(p-k)_+},
$$
since $|g(y)-g(x)|\le2$ and at least $(p-k)_+$ undifferentiated factors remain. Thus $b=\|g(y)-g(x)\|_{2p}$ satisfies
$b^{2p}\le\sum_{k\ge1}(C_pw/\beta)^k b^{2(p-k)_+}/k!$.
If $b^2$ were larger than a sufficiently large multiple of $w/\beta$, dividing by $b^{2p}$ would give a sum below one, using $w/\beta\le1$. This proves (3) by the four coordinates, Jensen and interpolation. All estimates survive the original time limit. No independence of the paths is used.

Fix a sufficiently large constant $A$ depending only on $\ell$ and put
$$
 a=A\log(2w)/\beta,\qquad
 B_i=M_i(1+u_i/2+3u_i^2/8)(1-a u_i).
$$
Eventually $0<a<1/2$. Use $\bar B_i$ in reverse orientation. Thus $B_i=b_i H_i$ with $0\le b_i\le e^{-a u_i}$ and $1-b_i\le C(u_i^3+a u_i)$ by the inverse square-root expansion. Extend $\pi_\ell$ to quaternions by the same symmetric tensor power of the two-by-two matrix, with operator norm $|B|^\ell$. Write $g$ for the trace of the product with $B_i$ in place of $H_i$ and with the two unchanged closing paths. It is a real invariant polynomial using conjugation on reversals. In the stationary row,
$$
 \mathbb E|f-g|^2\le C_\ell J[(w/\beta)^3+a w/\beta]=o(r).           \tag{4}
$$
Indeed $g=f\prod_i b_i^\ell$, the deficit is between zero and one and bounded by the sum of the individual deficits. Divide the right side by $r$ and use $w^5/\beta^2+w^3\log(2w)/\beta=o(1)$.

## 3. The linear terms

First use the $2JK$ longitudinal links. Varying one such link varies its $M_i$ by an orthogonal map divided by $K$. As a function of $M$ on the unit ball the differential of $B$ has bounded norm. At $M=H$ on the sphere its tangential part is identity and its radial derivative has size $2a$. Thus at $M_i$ it differs in operator norm from tangent projection at $H_i$ by at most $C(u_i+a)$, by bounded second derivatives and $1-|M_i|\le u_i$. At a zero this estimate uses the trivial bound. All derivatives in this paragraph are ambient derivatives of the chosen polynomials.

The remaining factors are scalar multiples of unitaries with multipliers at most one. By multiplication on the two sides by unit quaternions, and conjugation for a reverse factor, the tangential part therefore costs at most $|\nabla_{S^3}\chi_\ell(W)|/K$ per link in differential norm, up to $C_\ell(u_i+a)/K$ from the derivative and evaluation at $b_i H_i$ instead of $H_i$. Squaring, summing and using (3) gives
$$
 \frac{1}{\beta}\mathbb E\sum_{e\ {\rm longitudinal}}|\partial_e g|^2
     \le 2r\,\mathbb E|\nabla_{S^3}\chi_\ell(W)|^2+o(r)
     =(2\lambda+o(1))r .                                            \tag{5}
$$
The last equality is TP (3), integration by parts under Haar, the Casimir and $\int\chi_\ell^2=1$. The derivative norm for one link is the Euclidean length over its four input coordinates. The $2w$ closing links cost $O_\ell(w/\beta)=o(r)$ in total.

Now consider transverse links on an interior plane $i$. Write $p_e$ for the fraction of the $K$ anchor paths using $e$ in that plane. We have
$$
 \sum_e p_e^2\le C\log(2w),\qquad
                  \max_z\sum_{e\in V_{i,z}}p_e\le C\log(2w).        \tag{6}
$$
At stage $j$ a given edge is hit with probability at most $C2^{-j}$ by the atom bound for the other coordinate before or after that run. Only stages with $2^j$ at least half the distance from the anchor in the one-norm contribute. Hence $p_e\le C/(1+\operatorname{dist}(e,0))$ in local coordinates. A monotone path takes at most one step at each such distance. Averaging the second estimate gives the first.

Let $Q_i=\pi_\ell(B_i)$ in the forward order. For a unit variation at $e$ and each path through it write $\dot V_{i,z}=(c_z+A_z)V_{i,z}$ with $c_z$ real and $A_z$ imaginary, of combined norm at most one. Set both zero on other paths. In the two differentiated means the increments are
$$
      K^{-1}\sum_z X_{i-1,z}^{\rm link}(c_z-A_z),\qquad
      K^{-1}\sum_z(c_z+A_z)X_{i,z}^{\rm link}.
$$
Replace each $X^{\rm link}$ by its own section mean **inside these increments only**. The averaged imaginary parts cancel exactly on $Q_{i-1}Q_i$ by equivariance of the polynomial under unit multiplication. The same holds for the reversed adjoint product. The real parts cost at most $C_\ell p_e(u_{i-1}+u_i+a)$ by the radial derivative bound. Each replacement costs at most
$C_\ell K^{-1}\sum_{z:e\in V_{i,z}}|X_{j,z}^{\rm link}-M_j|$
for $j=i-1,i$. Squaring each such average costs at most $p_e$ times the average of the corresponding squares over the same paths with denominator $K$. Thus by (6),
$$
 \sum_{e\ {\rm on\ plane}\ i}
       \|\partial_e(Q_{i-1}Q_i)\|^2
 \le C_\ell \log(2w)(u_{i-1}+u_i+a^2).                              \tag{7}
$$
Here sum squared matrix operator norms over input coordinates. At either end plane use $C_\ell\log(2w)$ instead. In particular, after dividing by $\beta$ and taking expectations all these terms are $o(r)$ by (1) of TP and (3). Treating the two factors separately on interior planes would give a term of order $J\log(2w)/\beta$.

## 4. All higher matched derivatives

We give the product bound explicitly. Label a longitudinal differentiation by its one section and a transverse differentiation by the one or two consecutive sections meeting its plane, separately for each tube. Give each closing link its own single factor. Labels include all factors which could be affected. For an ordered derivative list, join two entries if their labels intersect, and take connected components. Each component acts on a contiguous interval of factors in just one tube or on one closing link. Different components have disjoint factor sets. This accounts for repeated derivatives at the very same link.

For a component of size $k$, take the squared operator norm of the differentiated interval product, times $\beta^{-k}/k!$. Allow an additional factor $\exp(4\ell ak)$ on this weight. Denote the sum of such weights over ordered connected lists of size $k$ by $D_k$ and put $U=\sum_i u_i$ over both tubes. By (7) and the single longitudinal and closing derivative bounds,
$$
 D_1\le C_\ell\left(r+\frac{w+\log(2w)}{\beta}
                +\frac{\log(2w)}{\beta}(U+Ja^2)\right).             \tag{8}
$$
For $k\ge2$,
$$
 D_k\le C_\ell^k J w^{k-1}\log(2w)\,\beta^{-k}.                     \tag{9}
$$
To see this, the interval has length at most $2k$, giving at most $C J k$ choices including the two tubes and closing links. At a fixed interval expand each matrix entry in words using quaternion multiplication, conjugation and tensor powers. Keep the uncollected expansion, assigning each occurrence of a mean its own uniform index even when the resulting paths coincide. Do not expand individual long matrix products into scalar entries. More precisely the contractions are multilinear in the quaternion factors with bounded norm at unit inputs, including real parts used for squared norms. The sum of absolute coefficients is at most $C_\ell^k$. After normalizing the absolute weights, every term uses at most $C_\ell k w$ link occurrences and each link occurs at most $C_\ell$ times since only neighboring factors can share a transverse path. Its averaged occurrence counts $p'_e$ obey $\sum_e(p'_e)^2\le C_\ell k\log(2w)$ by (6). Indeed each occurrence of a mean uses a uniform path index in the absolute expansion, also for the conjugate means in $u$. The longitudinal loads in a section are at most $C_\ell/K$. For the single closing link these estimates are immediate.

In the squared derivative sum pair two expanded terms. For the first common link the averaged number of occurrence pairs is $\sum_e(p'_e)^2$. At fixed terms each further matched pair has at most $C_\ell k w$ choices by bounded multiplicity. Each coordinate choice costs at most four, and each differentiated occurrence still has norm at most one. Summing squared entries bounds the squared operator norm. This yields the bound $C_\ell^k k\log(2w)(k w)^{k-1}$ per interval before the factorial and $\beta^{-k}$. The interval count and $k!\ge(k/e)^k$ give (9), enlarging the exponential constant. Thus $D_{\ge2}=\sum_{k\ge2}D_k=O_\ell(J w\log(2w)/\beta^2)=o(r)$.

The undifferentiated factors in each term have product norm squared at most $e^{-2\ell a U}$ times the extra factors already allowed in the weights, since at most $2k$ section factors are touched per component. The trace costs at most $d$ in absolute value against operator norm. Distributing the ordered entries among components cancels the global factorial against the component factorials and the factorial for the number of components. More explicitly, for ordered components of sizes $k_j$ there are $k!/\prod k_j!$ interleavings preserving each order, and each actual list occurs once per permutation of its components. Dropping the disjointness condition in this positive majorant, the contribution of total order at least two in (2) is pointwise at most
$$
 d^2 e^{-2\ell a U}
       \left\{\exp(D_1+D_{\ge2})-1-D_1\right\}.                     \tag{10}
$$
Choose $A$ so large that $D_1\le C_\ell r+\ell a U$ for all large sizes. The constant multiplying $U$ in (8) is independent of $A$ once $a<1/2$, and $Ja^2\log(2w)/\beta=o(r)$. The braces after damping are bounded by $C_\ell(D_{\ge2}+r^2+aU)$ using $e^x-1-x\le x^2 e^x$ for $x\ge0$. By (3), $a\mathbb E U=O_\ell(J w\log(2w)/\beta^2)=o(r)$. This is why the damping was included. A bound on $\mathbb E U$ alone inside an undamped exponential would be insufficient.

## 5. Locate the energies

Equations (2), (5), (7) and (10) give the asserted **upper** on the one-step motion for $g$. By the triangle inequality for root mean square and (4), it holds also for $f$. Write $x=(1-e^{-E})/r$. The mass of $\sigma_f$ tends to one by TP (3), and
$$
 \int x\,d\sigma_f\le\lambda+o(1).
$$
On $x\le\lambda-\eta$ for any $0<\eta<\lambda$, the squared multiplier of $P^{\lceil T/r\rceil}$ is at least $(1-r(\lambda-\eta))^{2\lceil T/r\rceil}$. Thus TP (3) bounds the limsup of that mass by $d^2e^{-2\eta T}$. Send $T\to\infty$. This forces $\int(\lambda-x)_+\,d\sigma_f\to0$, and the first moment upper then forces $\int(x-\lambda)_+\,d\sigma_f\to0$. Consequently the first moment tends to $\lambda$, giving equality in the motion limit. On bounded $x$ the quantity $-r^{-1}\log(1-rx)$ converges uniformly to $x$. Tightness gives (1), including the semigroup statement by bounded convergence on the concentrating mass. Centering removes only an atom of mass $o(1)$ at zero.

The test gives a neutral signal in a band of positive lattice energies tending to zero, on the indicated anisotropically shaped observable in the **isotropic** theory. Both the scaling of the energy and the spatial support have to be tracked. In particular $Jr\to\infty$ and the diameter in units of the inverse detected energy diverges. This does not exhibit a local continuum particle, establish a gap below the band, or supply either upper estimate of round 145.
