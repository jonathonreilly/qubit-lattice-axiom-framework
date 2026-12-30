# WH304. What survives a physical buffer on Wilson plaquette readings?

30 December 2026 UTC. Working argument given [PR176i (1)](perimeter176i.md) for a **single** rectangle and [HF303 (5)](feature303.md) for the relative assertion only. The frame calculation builds on [W10](ward10.md), [NR288 §2](return288.md) and [TA297 §§1–2](annulus297.md). [Finite controls](wilson304.py). Same-family work, no empirical input or independent verification.

## 1. Uniform over the readout

Use ordinary four-dimensional isotropic pure Wilson SU(2) with probability Haar, cost $\beta(1-\operatorname{Tr} U_p/2)$ per positive face. Take stationary time first on a periodic spatial cube of side $s$. For the physical transfer $T$ with both spatial halves and integrated time links, set $P=\Omega^{-1}(T/\|T\|)\Omega$ and $d\pi=\Omega^2\,dX$, using the positive unit top. Write $F^\circ=F-\pi F$.

There are absolute constants $C,c_0$ such that for large $\beta$, integers $16\le R\le\beta^{3/20}$, $s\ge c_0 R^{4/3}$ and $j\ge 5R$, the following assertions hold.

* Take any $K$ spatial plaquettes at mutual maximum-coordinate torus distances at least $12R$ between basepoints. For every fixed $p>1$, each real $F\in L^{2p}(\pi)$ of their $K$ traces satisfies
$$
            \boxed{\ \|P^j F^\circ\|_2^2\le C_p K R^{-8}\|F^\circ\|_{2p}^2.\ }               \tag{1}
$$
  Degrees, thresholds and the readout may change with the cutoff.
* For a real sum $F=\sum_p a_p F_p$ with one normalized plaquette character per face as in HF303 (5), the supports can touch and overlap. For $0<\alpha_0\le k_p/\sqrt\beta\le\alpha_1<\infty$ and a nonzero coefficient vector,
$$
 \boxed{\ \frac{\|P^j F^\circ\|_2^2}{\|F^\circ\|_2^2}
       \le C_{\alpha_0,\alpha_1} R^{-8}
                            \frac{\|a\|_1^2}{\|a\|_2^2}.\ }             \tag{2}
$$

On $\beta\asymp\log m$, $s=2M$, $M/m\to A_0>0$, take $R=\lfloor\beta^{3/20}\rfloor$. Every fixed positive physical buffer works with cost $\delta=K R^{-8}\asymp K\beta^{-6/5}$. For $\delta\to0$, bounded signals vanish in (1), and the surviving fraction vanishes in (2) for at most $K$ faces. Even the **normalized** indicator of a separated-face event of variance $\sigma^2\ge\delta^b$ for any fixed $b>0$ loses its signal. Indeed (1) bounds the squared surviving fraction by $C_p\delta(\sigma^2)^{-(1-1/p)}$, and we can choose $p$ close enough to one. This is a restriction on matching. Renormalizing **after** the buffer changes the question.

We prove more locally. For one such face $p$ let $\mathcal A$ fix all links outside the spacetime cube of radius $4R$ about its basepoint, leaving all links with both endpoints inside free. Use
$$
 U=\beta\big(1-(\operatorname{Tr}U_p/2)^2\big),\qquad
 \gamma(dt)=2\pi^{-1/2}t^{1/2}e^{-t}\,dt,\quad t>0,
$$
where $\pi$ in the density denotes the number. With $H^2(\mu,\nu)=\int(\sqrt{d\mu}-\sqrt{d\nu})^2$ we obtain for every fixed $1\le q<\infty$
$$
 \boxed{\quad \big\| H^2(\mathcal L(U\mid\mathcal A),\gamma)\big\|_{L^q}\le C_q R^{-8}.\quad} \tag{3}
$$
The average is over the actual exterior. This gives no uniform estimate at adversarial fixed pins.

## 2. Differentiate the force in its own color

