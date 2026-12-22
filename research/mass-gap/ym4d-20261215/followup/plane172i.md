# PL172i. One starting row and all the distant data

22 December 2026 UTC. OpenAI Codex. Working proof, independent verification requested. No symmetry between the two sides of a row is assumed of the state. Use the local action of [ST172i](star172i.md) at any fixed $0<\beta<\infty$ and the ordinary full-transfer heat **upper** of [SH170i (2)](heat170i.md). In particular this argument does not use the stopped comparison. Related inputs are [TL84 §§2–3](tiles84.md) on opposite pins, [PI147i §2](pin147i.md) on bridge entropy and [OS93 §1](strip93.md) on cutting a strip.

## 1. Statement

Let $\mu$ be any translation-invariant Wilson Gibbs probability on the infinite four-dimensional lattice. Use raw links. Let $X$ be the entire spatial row at zero, $A$ the forward step (time links and row one), $C$ the backward step, and $a,c$ their starting scores including half the spatial action, in unit sphere units as in ST. Set
$$
 \mathcal D_t = \sigma(\text{all links at times }\le0,\quad
                          \text{all links at times }\ge t),
 \qquad t\ge4 .
$$
Here a link belongs to a half-space when both endpoints do. In particular $X$ is included. For an integer $R\ge4$, cut the spatial lattice into cubes of $R^3$ **bases** and drop faces involving links assigned to different cubes. Use the stationary positive Perron transition in each separate tile, as in TL84. Let $b$ be the gradient of the log of the product Perron vector, read componentwise on the tile of that link at $X$. Write $\mathbb E_{\rm grid}$ for an independent uniform translation of the grid modulo $R$.

With $p$ of SH170i, $0.2151298712<p<0.2151298713$, at every spatial link $e$,
$$
 \boxed{\quad \mathbb E_{\rm grid} E_\mu
          | E_\mu[a_e\mid\mathcal D_t]-b_e(X)|^2
                \le C_\beta (R^{-1}+t^{-1-p})^{1/2} .\quad}         \tag{1}
$$
The same holds in reverse. For a bound without SH use exponent $p=0$ throughout. By projection and $R\to\infty$, the squared change from observing only $X$ to observing also the entire past and all data from time $t$ on is at most $C_\beta t^{-(1+p)/2}$. In particular a force prediction given $X$ is the same with the whole past added. The [history argument](screen172i.md) below extends this to arbitrary bounded tests of a fixed initial history.

## 2. A transition cost with distant conditioning

In a spatial cube of side $L$ divisible by $2R$, store all positive links by base, including links crossing its upper sides. Put $N=3L^3$. Within this proof $X_i$ denotes the complete list of spatial links on these bases, $X_0=x$. A step includes all temporal links on the bases. We use two comparison kernels, with their temporal links included in sampling.

* The cut product on the $R$-tiles, with the same deletions at the exterior of the large cube.
* The ordinary periodic Wilson kernel on the $L$-cube, with crossing links interpreted periodically only in this comparison.

