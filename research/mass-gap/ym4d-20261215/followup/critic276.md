# CA276. One affinity with a critical probability of retaining the original pair

29 December 2026 UTC. Working follow-up to [MD275](motion275.md) and [LT275](tail275.md), with [finite controls](critic276.py). Same-family, no empirical assumptions or independent verification.

## 1. A bounded comparison

Use LT275 §1's ordinary isotropic four-dimensional pure SU(2) Wilson circle, full spectrum, spatial cube $s=2M$, $n=12s^3$, $8\mid M$, $8\mid j$ in $[M/2,M]$ at fixed coupling and [UV235](outside235.md) tuning. In MD275 notation $G=G_j$, $\Delta=\Delta_j$, $h^2$ is the opposite display density relative to the actual product marginal, and $\|h\|_2=1$, $\int h\le e^{-G/2}$. Put
$$
 c=19/20,\qquad a=1-c^2=39/400,\qquad d=\sqrt a/c,\qquad
 L=21/200,\qquad \eta=10^{-8}.
$$
With probability $a$ retain both original displays. Otherwise run two independent transitions at a common time and forget which branch and time were used. The resulting density is $k=a h^2+c^2\bar k$. Take either MD275 evolution, with $U$ uniform on $[0,1]$ independent of all fields:
$$
\begin{array}{c|cc}
 &\text{time in second branch}&q\\ \hline
 I& \eta\sqrt{M/n}&\eta\sqrt{M\Delta}\\
 \alpha(I+\Sigma)^{-1}&\eta M U &\eta M\Delta .
\end{array}
$$
The second row also permits [CM275 (4)](metric275.md). For an [AR276 (1)](anchor276.md) lifted update fixing an anchor at distance $0\le r\le j/2-2$ from a crossing endpoint set $\ell=2r+1$, $D=G_{j-\ell}-G_j$, $q=\eta M D/\ell$, and take $\lfloor\eta M U/\ell\rfloor$ steps in the second branch. This version uses the fixed-step overlap lower $e^{-2kD}$ at step $k$, and permits a different admissible $\ell$ at each period.

In any one column a sufficient test is
$$
 \boxed{\qquad A=\int\sqrt k\ge c \quad\text{on at least }M/32\text{ periods}
 \quad\Longrightarrow\quad G_M<L<\log(10/9)\quad}                 \tag{1}
$$
eventually. No separate log-likelihood tail enters. This changes the clock of LT275.

For proof write $k_u$ for the density in the second branch before forgetting $U=u$. In the first row set $v(u)=1$, in the others $v(u)=u$. By MD275 §2 and Jensen, or the stated lifted overlap and rounding down, $\langle h,\sqrt{k_u}\rangle\ge e^{-2qv(u)}$. Minkowski applied to the function of the random branch and time, integrated against $h$, gives
$$
 \sqrt{a+c^2\phi(q)}\le\langle h,\sqrt k\rangle,\qquad
 \phi(q)=\int_0^1 e^{-4qv(u)}\,du .
$$
In the lifted case we can keep $\phi_*=\int_0^1 e^{-4D\lfloor\eta M u/\ell\rfloor}\,du\ge\phi(q)$ instead. If $G\ge L$ and $A\ge c$, put $x=e^{-G/2}<c$. Resolve both unit vectors against constants and use Cauchy on their orthogonal parts. Their scalar projections lie in $[0,x]$ and $[c,1]$ respectively, so their inner product is at most $cx+\sqrt a\sqrt{1-x^2}$. Squaring and rearranging gives
$$
 \phi(q)\le R(G):=1-(\sqrt{1-x^2}-dx)^2\le c^{-2}x .                \tag{2}
$$
The last inequality follows by Cauchy on $(1-d^2,2d)$ and $(x,\sqrt{1-x^2})$. The same upper holds for $\phi_*$.

For $G\ge L$, $x\le 1-L/2+L^2/8<.949$, $d<.3287$ and $\sqrt{1-x^2}>.3152$, hence $1-R(G)>10^{-5}$. Thus $q\ge1/400000$ since $\phi(q)\ge1-4q$. For $G\ge1$ the identity row gives $q\ge G/16$ by (2). In either uniform row $\phi(q)\ge1/(1+4q)$ by $e^{4q}\ge1+4q$, giving $q\ge(c^2 e^{G/2}-1)/4\ge G^2/64$ by the first three series terms.