Work on a sufficiently long periodic time torus first, in an embedded chart well inside the periods. All local bounds pass to the stationary cylinder. Use the full action $S$. From the basepoint of $p$ use the coordinate-ordered tree paths $G_x$ of W10 and put
$$
 Q_e=G_x U_e G_y^{-1}\quad(e:x\to y),\qquad
 W_f=\sqrt\beta\,\operatorname{Ad}_{G_x}\operatorname{Im}U_f,\qquad X=W_p.
$$
Here $x$ is the starting vertex in each expression. Thus $U=|X|^2$. Constants in moment bounds may depend on the fixed order. We write $O_q$ for a bound in $L^q$. PR176i gives $W_f=O_q(1)$ and
$$
              |1-Q_e|=O_q(\sqrt{1+|x|}/\sqrt\beta).
$$
Indeed moving the appended step into its sorted position exchanges at most three pairs of axial runs, each charged by its actual rectangle chord. More generally any bounded sequence of axial runs of lengths $O(D)$ forming a closed path costs $O_q(\sqrt{D/\beta})$ by sorting the runs. We use a chart of diameter at most a fixed multiple of $L=\lceil R^{4/3}\rceil$, taking $c_0$ large.

For unit face $p$ on the infinite lattice put $h_D=\chi_D d^*\Delta^{-1}p$, $l_D=\chi_D d\Delta^{-1}p$, $b_D=p-dh_D-d^*l_D$ as in TA297. The smooth cutoff is one through radius $D$ and zero past $2D$. W10's Green bounds give potentials bounded by $C(1+|x|)^{-3}$ and first differences by $C(1+|x|)^{-4}$, hence first norms $O(D)$. The annular $b_D$ has differences of orders $a=0,1,2$ bounded by $C D^{-4-a}$. With $v=1/2$,
$$
       (dh_D)_p=v,\qquad \big|\|dh_D\|^2-v\big|\le C D^{-4}.
$$
Indeed the uncut $dh$ is the orthogonal exact-form projection of $p$. Its diagonal is the torus-frequency average of $(|\widehat\partial_1|^2+|\widehat\partial_2|^2)/\sum_{a=0}^3|\widehat\partial_a|^2$, equal to $1/2$. Only the squared tails beyond the inner radius change.

For a real edge array $h$ and a fixed imaginary unit basis vector $i$, let $D_i(h)$ vary $U_e$ by left generator $h_e\operatorname{Ad}_{G_x^{-1}}i/\sqrt\beta$. On each tree path $D_i(h)G_x$ is $G_x$ multiplied on the **left** by $i$ times the signed path sum of $h/\sqrt\beta$. This follows by inserting at each prefix, including inverse steps. Thus $D_i(h)$ leaves the color coefficients of $D_i(k)$ fixed for every $k$. Each $D_i(h)$ has zero Haar divergence. On a link outside the path to its own tail the coefficient is fixed in that link. Otherwise that link is the final inverse step and the variation is right multiplication by a fixed generator with the other links held fixed.

Write $D_i=D_i(h_R)$ and define
$$
 A_{ia}=D_i X_a,\qquad B_{D,i}=X_i-D_i(h_D)S,\qquad B=B_R .
$$
Here the index $D$ of $B_D$ is a radius. In every fixed moment norm,
$$
 \begin{aligned}
 A-vI&=O_q(\beta^{-1/2}),& \operatorname{sym}(A-vI)&=O_q(\beta^{-1}),\\
 D_i(h_D)D_i(h_R) S
     &=\langle dh_D,dh_R\rangle+O_q(\beta^{-1}) &&(D=R,L),\\
 \sum_i D_i B_i&=O_q(R^{-4}+\beta^{-1}). &&
 \end{aligned}                                                        \tag{4}
$$

For the first line each insertion in the target plaquette acts on $i$ by the rotation of a rooted prefix followed by imaginary-part extraction after multiplying the final quaternion. Multiply by the signed $h_e$. The prefix has bounded length. The first variation of a rotation at the identity and the map $a\mapsto a\times\operatorname{Im}U_p$ are skew. The symmetric error is quadratic in the local chord deviations. There is no outer path at the target.

