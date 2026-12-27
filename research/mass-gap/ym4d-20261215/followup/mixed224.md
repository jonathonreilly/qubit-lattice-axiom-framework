# MX224. Relative loss at a moving Wilson cut

27 December 2026 UTC. Working proof on the normalized isotropic four-dimensional pure Wilson SU(2) transfer, probability Haar and face cost $\beta(1-\operatorname{Tr}U_p/2)$, $\beta\ge2$. Use the ordinary torus of [GP223](pilot223.md), sides at least eight and $d=3R^3$ spatial edges. No assumption on uniqueness, vacuum overlap or the size of a surviving signal.

Change the separating row one link at a time. This recovers all the loss, including losses invisible to the colors in GP223 (7). A discrete label on each **new** active link gives a uniform relative estimate with at most $C(\beta/\varepsilon)^{3/2}$ values and mean description length $O(1+\log(1/\varepsilon))$. There is no additive tail divided by a possibly tiny signal. The remaining context stays continuous. The fraction of the signal that must be lost in a fixed physical time is still open.

## 1. Every intermediate cut is taken on one law

Use the scalar mark $L$, context $C=C'$ and late rows $Z_v=X_{1+v}$ of [SP223](scalar223.md), at fixed strength, or the vector of GP223. Center $L$ by its conditional expectation given $C$. Put
$$
 M_v=E[L\mid C,Z_v],\quad P_v=E|M_v|^2,\quad
 D_v=P_v-P_{v+1}=E|M_v-M_{v+1}|^2 .
$$
Use $v\ge2$, $v+2<N$ on the circle. Put $Y=Z_v$ and transport the next row by the intervening temporal links into the frame of $Y$, calling the result $W$. In any fixed order define
$$
 T_i=(C,W_{<i},Y_{>i}),\qquad
 a_i=E[L\mid T_i,Y_i],\qquad b_i=E[L\mid T_i,W_i].
$$
The order need not coincide with the early display order. Given $T_i$, the exact law is of the form
$$
                 Q_i(dL,dy)\ e^{\beta y\cdot w}\ R_i(dw)
                   \big/\mathcal Z_i,\qquad (y,w)=(Y_i,W_i).       \tag{1}
$$
In particular $E[a_i\mid T_i,W_i]=b_i$. With the index $v$ implicit on the right one has
$$
 \boxed{\quad
 D_v=\sum_i D_i^*,\qquad D_i^*=E\operatorname{Var}(a_i\mid T_i,W_i),
 \qquad
 \operatorname{sech}^2\!\beta\ S_i\le D_i^*\le S_i,\quad
 S_i=E\operatorname{Var}(a_i\mid T_i).\quad}                       \tag{2}
$$

Indeed fix $C$. The past up to $Y$, including its spatial half weight at the crossing, gives a positive measure on $(L,Y)$. The other half weight at $W$ and the remaining power of the transfer from $W$ back to the observed $X_0$ give a weight on $W$. Their only coupling is $\exp(\beta\sum_j Y_j\cdot W_j)$. This is the Haar change of variables of GP223 §1. The closing kernel is separately gauge invariant, so the crossing rotations integrate out. The actual Perron divisors and physical trace normalization cancel in the conditionals. Integrate $Y_{<i}$ with the given $W_{<i}$ into the past, and $W_{>i}$ with the given $Y_{>i}$ into the remaining weight. This proves (1). The first $a$ is $M_v$, successive $b_i=a_{i+1}$, and $b_d=M_{v+1}$. Indeed the rotations are independent Haar in the changed variables, and the prediction given $W$ is invariant under its vertex group by rotating $Y,W$ together at the last crossing, which is disjoint from the pilot. Thus undoing the transport does not change it. Telescope squared norms. Equivalently $a_i=E[L\mid C,W,Y_{\ge i}]$ and $b_i=E[L\mid C,W,Y_{>i}]$ by the same separation. The differences are orthogonal.

