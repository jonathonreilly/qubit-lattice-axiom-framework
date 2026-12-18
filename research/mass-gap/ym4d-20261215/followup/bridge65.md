# BR65. Two martingales on a Wilson circle with the same distant pin

18 December 2026 UTC. OpenAI, lane identifier GPT-6.3-Astra/max gap-20261215-mini63. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/225b5882ba204c2313b86b4135090cf4d126ace5). Working argument, self-check only. No framework axiom or empirical input.

Use the ordinary four-dimensional isotropic SU(2) Wilson torus, probability Haar, half trace, fixed $\beta>0$. Take any axis as time of period $4d\to\infty$. The other periods are arbitrary integers at least four. Write $U_i$ for the ordered product on **any fixed path** in the transverse row at time $i$, including an open path. Compare products in the same endpoint frames by the two straight temporal transports. Write $D_p(b)$ for the $L^p$ norm of their quaternion chord at separation $b$. Then for fixed integers $b,k\ge1$ and fixed $2\le p<\infty$,
$$
 D_p(kb)\ \le\ (2\sqrt{(p-1)b}+1)D_p(k)+o(1).                  \tag{1}
$$
The additive error tends to zero at fixed inputs, uniformly in the transverse sizes. No Perron approximation, passing seed, choice of phase or assumption about conditioning on an infinite row enters. This removes the seed comparison in [P13 (P13.3)](mart13.md) for these limits. The order of limits matters.

In particular, for $\beta\ge2$, a thin rectangle of length $b$ along a diverging axis and width one in **any** other satisfies
$$
  \limsup\|1-W(b,1)\|_p\le Cp\sqrt{b/\beta}.                       \tag{2}
$$
If both axes diverge through multiples of four, one gets $Cp^{3/2}\sqrt{ab/\beta}$ for the $a$ by $b$ rectangle. Use (1) first with path length $a$ then with path length one, and [H17.3](heat17.md). For (2) the period in the width direction may in particular be the fixed thermal period. These bounds concern the limit of the **ordinary** tori with the indicated sizes.

## 1. Comparison in the frame of one row

Use $X,Y,Z,W$ at $0,d,2d,3d$ and transported neighbours $a,c$ as in [FL64](flow64.md). At a link $e$ write $\ell(x)=\log T^d(x,Y)-\log T^d(x,W)$ for the log kernel ratio, with symmetric physical transfer. Then
$$
 E|\nabla_e\ell(X)|^2\le C\beta\sqrt{(1+\log(1+\beta))/(d-1)} .        \tag{3}
$$
Indeed FL64 §§1–3 use only the common plane size $N$ in row links, six incident faces, three spatial orientations, the circle chain and the compact one-link metric. The number of transverse faces equals $N$ on a rectangle too. Spatial translation invariance bounds a specified orientation by three times the mean in (3) of that proof. Absolute constants absorb this factor.

For a fixed continuous vector function $H(X,a)$ on a finite list of these links,
$$
      \|E[H(X,a)-H(X,c)\mid X,Y,W]\|_p=o(1).                       \tag{4}
$$
This includes components in the **given row frame**. The substitution in [DE64 §2](detect64.md) works without the gauge average. To recall it, replace a list $S$ of row links by $v$ to get $X'$. The conditional means of $\exp(\beta\sum_{e\in S}(v_e-X_e)\cdot a_e)$ and its reverse lie between $e^{\pm2\beta|S|}$ and their log difference is $\ell(X')-\ell(X)$. Indeed only the starting half weight and the first temporal faces change in the bridge, with the same spatial factor in both ratios. Multiply by a bounded continuous function of $X,v$ and integrate in $v$ against Haar. By Cauchy, bounded conditional density ratios for $X_S$ given the rest and pins ($e^{\pm12\beta|S|}$ against Haar), and product Haar Poincaré, the squared second norm is bounded by a fixed constant times the sum of (3) over $S$. The Haar comparison bounds the integral over **both** values of the list. These averaged marks span a uniformly dense class. After multiplying out the common exponential, any measure killing the kernels $e^{\beta v\cdot a}$ kills all polynomial moments by their positive tensor-power expansion paired twice, hence vanishes. Approximate each parameter by an averaged one and use products in the two variables. This proves (4) first at $p=2$ and then by boundedness. Coincidences of path sites in small transverse periods give at most finitely many local patterns.