For the second line freeze the transporters at the point of differentiation, as justified above for these same-color derivatives. Each term of the mixed second derivative of the action is a real part with two inserted copies of $i$, including insertions on the same link. The factor $\beta$ cancels. At flat rooted links the sum is the displayed curl pairing. All first derivatives of these real parts in the rooted links vanish there, since by cyclicity the two copies of $i$ multiply to $-1$ and the remaining single insertion is imaginary. Taylor's inequality on unit quaternions therefore bounds the error per face by
$$
 C\sum_{e\in\partial f}|1-Q_e|^2
        \left(\sum_{e\in\partial f}|h_D(e)|\right)
        \left(\sum_{e\in\partial f}|h_R(e)|\right).
$$
Its moment bounds sum by $\sum_{r\ge0}(1+r)^{3+1-6}<\infty$. The last line follows from the first two.

These identities allow an outer estimate to be used before conditioning in a smaller box. Put $t=\|B_{R,i}\|_4$. Integration by parts against $B_{R,i}^3$ gives
$$
 t^4\le t^3\|B_{L,i}\|_4+C t^2(R^{-4}+\beta^{-1}).
$$
Indeed $B_{R,i}-B_{L,i}=D_i(h_L-h_R)S$, this variation misses $X_i$, and $\langle d(h_L-h_R),dh_R\rangle=O(R^{-4})$ by the squared tails. The last assertion follows from Cauchy on the annulus and beyond. Thus to prove for each fixed $q\ge1$
$$
                       \|B_R\|_q\le C_q R^{-2}                           \tag{5}
$$
it suffices to bound $\|B_L\|_q$ by $C_q R^{-2}$ at all even powers $q\ge4$. Indeed the same calculation with $B_{R,i}^{q-1}$ replaces $4,3,2$ by $q,q-1,q-2$ and uses (4) at order $q/2$.

## 3. A tree estimate and the gain from averaging paths

We display fourth moment estimates. Every use of Hölder below permits any fixed larger moment by PR176i at the corresponding order. First,
$$
     \|\langle b_L,W\rangle\|_4\le C(L^{-3/2}+L/\sqrt\beta).
$$
As in TA297 §2 let $A'_e=\sqrt\beta\,\operatorname{Im}Q_e$. The quaternion product expansion gives $W-dA'=O_4(L/\sqrt\beta)$ per face. On any coordinate rectangle in the chart sum $dA'$ by its boundary. The scaled boundary sum differs from the scaled imaginary part of the boundary holonomy by $O_4(L^3/\sqrt\beta)$ using $O(L)$ links and the eighth moments of their chords. The latter holonomy costs $O_4(\sqrt L)$ after scaling by PR176i. Thus each rectangular sum of $W$ costs $O_4(\sqrt L+L^3/\sqrt\beta)$. In each plane take both successive prefix sums and sum by parts twice against the mixed difference of $b_L$. The sum of absolute mixed differences over the chart is $O(L^{-2})$, as claimed.

The tree alone gives $\|B_L\|_4\le C(L^{-3/2}+L^{3/2}/\sqrt\beta)$ by the local force and cube identities of NR288 (3), replacing the per-link chord estimate by $O_q(\sqrt{L/\beta})$. This proves (5) through $R\le\beta^{1/8}$. Here is the improvement to $R\le\beta^{3/20}$.

### Average transports with fixed weights

Retain a matrix $M_x$ mapping colors at $x$ to the root, a convex combination of adjoint transports of paths. We will have
$$
 M_x-\operatorname{Ad}_{G_x}=O_q(\sqrt{L/\beta}),\qquad
 M_y-M_x\operatorname{Ad}_{U_e}=O_q(1/\sqrt\beta)\quad(e:x\to y).       \tag{6}
$$
Start with the tree. For decreasing integer widths $d=L,\lfloor L/J\rfloor,\ldots\ge1$ obtained by division by a large fixed integer $J$, replace the previous matrices $N$ by
$$
 M_x^{(d)}=\sum_z w_d(z-x) N_z\operatorname{Ad}_{U_{z\to x}},