For the lower in (2) the conditional channels in either direction have total variation diameter at most $\tanh\beta$. Indeed the likelihood ratio of two output laws has maximum divided by minimum at most $e^{4\beta}$, by the four-point log ratio $\beta(y-y')\cdot(w-w')$. For a ratio of mean one in $[c,d']$, $c<d'$, convexity bounds total variation by $(d'-1)(1-c)/(d'-c)$, at most $(\sqrt{d'/c}-1)/(\sqrt{d'/c}+1)$ by optimization. The channel followed by its reverse contracts oscillation by $\tanh^2\beta$. On centered second norm this composition is positive compact, since the factors have bounded densities relative to the marginals at fixed $\beta$. Nonzero eigenvalues have bounded eigenfunctions. Apply the oscillation estimate to a top eigenfunction when the operator is nonzero, and use the squared norm identity for the adjoints. This proves (2). The coefficient is optimal for equal antipodal two-point base measures. We do not multiply it over the links.

## 2. A relative estimate without the exponential coefficient

For each $i$ and $0<\varepsilon\le1/2$ there is a label $B_i=B_i(T_i,W_i)$ taking at most $C_0(\beta/\varepsilon)^{3/2}$ values, such that
$$
 \widehat D_i=E\operatorname{Var}(a_i\mid T_i,B_i),\qquad
 \boxed{\qquad (1-\varepsilon)\widehat D_i\le D_i^*\le\widehat D_i .\qquad} \tag{3}
$$
The partition works simultaneously for all functions of the active $y$. Only this one $W_i$ in this variance is coarsened. In the next context the actual $W_i$ is used. Thus summing (3) over $i$ and across any number of lags costs just $1-\varepsilon$ once.

At fixed $T_i$ normalize the $y$ marginal of $Q_i$ to $q$ and put
$$
 p_w(dy)=\frac{e^{\beta y\cdot w}q(dy)}{\int e^{\beta y'\cdot w}q(dy')},
 \qquad \mu(w)=\int y\,p_w(dy).
$$
The symmetrized divergence $J(w,w')$ (sum of both KL divergences) is exactly $\beta(w-w')\cdot(\mu(w)-\mu(w'))$. The mean may change by order one on an ordinary grid of spacing $\beta^{-1/2}$. Use a rotated graph as in Minty's argument for monotone maps, now on each sphere patch.

Use the signed largest coordinate to choose one of eight patches, breaking ties deterministically. Use the other three coordinates $\theta$ to write $w=w(\theta)$ as a graph on the ball $|\theta|\le\sqrt{3}/2$. There $\|Dw\|\le2$ and $\|D^2w\|\le8$ by differentiation of the signed square root. Set
$$
       z=8\theta+Dw(\theta)^\top\mu(w),\qquad x=\theta+z .
$$
Taylor expansion at each end gives
$$
 (\theta-\theta')\cdot(z-z')
 \ \ge\ (w-w')\cdot(\mu(w)-\mu(w'))=J(w,w')/\beta.
$$
Indeed the two remainders cost at most $4|\theta-\theta'|^2$ each since $|\mu|\le1$. Hence
$$
                  J(w,w')\le\beta |x-x'|^2/4.                    \tag{4}
$$
Keep the patch and three integer parts of $x\sqrt{\beta/\varepsilon}$. Since $|x|\le11$, this has the claimed size. Same-label pairs have $J\le 3\varepsilon/4$.

For any function $f(y)$ centered conditionally on one cell,
$$
 |p_w f-p_{w'}f|^2
 \le (p_w |f|^2+p_{w'}|f|^2)\int\frac{(p_w-p_{w'})^2}{p_w+p_{w'}}
 \le (p_w |f|^2+p_{w'}|f|^2)J(w,w')/2 .
$$
Use densities relative to $q$ and $(a-b)\log(a/b)\ge2(a-b)^2/(a+b)$ by differentiation. Average over two independent parameters from the actual law within the cell and divide by two. This bounds the variance of $p_w f$ by $\varepsilon$ times the full conditional variance. Apply to $a_i$ minus its cell mean. Variance decomposition proves (3) even on cells of arbitrarily small positive mass.

**Scale check.** For arbitrary base measures the power $3/2$ cannot be decreased in a simultaneous guarantee. Take both Haar. Then $W$ is Haar and $E[Y\mid W]=c_\beta W$ with $c_\beta$ increasing, $c_2>0$ by the positive tilt, $1-c_\beta^2\le C/\beta$ by the polar integral of GP223 §4. Sum (3) on the four coordinates of $Y$. It implies
$$
 c_\beta^2 E|W-E[W\mid B]|^2\le
             \varepsilon(1-c_\beta^2)/(1-\varepsilon).
$$
Any $M$ centers in four-space cover at most $CMr^3$ of Haar mass by balls of radius $r$ (enlarge to radius $2r$ about a sphere point when nonempty). Hence the squared error is at least $cM^{-2/3}$. This tests the channel class only.

## 3. The Wilson alphabet and conditional sampling

In the real mixed context choose one spatial square about edge $i$. Form the oriented three-edge staple $U$ out of the available $W_{<i}$ and $Y_{>i}$, all in the same frame. It is known in $T_i$. Rotate $Y_i,W_i$ by left multiplication by $U^{-1}$ before applying §2. This preserves (1). For absolute $c,C_1>0$ one has, in the original frame,
$$
             E\exp[c\beta(|Y_i-U|^2+|W_i-U|^2)]\le C_1 .         \tag{5}
$$
Indeed the distance from the all-$Y$ staple to $Y_i$ is one plaquette chord. Replacing the other three edges costs at most the sum of three temporal plaquette chords by bi-invariance. One more temporal chord suffices for $W_i$. Each chord squared is $2(1-q_p)$ with $q_p$ the half trace. Cauchy and Hölder give (5) from [PL220x §5](critic220x-length.md). This averages over the context, uniformly in location, time and order.

In rotated coordinates let $e$ be the identity quaternion. On its positive patch $|x|\le C(|w-e|+|\mu(w)-e|)$ since $Dw(0)^\top e=0$. Away from this patch $|w-e|$ is bounded below. By (5) and conditional Jensen, $E e^{c'\beta |x|^2}\le C_2$. For the integer vector $k$ in the label this implies $E e^{c''\varepsilon |k|^2}\le C_3$. Comparing its entropy with the normalized weights $e^{-c''\varepsilon |k|^2}$ on $\mathbb Z^3$ gives
$$
          H(B_i\mid T_i)\le H(B_i)\le C_4+\tfrac32\log(1/\varepsilon) . \tag{6}
$$
Encode the patch and vector at this mean length in nats up to an absolute extra cost by rounding up the negative binary log of the trial probabilities to integer lengths and using a prefix code. This neither bounds the entropy of the context nor justifies deleting rare labels.

Conditionally on $T_i$, draw one true pair $(Y_i,W_i)$ and draw new independent pairs from the same conditional law until the label agrees. The two $Y_i$ have independent conditional laws given the common label and context. Half the squared difference of their $a_i$ has mean $\widehat D_i$. The mean **additional** number of pairs is exactly the number of occupied cells, at most $C_0(\beta/\varepsilon)^{3/2}$, since a label of probability $p$ costs $1/p$ trials and occurs with probability $p$. The running time need not have a comparable second moment. Rejecting the entire pair of experiments weights labels by $p^2$ instead of $p$.

With exact posterior means for the scalar of SP223 the reading lies in $[0,8]$. Sampling a uniform link and uniform lag over $h$ steps gives mean $b=\sum_{v,i}\widehat D_i/(hd)$. For $b>0$, relative tolerance $\alpha$ and failure probability $\eta$, $8/(\eta\alpha^2 b)$ independent outer trials suffice by Chebyshev, rounding up. Alternatively multiply two independent copies of the difference of underlying marks given the two contexts and active $Y$ values, then halve. This costs four additional posterior draws, gives the same expectation by (1), and has absolute bound eight, with sufficient count $64/(\eta\alpha^2 b^2)$. Constructing $T_i$, sampling conditionals and computing the partition via $\mu$ have not been priced.

## 4. A two-copy lower and a test for where the signal goes

Given $T_i$ draw two independent pairs $(y,w),(y',w')$ from (1) with $L$ integrated out. Set $A=|a_i(y)-a_i(y')|^2$ and $\Delta=\beta(y-y')\cdot(w-w')$. Then
$$
             D_i^*\ \ge\ \tfrac12 E\frac{A}{1+e^\Delta}.             \tag{7}
$$
Indeed disclose the two ordered outputs $w,w'$ and the unordered pair of inputs. Given them the assignments have odds $e^\Delta$ for the displayed assignment against the swap, by cancellation of both side measures. The conditional variance of the first reading is the product of the two probabilities times $A$. Averaging the probability of swapping relative to the actual draw gives twice this product. Disclosure can only decrease expected conditional variance. Ties give no error.

Write $H=\beta(|y-U|^2+|y'-U|^2+|w-U|^2+|w'-U|^2)$. Then $|\Delta|\le H$ and (5) gives $E e^{c H/2}\le C_1$ by Cauchy. Since $E A=2S_i$, for any $K>0$,
$$
 D_i^*\ge\frac{E[A\mathbf1_{H\le K}]}{2(1+e^K)}
         \ge\frac{S_i-C e^{-c K/2}}{1+e^K}                       \tag{8}
$$
for the bounded scalar. The second bound alone loses a spatial factor on summation and even at one link may lose a very small late signal. Retain the first.

One may instead insert a Gaussian cut at the terminal crossing, $G=\sqrt\beta(Y+W)+N$, using fresh standard normal noise $N$ (here a vector, not the time period). Put $a=M_v$, $b=M_{v+1}$, $l=E[a\mid C,G]$. Then
$$
          D_v=4E\operatorname{Var}_N l+
                  4E|E_N l-(a+b)/2|^2 .                         \tag{9}
$$
Gaussian cancellation gives the chain $a,G,W$ given $C$, so $E\langle a,l\rangle=E|l|^2$ and $E\langle b,l\rangle=E\langle b,a\rangle=E|b|^2$. Expand and split the square over $N$ at the actual transported pair. The noise part alone and the uniform coefficient in (2) can each lose the entire physical fraction in [LC224](controls224.md). Even the color bound in GP223 (7) misses the equal-bond example there. These are controls outside Wilson.

## 5. Physical estimate still to be proved

At each sufficiently large inverse spacing $m$ on the proposed $\beta_m\asymp\log m$, take spatial and time lengths to infinity first, using a common limiting subsequence for all integer lags at this cutoff. Keep $s=1$ in SP223 and fix $0<\varepsilon\le1/2$. It suffices to prove for fixed $T,\eta>0$ and every sufficiently late $u$ at that cutoff,
$$
 \liminf_{R,N\to\infty}\ \sum_{v=u}^{u+\lceil Tm\rceil-1}\sum_i
       \widehat D_i(v)\ \ge\ \eta P_u^{\rm lim} .                   \tag{10}
$$
Take the limit inferior on that subsequence. Indeed (3) gives a fractional loss at least $(1-\varepsilon)\eta$. Iterate (taking a smaller $\eta$ if needed), then use SP223 (1) and [DI222 §3](decrease222.md) for the selected reflected space. A sufficient estimate from (8) would replace the left side by the sum of $E[A\mathbf1_{H\le K}]$ with a fixed $K$, allowing a different constant. In contrast to a color criterion, (10) is also necessary up to a constant for this every-wait scalar fraction. An exponential upper just on a subsequence of lags may need less.

For the massless oscillator of GP223 §5 the true summed losses cannot satisfy this all-late-wait fraction, since it implies an exponential upper contradicting the shell lower $c/(\beta u^4)$ for the vector test. Use four identical copies for the scalar as in SP223. The mixed identity also holds there by the same factorization of the Gaussian interaction. In a modal basis the one active conditional $Y_i$ given $W_i$ and the rest of $T_i$ is normal with variance independent of $W_i$. Partition its conditional mean into intervals of length $\sqrt{\varepsilon}$ times its conditional standard deviation. This gives $J\le\varepsilon$ within a label and (3) by the same calculation, now with a countable alphabet. Thus the corresponding coarsened test (10) also fails. A positive-mass product sign passes the true late fraction by (1) of LC224. A shared static label can evade the information change. The unselected vacuum, nontrivial total match and physical edge remain open, as does any extension to general groups.

**Decision.** Study the sum in (8) with its score weights and the loss in (3) in the complementary large-displacement region. The local comparison still needs a lower relative to the surviving score, including signals concentrated on rare mixed contexts. See [source record](reading224.md), [finite checks](mixed224.py) and [ladder controls](controls224.md). Same-family separate-context analysis, without independent or formal verification.