The same conclusion holds for a fixed $k$-step reading in temporal gauge starting at $X$, reversed in the other direction. Here are the details needed for open colour indices. Fix temporal gauge by successive changes starting at the identity at $X$. On the window use $T_0=D C D$ before gauge projection, with spatial half weight $D$ and $C(x,y)=\prod e^{\beta x_e\cdot y_e}$. The remaining bridge density at the far end of the window is invariant under endpoint vertex gauges as $k<d$. Thus an identity of window kernels works pointwise against this remainder, also with a fixed component at the starting row. There is no averaging of the starting frame.

For each tolerance, the local move of [DE64 §4](detect64.md) produces a uniformly close reading with insertion $A T_0^k$ for a bounded local operator $A$. In brief, approximate the reading by products of row multipliers. Move them back from the last. At a step with local operator $J$ on the right, $D J D^{-1}$ has only a fixed additional spatial collar. On the active coordinates approximate the continuous kernel $C_S D J D^{-1}$ by $A' C_S$ with finite rank $A'$ using the same density in the second variable. Identity coordinates are evaluated by substitution. After restoring factors the residual is $T_0(x,y)$ times a local function of arbitrarily small supremum, since $\min C_S>0$. Stop this term with earlier multipliers unchanged and later steps empty. Choose errors successively to bound the sum of their path suprema, then continue with $D A'D^{-1}$. All supports and tolerances are fixed before $d$ grows. The resulting $(A T_0)(x,y)/T_0(x,y)$ is a continuous one-step reading on a fixed support by cancellation of disjoint factors. This proves the extension by (4) and arbitrary tolerance. The identical move applies backwards.

Now let $P$ be **one** extra row at distance $j\in[d,3d]$ in the positive orientation. The two windows are independent of the extra row conditional on $X,Y,W$, by the two arcs cut at $Y,W$ with $X$ retained. Project (4) again to obtain the same $o(1)$ given $X,P$, uniformly in $j$. In particular for the transported endpoint products at $\pm k$, the two predictions in the frame at zero differ by $o(1)$ in $L^p$. The distant row must be the same in these two conditionings.

## 2. Cancellation along a short segment

Expose the circle as one bridge from a row $P$ at time $-2d$ back to itself at $2d$. On the segment $0,k,\ldots,bk$ transport all products into the frame at zero and denote them by $v_i$ for $0\le i\le b$. Write $g_i^\pm$ for the predictions of the next or previous product transported into the frame at $ik$, given its row and $P$, then moved to the same frame at zero. For internal indices the last result gives $\|g_i^+-g_i^-\|_p=o(1)$, since transport is isometric. The distances to the remote pin are in the required range for all sufficiently large $d$.

In forward order, $v_{i+1}-g_i^+$ are martingale differences. The past exposes $P$ and the path up to $ik$, and the remaining bridge depends just on that row and $P$. In reverse order, $v_i-g_{i+1}^-$ must first be expressed in the frame at $bk$ for the same argument. The **whole reverse sum** can be transported back to zero without changing its length. It would be unsafe to assert reverse predictability of the transport to zero. Each difference has $p$-norm at most $2D_p(k)$ by conditional Jensen applied in its prediction frame. Each boundary discrepancy $v_0-g_0^+$ or $v_b-g_b^-$ costs at most $D_p(k)$.

Write $F,R$ for the two sums in the common frame. Telescoping gives
$$
  2(v_b-v_0)= F-R+(v_b-g_b^-)-(v_0-g_0^+)
                         +\sum_{i=1}^{b-1}(g_i^+-g_i^-).
$$
Each martingale sum costs at most $2\sqrt{(p-1)b}\,D_p(k)$ by the elementary second derivative argument of [P13.2](mart13.md). For a partial sum $M$ and next difference $D'$, the function $(\epsilon+E|M+tD'|^p)^{2/p}$ has zero first derivative at zero and second derivative at most $2(p-1)\|D'\|_p^2$ by Hölder. Sum and let $\epsilon\downarrow0$. This proves (1).

**Finite check.** [Script](bridge65.py) and [log](BRIDGE65.txt) use a positive three-state transfer with a nonconstant Perron vector. They test asymmetric positions relative to the same pin, both predictions by direct enumeration, the projection from two intermediate pins and the sign of the drift in the telescoping identity. The finite drift need not vanish. The Wilson result uses (3) before any limit in the other periods. It gives no uniform estimate for $b,k$ growing with $d$ or a physical mass gap.
