# EC225. A direct entropy loss at the mixed Wilson cut

27 December 2026 UTC. Working proof under the same finite torus hypotheses as [MC225](mixed225.md). One can work directly with the two actual rows of [CT222 (5)](cycle222.md). There is no pilot, early prefix, auxiliary noise, degree truncation or rate conversion in this estimate. In the order specified below the local loss coefficient has **integrable reciprocal** at every position. It is simultaneous for all input densities. The spatial spread of the surviving information is still unknown.

## 1. Statement for the ordinary trace

Write $X=X_0$, $L=X_1$, $Y=X_{1+v}$ and transport $X_{2+v}$ to the frame of $Y$ as $W$ by the actual crossing links. Use $v\ge2$, $v+2<N$, side $s$, $V=s^3$, $Q_v=I(L;Y\mid X)$ in nats. At a mixed step set
$$
 T_i=(X,W_{<i},Y_{>i}),\qquad y=Y_i,\quad w=W_i,\qquad
 B_{v,i}(t)=I(L;y\mid T_i=t).
$$
Use the cyclic order of §2. For each link there is a measurable $0<\gamma_{v,i}(T_i)\le1$ with $E\gamma_{v,i}^{-1}\le C$ uniformly in all parameters, such that
$$
 \begin{split}
 Q_v-Q_{v+1}
  &=\sum_i E\{B_{v,i}(T_i)-I(L;w\mid T_i=t)|_{t=T_i}\}\\
  &\ge\sum_{i} E[\gamma_{v,i}(T_i)\,B_{v,i}(T_i)]\\
  &\ge c\sum_{i}(E\sqrt{B_{v,i}(T_i)})^2.          \tag{1}
 \end{split}
$$
Here the braces use conditional information as a function of the conditioning record. The second line holds termwise. Both $B$ and each loss are at most $24\beta$ even conditionally. Indeed each conditional density of $y$ with or without $L$ lies in $[e^{-12\beta},e^{12\beta}]$ relative to Haar by the six-face full conditional and projection.

The [MX224 §1](mixed224.md) Haar change of variables applies with $C=X$. Conditional on $T_i$, the joint law is proportional to
$$
                  Q(dL,dy)e^{\beta y\cdot w}R(dw).
$$
The past carries $L$, the future closes to $X$, and no second arc through $X$ remains open. The conditional transition $y\to w$ is independent of $L$. Both spatial half weights and the true trace normalization enter before conditioning. The last mixed row gives the original $Q_{v+1}$ since the future kernel with the temporal rotations integrated is separately invariant and the likelihood of $L$ given $X,W$ is invariant under the late vertex group. The first line now follows from the chain rule on replacing one coordinate at a time. The last line is Cauchy. It remains to prove the conditional bound and its moment.

## 2. A cyclic order and two families of extra cubes

For each spatial axis choose a cyclic function $h_a$ valued in $\mathbb Z/12$ with forward increments 1 or 2. Indeed $[s,2s]$ contains a multiple of twelve for $s\ge8$. Use increments summing to it. Sort the spatial edges $(x,i)$ by increasing representative
$$
                 r(x,i)=\left[\sum_a h_a(x_a)+4(i-1)\right]_{12}
                   \in\{0,\dots,11\},
$$
breaking ties arbitrarily. When $r\le5$, take a transverse direction $j$ with $4(j-i)=4$ modulo twelve. The three other edges of the positive $j$ square have displacements $4,4+\delta_i,\delta_j$ in the ordering key, where $\delta$ denotes the increment for the indicated step. All are strictly later since no wrap occurs. When $r\ge6$ choose $4(j-i)=-4$ modulo twelve and use the negative $j$ square. The displacements $-4-\delta_j,-4+\delta_i-\delta_j,-\delta_j$ are between $-6$ and $-1$. Thus among the four $k_j$ in MC225 at least one is 0 or 3. No assumption about spatial parity enters.

Take the twenty faces of MC225 (2), and retain the central temporal face as well. For **each** noncentral face use a detour through the five other faces of an adjacent cube. Its chord is bounded by the sum of the five new chords, by successively sweeping the boundary across these faces and using bi-invariance.

* For each spatial face at $Y$ or $W$ extend one step in time away from the crossing.
* Write the central edge as $0\to e_i$. For each signed transverse unit step $j$ extend the temporal face at $j\to e_i+j$ one further step along $j$. Extend the temporal faces of the two spokes in this square by $-e_i$ at 0 and $+e_i$ at $e_i$.

No new face is among the original twenty-one. At each of the two outer time steps only the temporal face at the central edge repeats, four times. At the crossing the four cubes at each end share the temporal face over that axial extension, also four times. All other new faces occur once. Indeed the latter twelve cubes have spatial bases consisting of the four squares beyond the parallel edges and four beyond each end, with no further shared edges except the two extensions just counted. In the squared chord Cauchy inequalities give each repeated term weight $1/4$, the others weight one. The sum of reciprocal weights in any cube is at most eight. Thus the extra faces pay at least $1/8$ of the original noncentral actions. There are $21+100-12=109$ distinct faces. Their total action dominates
$$
 \tfrac{\beta}{2}\left[
  \sum_j a_j|y-U_j|^2+\sum_j b_j|w-U_j|^2+|y-w|^2\right],\qquad
 a_j=\frac{9}{8(1+k_j)},\qquad b_j=\frac{9}{8(4-k_j)} .