$$
where the weights are uniform on the integer cube of radius $d$ and the added path is coordinate ordered. Pad the chart by the sum of the widths plus a margin, shrinking the region after each operation. All matrices have operator norm at most one.

For a fixed moment order $q$, let $F_d$ be the maximum of $\|N_x\operatorname{Ad}_{U_{x\to y}}-N_y\|_q$ before the operation at width $d$, for $|x-y|_\infty\le2d$. Initially $F_L\le C_q\sqrt{L/\beta}$ by the bounded-run comparison. For $|x-y|_\infty\le a\le d$ compare $M_x^{(d)}\operatorname{Ad}_{U_{x\to y}}$ with $M_y^{(d)}$. Replace each path $z\to x\to y$ by $z\to y$ at cost $C_q\sqrt{d/\beta}$ by the same comparison. In the remaining difference of weights subtract $N_y$ under the sum. The absolute differences of weights sum to at most $Ca/d$ and the anchors are within $2d$ of $y$. Thus the new difference costs at most $C_q\sqrt{d/\beta}+C(a/d)F_d$. At the next width $b=\lfloor d/J\rfloor\ge1$ take $a=2b$, giving
$$
 F_b\le C_q\sqrt{d/\beta}+ C(2b/d) F_d .
$$
Since $J\le d/b<2J$, choosing $J$ large gives $F_d\le C'_q\sqrt{d/\beta}$ inductively. The final width is bounded, proving the second estimate of (6). Each matrix changes by at most $F_d$ in $L^q$ at its step, giving the first by summation. This construction needs no division by a random matrix.

### Change the differentiated action

Put $\widehat W_f=\sqrt\beta M_x\operatorname{Im}U_f$ and use the left generators $h_L(e) M_x^t i/\sqrt\beta$ for $\widehat D_i$. By (6)
$$
        d\widehat W=O_4(1/\sqrt\beta)\ \text{per cube},\qquad
        \widehat D_i S=\langle dh_L,\widehat W^i\rangle+O_4(L/\sqrt\beta).
$$
For the cube, transport its six faces to one vertex along bounded paths. The linear signed sum there differs from zero by products of at least two chord errors before scaling, by the cube identity. Apply the common matrix there. Telescoping (6) along each path gives the asserted bound by Hölder. For the force move each insertion to its face basepoint and use the same telescoping, then $\|h_L\|_1=O(L)$. Orthogonality of the **average** matrix is unnecessary. Both $\widehat W_p-X$ and the change in the $b_L$ pairing cost $O_4(\sqrt{L/\beta})$. The decomposition of $p$ therefore gives
$$
          \|X_i-\widehat D_i S\|_4\le C(L^{-3/2}+L/\sqrt\beta).
$$

To return to the exact tree, put $V=\widehat D_i-D_i(h_L)$ with left generators $h_L(e) a_e/\sqrt\beta$. Then $a_e=O_q(\sqrt{L/\beta})$ and
$$
       \|\operatorname{div}V\|_\infty\le C L/\sqrt\beta,\qquad
       \|V^2 S\|_2\le C L^2/\beta .                                  \tag{7}
$$
Here are details because treating a random frame as frozen in (7) could change the bound.

Expand the averages as a distribution on paths ending at $x$, sampling independent offsets from the finest width out to the coarsest. The path is the tree to the outer anchor followed by one sorted connector per width. Its expected number of traversals of the particular edge $e$ starting at $x$ is bounded. The tree and finest connector contribute at most two. For a coarser connector at width $d$ condition on its offset, leaving random the immediately finer offset of width $b=\lfloor d/J\rfloor$. The connector translates with this offset. There are at most $4d$ translations placing one of its steps on $e$, so the conditional probability is at most $4d/(2b+1)^4$ after also fixing all remaining offsets. The bounds sum geometrically. A derivative of a transported unit color in one link costs at most twice the traversal count. This proves the divergence estimate after summing $|h_L|/\sqrt\beta$.

