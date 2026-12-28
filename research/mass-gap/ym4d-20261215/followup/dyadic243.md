# DW243. Two exterior amplitudes and a longer Wilson window

28 December 2026 UTC. This is a second proof beyond [WI243 §§1–4](inverse243.md). All references (1)–(10) and §§1–4 below are to those sections. Numbers (11)–(15) are local to this note. Use the actual stationary, Perron-normalized four-dimensional isotropic Wilson SU(2) path, probability Haar, both spatial half weights, even side at least eight, $\beta\asymp\log m$, $N=1+\lfloor m/\sqrt\beta\rfloor$ and $0<E\le 1/m$. No empirical input.

Keep the normalization, assumptions and notation of WI243 §§1–4, including the selected disjoint outgoing stars and the full gradient metric. In fact, eventually on every real unit of this full spectral band,
$$
           2\beta J\ge 1+\frac{c}{\sqrt\beta\log(2\beta)} .       \tag{11}
$$
Set $h$ to the largest power of two at most $\sqrt\beta/\log(2\beta)$ and suppose $\delta\le c_0 h/\beta$. The estimates (1)–(4) hold unchanged with $D=2\beta\int\sinh E\,d\|f_E\|^2$ as proved at the start of [WI243 §5](inverse243.md#5-a-longer-window-in-the-full-inverse). Put $\sigma^2=h/\beta$ and $\eta=64\sigma^2$ in the cutoff $\chi$ of §2. In particular $h\eta=o(1)$, $h\delta=o(1)$. Constants are absolute, including a sufficiently large fixed $K$ below.

## 1. Two outside amplitudes

On each star write $a=|\widehat A|$ for the norm on the six links in (4). Let $a'$ be the corresponding norm with $p(X_k,X_{k+1})$ in the frame of row $k$, by reversing time. Set
$$
 b_*=\min(a,a'),\qquad \theta=a'/\sqrt{a^2+(a')^2}
$$
with $\theta=0$ if both norms vanish. Then $b_*/\sqrt2\le\theta a\le b_*$. The full product $\theta\widehat A$ is Lipschitz in both arrays. Use the same $B_i$, $Y_*$, $\xi$, $U_l$ as in §2. Let $\rho$ be the square of a smooth cutoff on $\sum_l|U_l-1|^2/(K\sigma^2)$, one through $1/2$ and zero from one on. Replace the test and its size by
$$
 F_j=\sum_{\rm stars}\chi\rho\theta\,\xi\cdot Y_*,
 \qquad Z_j=E\sum_{\rm stars}\chi\rho\theta|\xi|^2.
$$
Condition on all representatives, raw past through $j$ and all increments *from* $k$ onwards. The future raw rows are then fixed up to common rotations at the selected centers, independent rotations for different centers. The array whose norm is $a'$ transforms equivariantly under these rotations, so $a'$ is fixed. Thus (5) and the exact score pairing from §3 hold with this new test and the factor $\chi\rho\theta$ in place of $\chi$. In particular the exterior scores are fixed under this conditioning. All state-dependent derivatives below are weak derivatives. The estimates follow by the product and Lipschitz chain rules and smooth density at each finite cutoff, where the path density is smooth and positive.

We need moment estimates with weight $b_*^2\le aa'$ on each star. The same statements using $E\sum$ below always sum the stars, with no union over spatial volume. First,
$$
 E\sum b_*^2=(1+o(1))D,\qquad
 E\sum b_*^2 1_{\{b\ge\eta/2\}}\lesssim e^{-h}D .                 \tag{12}
$$
For the first bound use (4) at both ends and the lag bound of (6) for $A$ to get $E\sum(a-a')^2\lesssim h\delta D$, then Cauchy. For the second, condition $a,a'$ separately on the respective raw endpoints of the window, using the Markov property. Their resulting nonnegative row functions have product of $L^2(\pi)$ norms summing to $O(D)$ by contraction, (4) and Cauchy. On that star $b\le\sum_i b_i^0$ from (6). Weighting by $\exp(\beta\sum b_i^0/2)$ changes the temporal coefficient from $\beta$ to $\beta/2$ on just six links per step. The new one-step operator on $L^2(\pi)$ has norm at most $2^{12}$. Indeed, as in (2), the ambient Gaussian Fourier density for each changed factor is at most four times its original value. Keep the spatial half factors, Perron conjugation and divisor unchanged. Therefore $E\sum b_*^2 e^{\beta b/2}\lesssim 2^{12h}D$. Since $\beta\eta/4=16h$, this proves (12).

For $j\le u<v\le k$ set $n=v-u$ and
$$
 R_{uv,l}=\bar B_v X_{vl}\bar X_{ul}B_u,\qquad C_{il}=\bar B_i A_{il}B_i .
$$
The following bounds are uniform on all these subintervals, for $r=1,2$,
$$
 \begin{split}
 E\sum\chi b_*^2\sum_l|R_{uv,l}-1|^{2r}&\lesssim (n/\beta)^r D,\\
 E\sum\chi\sum_l |C_{vl}-C_{ul}|^2&\lesssim n\delta D .           \tag{13}
 \end{split}
$$

To see the first, the single-link tilt $\exp(\lambda\cdot(X_{i+1,l}-X_{il}))$ increases the bound on the one-step operator norm to at most $\exp(|\lambda|^2/(2\beta))$. In the ambient Fourier representation the multiplier for this link changes by a constant of that size and a phase $\exp(\pm i\lambda\cdot p/\beta)$ at Fourier variable $p$. Cauchy between the two Fourier transforms with the original nonnegative Gaussian measure bounds the bilinear form by that constant times the geometric mean of the two original quadratic forms. This works after restriction to the sphere, multiplication by all unchanged spatial and temporal factors and the same stationary normalization. Use this tilt on just the $n$ consecutive steps and the same endpoint contractions as in (12). Hence
$$
 E\sum b_*^2 e^{\lambda\cdot(X_{vl}-X_{ul})}
                 \lesssim e^{n|\lambda|^2/(2\beta)}D
$$
where link $l$ is the indicated slot on each star. Applying the bound to both signs along the four coordinate axes with $|\lambda|=\sqrt{\beta/n}$ proves the first moment estimate in (13) with $|X_{vl}-X_{ul}|$ in place of $|R_{uv,l}-1|$.

Under the conditioning above $R_{uv,l}$ and $C_{il}$ are fixed. The relative rotation $\bar B_u B_v$ is a product of the independent central increments in fixed frames. Its mean is $\prod_{i=u}^{v-1}z_i$ and its adjoint mean is a scalar times identity with scalar $\prod_i E_{\nu_i}[(4s_i^2-1)/3]$. The latter follows by taking the trace of the three-dimensional rotation. On the retained star both scalars are at least $1/2$ eventually, since $1-E_{\nu_i}s_i=O(1/\beta)$ and $n\le h$. Consequently the conditional second moment of $|X_{vl}-X_{ul}|=|(\bar B_u B_v)R_{uv,l}-1|$ dominates half of $|R_{uv,l}-1|^2$. Conditional Jensen handles the fourth moment. Similarly, the conditional second moment of $|A_{vl}-A_{ul}|$ dominates half of $|C_{vl}-C_{ul}|^2$ by expanding the square. Apply the lag inequality for $A$ as in (6). This proves (13).


## 2. The same lower and score pairing on the longer window

By (12)–(13), $E\sum\chi\rho\theta\,a^2\gtrsim D$ for fixed $K$ large, since $\theta a^2\ge b_*^2/\sqrt2$ and $U_l=R_{jk,l}$. Thus the same neighbor ramp and the same vectors $L_l$ of §2 give
$$
             E\sum \chi\rho\theta L_l\cdot D_e\xi\gtrsim D
$$
after summing neighbors and generators too. The error from the derivative of the moving frame is $O(\sqrt{h\eta}\,D)=o(D)$. Both $a$ and $a'$ are unchanged by this ramp, because the common spatial rotation from $k$ onward preserves the second norm. Also $|D_e\sqrt\rho|\lesssim \sigma^{-1}$ for the chosen nonnegative smooth square root by the bounded endpoint derivatives under the ramp. Integration by parts as in (7) therefore gives
$$
 D^2\lesssim Z_j D(\beta/h+1/(h\eta)+1/\sigma^2),
 \qquad               Z_j\gtrsim \sigma^2 D .                    \tag{14}
$$
No inverse of $a$ is differentiated in this step.

For the error of the score pairing it now suffices to show
$$
  E\sum\chi b_* |M_j-\xi|
 \lesssim \left[h\log(2h)\sqrt{\delta/\beta}
           +(h/N+\eta)h/\sqrt{\beta}\right]D .                   \tag{15}
$$
Indeed on the support of $\rho$, $\theta|\xi|\lesssim_K \sigma b_*$. After multiplying (15) by this scale $\sigma$ the error relative to (14) is at most
$$
 O_K\left(\sqrt{h\delta}\log(2h)+(h/N+\eta)\sqrt h\right) .
$$
The second term tends to zero and the first is small for $c_0$ small. As $\prod z_i\ge1/2$ on the cutoff, (9) follows again.

To prove (15), subtract one from $\bar t_{il}$ by horizontality as in (8). Replacing the weights by one and $1/\kappa_i$ by $1/6$ costs $O((h/N+\eta)hD/\sqrt\beta)$ by Cauchy, since $\|C_i\|^2\lesssim D$ and (13) with $n=1$ controls the $b_*$-weighted increment. Next replace $C_{i+1,l}$ by $C_{il}$ at total cost $O(hD\sqrt{\delta/\beta})$ by the two bounds of (13). The commutator left is $-\tfrac13\sum_{i,l} C_{il}\times\operatorname{Im}R_{i,i+1,l}$.

On each interval $[u,v]$ define
$G_{uv}=\sum_l C_{ul}\times\operatorname{Im}R_{uv,l}$.
If $u<w<v$, then $R_{uv,l}=R_{wv,l}R_{uw,l}$. Thus suppressing $l$ and summing its six contributions, the difference $G_{uw}+G_{wv}-G_{uv}$ consists of
$$
 (C_w-C_u)\times\operatorname{Im} R_{wv}
   - C_u\times\operatorname{Im}[(R_{wv}-1)(R_{uw}-1)].
$$
After weighting by $\chi b_*$, the first costs $O(nD\sqrt{\delta/\beta})$ by Cauchy and (13). The second costs $O(nD/\beta)$ using $\|C_u\|^2\lesssim D$ and Cauchy on the weighted fourth moments in (13). Sum over each dyadic level of the window, then over $\log_2 h$ levels. This replaces the unit-interval sum by $G_{jk}$. The last change $C_j=A_j\to\widehat A$ costs $O(\sigma\sqrt\delta D)$ by (4) and (13). Since $\beta\delta\ge1$, these bounds prove (15).

## 3. Derivative prices in the full metric

The estimate (10) still holds. Here are the changes to its proof.

* At fixed outside arrays, the derivative of $\rho\,\xi$ with respect to the six $U_l$ is $O_K(a)$, including the differentiated cutoff since $|\xi|\lesssim_K \sigma a$ where that derivative can be nonzero. Thus the two geometric derivative estimates in §4 are unchanged, with (14) in place of (7). The multiplicity for interior derivatives still costs only $O(h\eta)$ after the cancellation of the adjacent twist differentials.
* For the $b$ cutoff, use $\rho\theta|\xi|\lesssim_K\sigma b_*$ and the support $b\ge\eta/2$ of $\nabla\chi$. Equations (5), (12) give an ordinary squared cost $O_K(\sigma^4 e^{-h} D/\eta)$ per window. Its price relative to (14) stays bounded even after multiplication by $h+1$.
* For the outside arrays, the map $v\mapsto a'v/\sqrt{|v|^2+(a')^2}$ is 1-Lipschitz in each of $v,a'$ by differentiation and continuity. Thus the differential of $\rho\theta\xi$ through these two inputs costs at most $O_K(\sigma)$ times the respective differential of $\widehat A$ or $a'$ in operator norm. Under the conditioning used for (5), all the past coefficients are fixed. For the future terms the scalar functions $a'$ are invariant under common center rotations of the two future rows $k,k+1$. Consequently the Gram matrix of their differentials on those two rows is fixed too, since these rotations are isometries. Equivalently one may transport all these differentials back by the same isometry before squaring. The only remaining random coefficients are linear in the $Y_*$, so all cross terms between different stars vanish by conditional independence and centering. This proves a total cost per window of
$$
                  O_K(\sigma^4\beta\delta D)
                      =O_K(h\delta\,\sigma^2 D)
$$
using (4) and its reverse. Each row occurs at most four times in these exterior pairs as the windows slide. For rigor at the origin replace $\theta$ by
$\sqrt{(a')^2+\epsilon^2}/\sqrt{a^2+(a')^2+2\epsilon^2}$, and use $\sqrt{(a')^2+\epsilon^2}$ as the future scalar. This keeps both derivative bounds by direct differentiation. The undifferentiated factors on the geometric and cutoff terms converge in the corresponding squared integrals by bounded convergence at each finite cutoff. Use weak lower semicontinuity of the full gradient cost as $\epsilon\downarrow0$.

Insert (9), (10), (14) into (3). This gives $\delta\gtrsim h/\beta$ again, a contradiction for sufficiently small $c_0$. Since $\beta^{-1}=o(h/\beta)$, this proves (11). On a single eigenunit under the old GB241 one-row budget, the actual residual now costs at least $cV/(\beta^{3/2}\log(2\beta))$ by PB241 (9) and GI242 §1. The estimate concerns the unrestricted weighted inverse. It gives no Wilson upper, heat or physical edge on its own.

**Comparison.** The exponential insertion is related to the conjugated semigroup in Christian Rose, [*Gaussian upper bounds for averaged heat semigroups on graphs*, §2.2, Theorem 2.6 and proof](https://arxiv.org/pdf/2609.01098#page=13). There the argument concerns time-integrated operator norms of positive graph heat semigroups with bounded multipliers. Here the conjugation is used on a segment of discrete Wilson transfers. The required bound is the Fourier calculation in the two-amplitude argument above. No graph heat theorem or outside gap is assumed. Main and open PR searches for Wilson gauge weighted inverse parity, Wilson transported increment endpoint gauge and Hodge Bochner weighted inverse Wilson found no matching argument. Same-family working argument.


## 4. Decision and falsification

This weakens the next sufficient upper to
$$
        2\beta J\le1+o\left(1/(\sqrt\beta\log(2\beta))\right)
$$
on the slowest invariant eigenunit if in the indicated band. The upper is **open**. Together these inequalities would give the same full-complement loss after every prior wait as [WI243 §6](inverse243.md#6-what-the-improvement-buys). Preserve the actual weighted pairing in [PB241 (7)](pin241.md). In particular the symmetric gate example there defeats omitting the joint pin term. A second option is to retain the correction in (9) there and estimate the full inverse on the specific source. A common inverse bound already fails by [GB241 (3)](bond241.md). To improve (11), test signed cancellation across the dyadic joins in (15). Simply taking $h$ of order $\sqrt\beta$ leaves a logarithmic loss. The present argument uses all gradient directions. No bound on a one-parity inverse alone could give it.

The flat Gaussian linear example of PB241 passes the proposed upper but violates (11), at both fixed positive and vanishing physical masses. In particular a purported derivation of (11) that also held for that flat mode would be false. A massless Bose comparison violates the required full-complement loss and the logarithmic-period heat input of [GA30](activation30.md#limits-and-discrimination). Neither the physical spectral bound, uniqueness of the unselected limiting vacuum nor a nontrivial interacting matched construction follows. There is no general group conclusion.

This uses the common tests and source distinctions of [WI243](inverse243.md). In (13) use the **same** $b_*$ for every subinterval. A fresh choice of ends for each join would change (15). A second independent path with its own normalization incurs its own Fourier cost $n|\lambda|^2/(2\beta)$ in the exponential moment. Reusing a path doubles the tilt and quadruples that cost estimate. Conditional or independent sample means must keep the corresponding laws as in WI243. The [finite checks](dyadic243.py) test the noncommuting product order, exterior amplitude bounds, Fourier penalty and logarithmic loss. They confer no independent or formal standing.