$$
Use MC225 (2) for the twenty terms. Put $A=\sum a_j$, $B=\sum b_j$. Then
$$
                   (1+A)(1+B)\ge4697/512>(1+101/50)^2 .
$$
By symmetry fix a zero among the $k_j$. The logarithm of the product is concave in the empirical proportions of the remaining three values. It suffices to check those three all equal to 0, 1, 2 or 3. The minimum occurs at 1. The order matters for this estimate.

Let $(c,d)$ minimize the bracket in ambient four-space for each variable. Put $x=\sqrt\beta(y-c)$, $z=\sqrt\beta(w-d)$. Subtracting the nonnegative minimum leaves the lower
$$
 F(x,z)=\tfrac12[(A+1)|x|^2+(B+1)|z|^2-2x\cdot z]
 \ \ge\ d_0\,x\cdot z,\qquad d_0=101/50.
$$
Set $R=2F/d_0$. The square root is a norm and
$$
 \Delta=(x-x')\cdot(z-z')\le(\sqrt R+\sqrt{R'})^2/2,\qquad
 \lambda=201/200,\quad M(T_i)=E[e^{\lambda R}\mid T_i],\quad EM\le C.  \tag{2}
$$
Indeed $2\lambda/d_0<1$ and the cluster argument of MC225 (3) applies with width six. Each coordinate span is at most four. Even if doubling fails on some axis the copy count is at least the site count divided by $12^4$. The estimate averages over the ordinary period. Shifting centers changes neither the conditional odds nor $\Delta$.

## 3. Entropy for all inputs on one conditional channel

Fix $T_i$. Denote the resulting joint law by $P$, marginals by $\mu,\nu$ and $r=dP/d(\mu\otimes\nu)$. Use $x,z$ of (2). The crossed-errors proof [MC225 (4)–(6)](mixed225.md) only uses the upper on $\Delta$ in (2) and gives for every real $h=h(x)$
$$
            E\operatorname{Var}(h\mid z)
                  \ge c M^{-\kappa}\operatorname{Var}(h),
             \qquad \kappa=\lambda/(2\lambda-1)=201/202.           \tag{3}
$$
For an independent pair from $P$, interchanging the second coordinates gives the pointwise identity
$$
  1/r(x,z)=E_{P'}e^{-\Delta},\qquad
  r(x,z)\le M^{5/2}e^{5R/8},\qquad
  \|r\|_{L^{5/2}(\mu\otimes\nu)}\le M^2 .                         \tag{4}
$$
For the second use $\Delta\le5R/8+5R'/2$, Jensen and $E R'\le\log M/\lambda$. For the third integrate $r^{3/2}$ against $P$, using $15/16<\lambda$.

Let $f\ge0$ have $\mu$-mean one and finite entropy, $g(z)=E[f\mid z]$, and $\Phi(t,u)=t\log(t/u)-t+u$ with the usual extended values. Put
$$
       H=E\Phi(f,1),\quad D=E\Phi(f,g)=H-E\Phi(g,1),\quad
       a=\operatorname{Var}(\sqrt f).
$$
Then $0\le a\le1$ and $D\ge E(\sqrt f-\sqrt g)^2\ge c M^{-\kappa}a$ by (3) and projection. Also $E(\sqrt f-1)^2\le2a$, and likewise for $g$ by Jensen. For either density its mass where it exceeds four is at most $8a$.

We show $H\le C D+C(1+\log M)a$. Let $U=e^{40}M^{40}$. Below $f\le U$, use $\Phi(f,1)\le(2+\log U)(\sqrt f-1)^2$ as in [OL222 (1)](link222.md). Above $U$ and with $g\le f^{19/20}$, one has $\Phi(f,g)\ge f\log f/40$. On the remaining set,
$$
          f\log f\le C U^{-1/20} f^{11/20}g^{11/20},
$$
since $(1+19/20)11/20=429/400>1+1/20$ and $f>U$. Both densities exceed four there. Apply Hölder in product measure with (4) and exponent $5/3$ on the product of the two powers and the two separate restrictions to values above four. Since $(5/3)(11/20)=11/12<1$, the resulting bound on this part of $H$ is at most
$$
             C U^{-1/20} M^2 (8a)^{6/5}\le C'a.
$$
Thus
$$
 \boxed{\quad D\ge \gamma H,\qquad
   \gamma=\frac{c M^{-201/202}}{1+\log M},\qquad
   E_{T_i}\gamma^{-1}\le C .\quad}                               \tag{5}
$$
The last assertion follows from $M^{201/202}(1+\log M)\le C M$. The same holds for any fixed power of $\gamma^{-1}$ strictly between one and $202/201$. No bound on $\sup f$ was used. Take $f$ the density of $y$ given $L,T_i$ relative to its law given $T_i$, for each $L$ separately. The analogous density at $w$ is $g$ by the conditional Markov property. Integrate (5) over $L$ given $T_i$ to prove (1).

**Tensor products.** For a fixed context and $n$ independent copies of this channel the same $\gamma$ works relative to the product reference, even for an arbitrary input density on the product. By the output chain rule, apply (5) at each coordinate conditional on the preceding outputs. Its input divergence averaged over this conditioning is at most that conditional on preceding inputs by convexity, since the earlier noises are independent. Sum by the input chain rule. Different fixed contexts give the smallest individual $\gamma$ by this proof. No such independence is asserted between the successive mixed steps. For direct sampling one may draw a uniform lag, edge and true field and read $\gamma\log[p(y\mid L,T_i)/p(y\mid T_i)]$. This estimates the middle sum in (1) averaged over indices. The log ratio is signed with absolute bound $24\beta$. At positive mean $b$, relative tolerance $\alpha$ and failure probability $\varepsilon$, $\lceil(24\beta)^2/(\varepsilon\alpha^2 b^2)\rceil$ independent outer trials suffice by Chebyshev. Evaluating the normalized conditional densities, $M$ and a valid absolute constant in (5), and sampling, are additional costs. One can omit the constant and leave it in the inequality instead.

## 4. Physical interval and falsification

At every sufficiently large $m$ with $\beta_m\asymp\log m$, take $s,N\to\infty$ first along a single locally convergent sequence. Then $Q_v/V\to\delta_v(\nu_m)$ at each fixed $v$ by CT222 §3. For fixed $T_0>0$ put $h=\lceil T_0m\rceil$. A sufficient lower for the late test, with a fixed $\eta>0$ for **every** sufficiently late $u$ at that cutoff, is
$$
 \liminf_{s,N\to\infty}V^{-1}
    \sum_{v=u}^{u+h-1}\sum_i (E\sqrt{B_{v,i}(T_i)})^2
                         \ \ge\ \eta\,\delta_u(\nu_m).              \tag{6}
$$
Indeed (1) yields a uniform fractional decrease. Iteration from the first such wait gives an exponential upper with physical rate bounded below, hence the selected-component implication in [DI222 §3](decrease222.md). One may keep the stronger middle line of (1). This does not remove a static label already read by $X$ or ensure the interacting matching hypotheses.

In the independent massless Gaussian comparison of [GP223 §5](pilot223.md), the conditional squared correlation of $X_1,X_{1+v}$ given $X_0$ for a mode with ratio $r=e^{-\omega}$ is $r^{2v}/\sum_{j=0}^v r^{2j}$. On $1\le v\omega\le2$ it is at least $e^{-4}/(v+1)$. The infinite-period shell contributes at least $c/v^4$ per volume in the limit, so the true fractional decrease fails. More directly the modal mixed $B$ in that basis is deterministic and equals the information of that mode. Its conditional retention can approach one. The twenty-face or cube input and (5) with a bounded average inverse would be false there. **Equation (6) alone is not a discriminator on arbitrary dynamics.** Use it together with (1). For a stationary product of fair signs with ratio $r=e^{-M_0/m}$, $M_0>0$, the information per sign is $H_{\rm bin}((1+r^{v+1})/2)-H_{\rm bin}((1+r^v)/2)$ by the Markov property, asymptotic to $(1-r^2)r^{2v}/2$ at fixed cutoff. Its true late fraction is positive over the physical interval. The single-site contraction constant need not be uniform for this control either.

The rare mixture of MC225 §3 still warns against replacing $(E\sqrt B)^2$ by $EB$. For example on a revealed bad context of probability $p$, put two fair signs through a crossover of probability $p$, taking $L$ to be the input. Use a constant signal elsewhere, or independent signs with independent $L$. On the bad context $B=\log 2$ but the actual loss is $H_{\rm bin}(p)$. A loss coefficient of order $p$ is valid even for all densities by writing the channel as a mixture of identity and an independent redraw and using entropy convexity. Its reciprocal has bounded mean. One can take the context probability $p^2$ for a bounded second moment. Thus the distinction persists even with additional moment slack, outside Wilson.

**Decision.** Estimate the spread across the mixed contexts and the total incoming information simultaneously. One concrete stronger target is $\sum E B_{v,i}\gtrsim V\delta_u$ and $\sum E B_{v,i}^2\lesssim (V/h)\delta_u^2$ over the same interval after normalization and passage to the limit. Interpolation gives (6), since $(E B)^3\le(E\sqrt B)^2 E B^2$ and Hölder over the $3Vh$ positions yields the claim. Concentration on fewer positions may violate this stronger test even when (6) holds. Preserve (6) as the primary comparison. No physical loss fraction, unselected uniqueness, nontrivial total construction or general-group result follows unconditionally.

[Reproducible checks](entropy225.py) test the order, faces, constants and entropy identities. Same-family working calculation with separate-context criticism. No independent or formal verification.