On any such path the sum of absolute $h_L$ is $O(1+\log L)$ since it is bounded on each axial run by the inverse cube bound. Thus $V a_e=O_q((1+\log L)\sqrt L/\beta)$ by differentiating along the path and using the moment estimate on each $a$. In $V^2S$, differentiating two link factors with the coefficients frozen costs $O_2(L/\beta)$ after summing, by bounded face incidence and $\sum h_L^2=O(1)$. The coefficient derivative multiplies a scaled imaginary face of bounded fourth norm. It costs $O_2(L^{3/2}(1+\log L)/\beta)$ by the first norm of $h_L$, proving (7).

Finally
$$
      E(VS)^4=3 E[(VS)^2 V^2S]+E[(VS)^3\operatorname{div}V]
$$
by Haar integration by parts. This proves $\|VS\|_4\le C L/\sqrt\beta$. Testing with $(VS)^{q-1}$ at even $q\ge4$ uses the same divergence bound and the second estimate of (7) in $L^{q/2}$, available by increasing the moment order there. Hence $\|B_L\|_q\le C_q(L^{-3/2}+L/\sqrt\beta)\le C_q R^{-2}$ on the stated range. This completes (5).

## 4. Two radial integrations

Write $E_*$ for expectation given $\mathcal A$ and $\mu$ for the conditional law of $|X|^2$. The variations $D_i$ are supported strictly inside. Thus for each smooth test $\varphi$ of the interior links
$$
                   E_*[(X_i-B_i)\varphi]=E_*D_i\varphi.               \tag{8}
$$
The larger radius $L$ is absent from this identity. It entered **only** to bound unconditional moments of the smaller residual.