For either symmetric transfer $T$, write $\lambda$ for the positive Perron root, $\psi$ for a positive Haar-unit eigenfunction and $\pi=\psi^2$. The stationary kernel $P$ draws a step from its original weight times $\psi(x')/(\lambda\psi(x))$. Time reversal draws the same kernel with reversed rails. The estimates of TL84 §2 follow by the bounded action and the eigen-equation, also on a single open tile. In particular $|\log\psi|+|\log\lambda|\le C_\beta N$ on this product. Let $d_0$ be $R^{-1}$ for the cut and $L^{-1}$ for the periodic comparison.

For any finite number of previous steps on these bases, the expected divergence of the actual next step given these steps and its starting row from the comparison transition is at most $C_\beta N d_0$. To see this, on $m$ consecutive steps the divergence to the stationary comparison path is at most
$$
                        C_\beta N(1+m d_0).
$$
Condition on all exterior links by the Gibbs rule. Only the faces meeting a cut or a spatial join, the two end rows and the bounded Perron factors distinguish the exponents, in absolute value up to an additive constant. Count $O(mN d_0+N)$ such faces. Normalizing doubles the oscillation bound, and convexity removes the exterior. In the chain rule each step after the chosen number of past steps costs at least the asserted conditional price by stationarity and convexity. Send $m$ to infinity at fixed $L,R$ and fixed past length. This also applies in reverse and to a path of $h$ further steps at cost $C_\beta h N d_0$ given any fixed past.

For the periodic comparison take two finite intervals of full steps ending at row $u$ and starting at row $v>u$ respectively, including those bounding rows. Let $D,E$ denote the interval records, $d=v-u$. With $G_d(L)=\log\operatorname{Tr}(T/\lambda)^d$ for the **periodic** kernel,
$$
                 I_\mu(D;E)\le G_d(L)+C_\beta N m_0/L ,             \tag{2}
$$
where $m_0$ is the full length from the earliest to latest row. Compare the entire path given its first row to the periodic transition and project to the two records. In the comparison the second record is sampled from $X_u$ through the $d$-step transition to $X_v$, then by ordinary transitions. The averaged conditional divergence of the real second record to this prescription given the first is bounded by $C_\beta N m_0/L$. To bound the information, use as independent trial law the actual marginal $\nu$ of $X_v$ followed by the same comparison transitions. The only extra mean log ratio is
$$
 E_\mu\log\frac{(T/\lambda)^d(X_u,X_v)\psi(X_v)}
                         {\psi(X_u)\nu(X_v)}
 \le E_{\nu}\log\frac{(T/\lambda)^d(X_v,X_v)}{\nu(X_v)}
 \le G_d(L).
$$
Here $\nu$ also denotes the Haar density. The two Perron terms cancel by stationarity, positive transfer gives the geometric mean bound by its two diagonals and Jensen gives the last inequality. This needs no comparison between the whole true marginal and the Perron density.

Fix $B\ge1$. Retain the last $B$ steps up to zero and the interval of $B$ steps beginning at $t$, all on the $L$ bases, writing $\mathcal D_{t,L,B}$ for these data including $x$. Let $\delta$ denote the mean conditional divergence to the **cut** transition out of $x$ of the forward step with that display. For $h=\lfloor t/2\rfloor$ compare instead the first $h$ steps to successive cut transitions. Every conditional price in this chain is at least $\delta$. Indeed at step $i$ the record includes the past through $i$ but the displayed future may end too early to contain the translated list through $i+t+B$. For this reason use the **enlarged** future through $t+B+h$ in this comparison. Each translated list is then contained and the inequality follows by conditioning. Removing that entire future costs at most the information between the full interval $[-B,h]$ and the enlarged future by the chain rule. Thus (2) and the previous cut estimate give
$$
             h\delta\le C_\beta hN/R+G_{t-h}(L)
                                  + C_\beta N(2B+t+h)/L .
$$
At each fixed $t,R,B$ this implies
$$
       \limsup_{L\to\infty}\delta/N
                    \le C_\beta(R^{-1}+t^{-1-p})                   \tag{3}
$$
by SH (use monotonicity or the bounded small periods). The weaker exponent zero just uses the bounded heat per site. No unbounded time list was put through a spatial boundary estimate.

## 3. Extracting a square without assuming reflection of the state

Keep the finite cube and display. Use $a,c$ for the two true scores and $a^0,c^0$ for the cut versions. On the set $I$ of starting links with no missing incident face they agree with the corresponding true formula. The number of omitted links is $O(N/R)$. Write
$$
       m_+=E_\mu[a\mid x],\quad m_-=E_\mu[c\mid x],\qquad
       m_G=E_\mu[a\mid\mathcal D_{t,L,B}] .
$$
All equalities involving these fields in this section are restricted to $I$. The first-step cut score of a new step drawn from the cut transition given $x$ has mean $b=\nabla\log\psi(x)$ by differentiation. Define $L_0(u)=\operatorname{div}_I u_I+|u_I|^2$.

Use the following three pair laws with the actual marginal of $x$.

1. Duplicate the forward step independently given $\mathcal D_{t,L,B}$, then drop the display except $x$.
2. Use an actual forward step and a cut step independent given $x$.
3. Use an actual backward step and a cut step independent given $x$.

For each use a reference starting at the outer row of the first step with its actual marginal, drawing $x$ and the connecting temporal links by the reversed cut transition, then the other step by the cut transition out of $x$. The first-step cost is at most $C_\beta N/R$ by §2 in the appropriate orientation. In law 1 the extra conditional divergence from this last cut step is at most $\delta$ by retaining the display and convexity. In 2 and 3 it is zero. In the reference, at fixed steps except $x$, the log density is the sum of the two cut starting weights up to terms independent of $x$, because the Perron factors at $x$ cancel.

Write $u,v$ for the cut starting scores of a pair, in that order. For either orientation the statistic
$$
                          H=L_0(u)+u_I\cdot v_I
$$
is a sum of single-link divergences centered under the reference conditional. Indeed on each active sphere integrate the divergence of its first score times the product density. Each summand is bounded by $C_\beta$. Color the spatial links as in ER171i, so conditional on the other links a color is independent and each summand of that color uses only its own link besides the fixed variables. The exponential bound for bounded centered variables and Hölder over six colors give $\log E_{\rm ref}e^{r H}\le C_\beta N r^2$ for both signs and all real $r$. The same holds on interchanging $u,v$. Thus for each law
$$
            |E H|\le C_\beta N\sqrt{R^{-1}+\delta/N}                \tag{4}
$$
by entropy duality. This comparison uses the two cut transitions even in law 1.

Subtract the mean of $H$ in 2 from the mean in 1, keeping the actual forward step first. The $L_0$ terms cancel, leaving
$$
                    E_\mu (|m_G|^2-m_+\cdot b).
$$
In law 3 put the cut step first when evaluating $H$. Its mean is
$$
        E_\mu(\operatorname{div}_I b+|b|^2+b\cdot m_-)
                       =E_\mu(|b|^2-b\cdot m_+).
$$
Indeed differentiation of the cut posterior inserts the centered cut score, giving $E_{\rm cut} L_0(u)=L_0(b)$. In the true row marginal the score on $I$ is $m_++m_-$ by the Gibbs identity on each interior link, so integration by parts yields the equality. Add these means to obtain exactly $E_\mu|m_G-b|^2$ since $E_\mu[m_G\mid x]=m_+$. Using forward data twice in the last two comparisons would leave a term involving $m_+-m_-$. This is why both orientations enter. Restore missing links by boundedness and apply (3)–(4).

For the passage to (1), average squared errors over the starting links and use spatial translation invariance. For any fixed finite spatial neighborhood of a link and past and future lengths $B$, all but a vanishing fraction of positions see that neighborhood in the display. The tile predictor is measurable when the neighborhood includes its tile. Projection bounds the squared error for this smaller display by that for the large one. Each offset in a tile occurs with equal frequency and the three directions can be bounded separately at cost three. Send $L\to\infty$ first, then the neighborhood and $B$ to infinity by increasing conditional expectations. This proves (1).

The full starting row remains observed. A phase label that is measurable from this row would not be excluded by (1). In particular the bound is not a proof of vacuum uniqueness or of the physical gap.