Suppose $G_M\ge L$. Group successes into $[L,1)$ and $[b,2b)$ for $b=1,2,4,\ldots$. The identity row spends $\Delta=q^2/(\eta^2 M)$ per success. The two uniform rows spend $D=\ell q/(\eta M)$ with $\ell=1,D=\Delta$ for the continuous one. In each bin choose the largest remaining successful $j$, discard every success in $(j-\ell,j]$, and repeat. The selected intervals are disjoint and cover that bin's successes. Apart from the earliest selected interval, the decrements sum to at most the bin width since they all start at or after a same-bin endpoint. The earliest intervals cost $O(\log s)$ periods for the two continuous evolutions by $G_2=O(\beta s^3)$. For the lifted version $\phi_*\ge\min(1,\ell/(\eta M))$ from zero steps, so (2) bounds their combined lengths by
$\eta M(1+c^{-2}\sum_b e^{-b/2})<4\eta M$.
The remaining successes number at most
$$
 M\eta^2(400000^2+512)\quad\text{or}\quad
 M\eta(400000+128)
$$
respectively, summing $\sum_b b^{-1}=2$. This contradicts the stated count, proving (1).

## 2. The price at large heat and a failure for smaller atoms

Subadditivity of the square root shows every success requires
$$
        1-\int\sqrt{\bar k}\ \le\ d\int h\ \le\ d e^{-G/2}.           \tag{3}
$$
No fixed lower on the original affinity alone is implicit. On $N\ge2$ uniform labels let $h^2=N\mathbf1_{\{x=y\}}$, so $G=\log N$. Retain the copied pair with probability $w$ overall, otherwise redraw independently. Projecting on the diagonal gives
$$
 A=\frac{\sqrt{1+(N-1)w}+(N-1)\sqrt{1-w}}{N},\qquad
 A\ge c\iff w\le a-\frac a{N-1}+\frac{2c\sqrt a}{\sqrt{N-1}}.        \tag{4}