Use a smooth real $|h|\le1$ on $[0,\infty)$ and define the radial vector field $F(x)=x a(t)$, $t=|x|^2$, by
$$
 a(t)=-\frac{\int_0^t(h(u)-\gamma h)\gamma(du)}{t\gamma'(t)},
 \qquad d(t)=e^t\int_t^\infty e^{-u}a(u)\,du ,
$$
where $\gamma'$ here means the density. With $\mathcal L F=x\cdot F-v\operatorname{div}F$ we have
$$
 \mathcal L F=h(t)-\gamma h,\qquad x_i d(t)-v\partial_{x_i}d(t)=F_i(x).
$$
Indeed $(t-3/2)a-ta'=h-\gamma h$ and $d-d'=a$. This uses the two-tail gamma Stein representation in Robert E. Gaunt, Alastair Pickett and Gesine Reinert, [Chi-square approximation by Stein's method](https://arxiv.org/pdf/1507.01707), (2.2)–(2.4) and the proof of Lemma 2.1. Here are all bounds needed for this application.

The displayed fields $F,d$ and their first $x$-derivatives have absolute sup bounds independent of $h$. In fact $|a(t)|+|d(t)|\le C/(1+t)$ by using the lower integral below one and the complementary upper integral above one. The equations bound $t a'$ and $\sqrt t\,d'$. Under the centered Gaussian of covariance $vI_3$ their second norms are at most $C\|h\|_{L^2(\gamma)}$. To see this, two Gaussian integrations by parts give for smooth vector fields $G$
$$
 E(\mathcal L G)^2=v E|G|^2+v^2 E\sum_{i,k}\partial_i G_k\,\partial_k G_i .
$$
Apply first to $F$ with symmetric derivative, then to $G=e_i d$ and sum over $i$. One may cut the fields off at large radii before integration and pass by the first derivative bounds. All the squared norms are radial after summing components.

Apply (8) first to $F_i(X)$, then to $B_i d(|X|^2)$. This gives exactly
$$
 \begin{aligned}
 (\mu-\gamma)h
  &= E_*\left[\sum_{i,k}(A_{ik}-v\delta_{ik})\partial_k F_i(X)\right]\\
  &\quad+ E_*\left[\left(|B|^2+\sum_i D_i B_i\right)d(|X|^2)
        +\sum_{i,k} B_i(A_{ik}-v\delta_{ik})\partial_k d(|X|^2)\right].
 \end{aligned}                                                        \tag{9}
$$
Here $\partial_k d(|X|^2)$ denotes an $x$ derivative evaluated at $X$. Only the symmetric part of $A-vI$ occurs in the first line. Set
$$
 W_*^2=E_*\left[
       |\operatorname{sym}(A-vI)|^2+|B|^4+
       \left|\sum_i D_i B_i\right|^2+|B|^2|A-vI|^2
             \right].
$$
By (4)–(5), Hölder and conditional Jensen, $\|W_*^2\|_{L^q}\le C_q R^{-8}$. For each of the radial magnitudes of the fields and derivatives in (9), its second norm under $\mu$ is at most its second norm under $\gamma$ plus the sup norm times $H=H(\mu,\gamma)$ by the triangle inequality on square roots. Consequently
$$
             |(\mu-\gamma)h|\le C W_*(\|h\|_{L^2(\gamma)}+H).
$$
This deterministic inequality holds for almost every exterior simultaneously over tests. For example one can first work with each fixed exterior in the finite-volume Gibbs conditional density. Smooth bounded tests can then approximate bounded measurable ones in $L^2(\mu+\gamma)$ without increasing the sup bound. Take $h=(\sqrt{d\mu}-\sqrt{d\gamma})/(\sqrt{d\mu}+\sqrt{d\gamma})$ against a common dominating measure, zero on a null denominator. The left side equals $H^2$ and $\|h\|_{L^2(\gamma)}\le H$. This proves (3) by division when $H>0$.

## 5. Return to actual row functions

Map $t$ to $2\sqrt{(1-t/\beta)_+}$ for the positive trace branch. The conditional probability of the negative branch has $L^q$ norm $O_q(\beta^{-2})$ by conditional Jensen and the $4q$ face chord moment. Coupling to the positive branch, $H^2\le2\,\mathrm{TV}$ and the triangle inequality give the same bound (3) for the trace against the pushforward of $\gamma$. The squared Hellinger distance decreases under a common measurable map by Cauchy on fibers.

For separated faces fix the exterior of the **union** of the $K$ interiors. No plaquette meets two interiors. Given this exterior the interior laws are independent and each conditional law uses exactly its own boundary. These are finite Gibbs conditionals, also on the stationary cylinder by passage from tori since the fixed-region kernel depends continuously on the neighboring links. Squared Hellinger distance to the product reference is at most the sum of the individual squared distances by multiplication of affinities. Consequently for the conditional joint trace law $\mu_1$ and an independent copy $\mu_2$ sampled from a second exterior, $\|H^2(\mu_1,\mu_2)\|_{L^q}\le C_q K R^{-8}$ by the triangle inequality through the common product reference. The two exterior samples need no common interior. Use
$$
 |(\mu_1-\mu_2)F|^2\le 2 H^2(\mu_1,\mu_2)
                  \,(\mu_1+\mu_2)|F^\circ|^2
$$
by Cauchy on square roots. Half the expected left side is the variance of the conditional mean. On the right use Hölder with $q=p/(p-1)$ and conditional Jensen on the second factor. This uses moments only on the actual Wilson law, including for an unbounded readout. The entire row at time $j$ is exterior. Project onto that row and use reversibility, giving (1) for the true stationary $P$. For (2) use (1) separately on each face with moment exponent two and $|F_p|\le1$, the triangle inequality, and
$$
       \|F^\circ\|_2^2\ge\langle F,(I-P)F\rangle\ge c\|a\|_2^2
$$
by HF303 (5).

For any normalized row survivor $g$, however rare its support or long its prior wait, $|\langle F^\circ,P^jg\rangle|\le\|P^j F^\circ\|_2$. Equivalently the squared projection of $F^\circ$ on $P^j\ge u>0$ costs at most the right side of (1) divided by $u^2$, with the analogous normalized statement for (2). At $j/m\to a>0$, $u=e^{-Ej/m}$ tests every fixed bounded physical energy range $[0,E]$. No estimate of the slowest ratio follows for a state orthogonal to the tested family.

## 6. A longer window with the free coefficient

Let $U_j$ be the time translate of $U=|X|^2$. As a consequence, on the same side and radius assumptions,
$$
 \begin{aligned}
 0\le\operatorname{Cov}(U,U_j)&\le C(1+\min(j,R))^{-8}\qquad(j\ge0),\\
 j^8\operatorname{Cov}(U,U_j)&\longrightarrow 6/\pi^4
                        \qquad(j\to\infty,\ j^2=o(R)).
 \end{aligned}                                                        \tag{10}
$$
Indeed all fixed moments are bounded by PR176i. For the upper use positivity, the squared norm at $\lfloor j/2\rfloor$ and (1) at radius $\min(R,\lfloor j/10\rfloor)$ whenever this is at least 16.

For the limit write $f=U_j-EU_j$. Apply (8) to $X_i f$, $B_i f$ and $D_i f$ and sum. The exact result is
$$
 \operatorname{Cov}(U,U_j)
   = E[(\operatorname{tr}A-3v+\sum_i D_i B_i+|B|^2)f]
     +\sum_i E[D_i^2 f+2 B_i D_i f].
$$
The first term is $O(R^{-4}+\beta^{-1})$ by (4)–(5). Put $S_j=\beta(1-\operatorname{Tr}U_{p_j}/2)$ for the single translated face. Here $c_j=(dh_R)_{p_j}$ is the uncut projection entry for large $j$ in this range. Moving each of four insertions to the translated face basepoint gives
$$
        D_i S_j=c_j W_{p_j}^i+O_4(j^{-5/2}/\sqrt\beta),\qquad
        D_i^2 S_j=c_j^2+O_2(j^{-5}/\beta).
$$
The first error uses $h_R(e)=O(j^{-3})$ there and prefix chords $O_8(\sqrt{j/\beta})$. The second is the single-face Hessian bound from (4). Since $U_j=2S_j-S_j^2/\beta$ and $0\le S_j\le 2\beta$ with bounded fixed moments, $D_i f=O_2(j^{-4})$ and $E D_i^2 f=2c_j^2+O(j^{-5}/\beta)$. Thus the mixed term costs $O(R^{-2}j^{-4})$ and all errors are $o(j^{-8})$. As in [DS297 §4](decode297.md) and TA297 §4, $j^4 c_j\to \int_{\mathbb R^3}(z_1^2+z_2^2)e^{-|z|}\,d^3z/(2|z|(2\pi)^3)=1/\pi^2$. This proves (10).

In particular at $s\ge c_0\beta^{1/5}$ the limit applies through $j=o(\beta^{3/40})$, extending the coupling range of TA297 there. Its compact moment argument applies unchanged to every fixed multiple of this $j$, including the endpoint at zero. The upper in (10) reaches $j$ of order $\beta^{3/20}$. Neither range reaches fixed positive physical time on logarithmic tuning.

**Controls and decision.** In the comparison $X=G+z$ with $G$ centered Gaussian of covariance $I_3/2$ and deterministic small $z$, the test $e^{-|X|^2}$ changes in mean by $2^{-3/2}(1-e^{-|z|^2/2})$ in absolute value. Hence squared radial Hellinger is at least $c|z|^4$, so a displacement of size $R^{-2}$ alone would not justify a better power. In the opposite direction, tensoring the Wilson comparison with an independent fair sign of ratio $e^{-E/m}$ preserves all these readout bounds. A fixed $E>0$ gives a gapped extra mode. Taking instead $E=m/s$ produces a collapsing one as $s/m\to\infty$. A countable family at energies $1/n$ on the independent product law even has a simple constant invariant and no gap, as seen on the finite sign products. These enlarged comparisons are outside the Wilson class. Keep (1)–(2) as exclusions of raw matching at low complexity. The missing step is to bound the loss on the surviving normalized signal, including signals with vanishing initial overlap. The ordinary compact heat, nontrivial total interacting match, simple limiting vacuum and physical edge remain open.

**Source scope.** The branch comparison used MA59, CR59, CR60, TA297 and HF303. Searches on main and open pull requests for Wilson radial Stein, chi-square conditional plaquette and plaquette total variation, and in the literature for conditional Wilson plaquette Gaussian approximation, did not locate this estimate in the returned excerpts. The gamma equations and their derivative bounds above were derived directly after checking the cited primary text. No priority claim.