$$
Indeed the diagonal probability under $k$ is $w+(1-w)/N$ and its upper at equality is $(c/\sqrt N+\sqrt{a(1-1/N)})^2$. At this threshold the second branch retains fraction $(w-a)/c^2$ and its affinity deficit is asymptotic to $d/\sqrt N$ by the same formula. Thus (3) is sharp in scale. Increasing the atom to a fixed $a'>a$ already forces $\int h\ge(c-\sqrt{1-a'})/\sqrt{a'}$ at any success.

For a converse under only the abstract spectral and energy hypotheses, use $N=\lceil e^M\rceil$, $\Pi$ the uniform projection, and take the positive symmetric transfer
$$
 R=[\Pi+e^{-1/\sqrt M}(I-\Pi)]\otimes[vv^\top+e^{-1/M^2}(I-vv^\top)],
 \qquad v=(\sqrt{1-\epsilon},\sqrt\epsilon)^\top,\quad 0<\epsilon<1.
$$
The second factor can have arbitrarily small stationary weight. It violates fixed fractional loss at time $M$. With $Z_j=\mathrm{Tr}\,R^j$, $p=\mathrm{diag}(R^j)/Z_j$, $h(x,y)=R^{j/2}(x,y)/\sqrt{Z_j p(x)p(y)}$, the marginal and kernel norm identities hold exactly. Since $Z_j=(1+(N-1)e^{-j/\sqrt M})(1+e^{-j/M^2})$, uniformly $G_j\sim M$, $\Delta_j\ge1/(2\sqrt M)$ eventually.

Take any fixed law of the relative time $T/\tau\ge0$ with atom strictly below $a$ at zero, including the MD275 law. Use the reversible full-display redraw semigroup $P_t=\Pi_p+e^{-Bt/\tau}(I-\Pi_p)$ where $\Pi_p$ projects onto constants. In either continuous column at its own time scale $\tau$, the one-coordinate energy is at most $B/\tau$, hence obeys the corresponding MD275 budget eventually for any fixed $B$. The output is $1+w(h^2-1)$ with $w=E e^{-2BT/\tau}$ by the marginal identities. Take fixed $B$ large enough to make $w<a$ by dominated convergence. Then $A\ge\sqrt{1-w}>c$ on **every** period although the physical contraction fails. This rules out discarding the tail at smaller fixed atoms from the abstract inputs alone. The redraw is a jump process, without the Wilson geometry or local diffusion.

Compare Youjia Wang and Michael C.H. Choi, [Example 3.6, equations (50)–(55), pp. 35–36](https://arxiv.org/pdf/2407.06982#page=35), on Pak's example. They mix a finite reversible transition with the stationary projection. Their power formula follows from $P\Pi=\Pi P=\Pi$ and idempotence. Their conclusions on cutoff require additional asymptotic assumptions, including TV cutoff and scale separation for the original family. Here only the projection algebra is used, directly on both outputs.

## 3. Discrimination and scope

The continuous columns still fail LT275 §2's six-mode massless scalar test, which holds at every time up to the indicated scale. For the lifted version on that same Gaussian model, write $f_i$ for a normalized displayed unit mode of variance one, with raw display variance $v_0\ge M/2$. At an anchor $Y$ the conditional variance is bounded by
$$
 E\operatorname{Var}(f_i\mid Y)\le [1+2E(X-Y)^2+2E(U-Y)^2]/v_0
 \le(4r+3)/v_0 .
$$
Use the corresponding modes of the two neighboring rows $X,U$ and predict the displayed mode by $2Y/\sqrt{v_0}$. The temporal difference covariance is bounded by the identity since $D(D^*D+\lambda I)^{-1}D^*\le I$ for the periodic difference $D$ and spatial eigenvalue plus mass $\lambda>0$. The two paths to the anchor use $r$ and $r+1$ edges. For products $f_i f_l$ the same upper multiplied by four follows from independence of modes and Gaussian regression, using $2(1-\rho^4)$ for the mean conditional variance of a squared unit normal at correlation $\rho$. A positive self-adjoint Markov operator fixing its anchor dominates conditional projection. Thus these bounds also hold for the corresponding one-step quadratic forms under any fixed mixture of such blocks. Use $(1-x^k)^2\le k(1-x)$ on $[0,1]$, $k\le\eta M/\ell$, and project back to displays. In LT275 (4) the errors on the first and second moments are at most $12\sqrt{6\eta}<.003$ and $144\sqrt{18\eta}<.062$, respectively. This gives $1-A>1/20$ even at correlation $3/8$, and the lower increases thereafter. The massive control passes at large fixed aspect by the same data processing as LT275.

A finite control for the cost of fixing one endpoint uses the symmetric sign transfer with eigenvalues $1,t$, $0<t<1$, and half-step eigenvalue $\sqrt t$. With respect to uniform probability,
$h(z,w)=(1+t^{j/2}zw)/\sqrt{1+t^j}$.
Multiplying the half-step kernels around the circle gives $\ell_0=E[Xz]=(\sqrt t+t^{j-1/2})/(1+t^j)$ and $\rho=E[XU]=(t+t^{j-1})/(1+t^j)$ for the two neighboring signs $X,U$. With conditional projections $P_X,P_U$,
$$
 \|(I-P_X)h\|_2^2=\frac{t^j(1-\ell_0^2)}{1+t^j}
 =\frac{t^j(1-t)(1-t^{2j-1})}{(1+t^j)^3}.
$$
Its ratio to $1-e^{-\Delta}=(1-t)t^{j-1}/(1+t^{j-1})$ tends to one at $t=e^{-1/\sqrt j}$. The first projection loss is sharp to this order in the abstract class. For $K=(P_X+P_U)/2$ one has $Kz=\ell_0(X+U)/2$, while $X+U$ has eigenvalue $(1+\rho)/2$. The exact runner checks this by enumerating the three signs.

**Decision.** Test the single affinity with the critical retained probability. Seek a lower on the mixed affinity under the actual Wilson dynamics, retaining the explicit cost (3). The finite reset obstruction supplies no Wilson upper. On [OR263 (1)](orbit263.md)'s inputs, (1) would give uniform loss after every wait on all larger cubes. The actual bound, total interacting match, unselected vacuum simplicity and physical gap remain open.
