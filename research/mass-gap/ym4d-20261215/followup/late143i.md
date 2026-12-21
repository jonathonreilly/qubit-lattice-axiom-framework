# LT143i. All late periods at each fixed large Wilson coupling

21 December 2026 UTC. Working argument on [RB143i](blocking143i.md), [GL143i](gaussian143i.md), [MS143i](signal143i.md) and the product extension in [HT143i §3](heat143i.md). Independent review open. We use a finite version of the projection idea in [CR62 §1](critic62.md), with a different exterior estimate and the stationary cylinder. No ergodic component selection, comparison to a thermal path at the tested separation or order of the two growing sizes is needed.

## 1. An all-period lower

Use the Wilson SU(2) normalization and full transfer of HT143i. Fix $\eta>0$ and take the corresponding stopped scales. There exist $c,C>0$ such that for all sufficiently large $\beta$, all $r=L^n$ with $n\ge1$ and $(\kappa+\eta)\log r\le\beta$, setting $D=\lceil\beta^2 r^4\rceil$, we have
$$
   \boxed{\qquad \log\operatorname{Tr} R_s^B
       \ \ge\ c (s/D)^3 \exp(-C B/r)
       \qquad (s\ge 16D,\ B\ge2).\qquad}                           \tag{1}
$$
Here $s,B$ are integers. Unlike the sharper prefactor of HT143i, this holds also for arbitrarily long times with **no** further change to the coupling, reading or side. The price of the argument is a large but fixed spatial spacing $4D$ depending on $r,\beta$.

## 2. What the exterior of a finite box can predict

Take the stationary cylinder of spatial side $s$ and the same bounded pullback $F$ as in MS143i, with an auxiliary period $P$ chosen divisible by $s,D$ and the GL143i tile size. Take $h>c_0+1$ fixed integral. Write $Y=\tau_{hr}F$ and let $\mathcal B_D$ consist of the exterior of all links with both ends inside the radius-$D$ four-box around the **unshifted** origin. Then
$$
              \|E(Y\mid\mathcal B_D)-EY\|_2=o(1)
                        \qquad(\beta\to\infty)                      \tag{2}
$$
uniformly for these sizes. To see this, take a smaller open cube of $D$ vertices per side on the cylinder and sample the exterior of its internal links. Draw two conditionally independent interiors with this one exterior. Tile two fine auxiliary tori by independent copies of this experiment on corresponding cubes, putting independent Haar on all links between cubes. The law relative to two ordinary independent auxiliary Wilson tori has log density bounded above by $C'\beta(rP)^4/D$. Indeed conditional on the exterior data for every cube the two interiors have only their separate Wilson actions. The internal faces cancel in the ratio, and the remaining incident and crossing terms have a surface bound also in the two normalizers. Average the pointwise bound over all exterior data. Thus the entropy is $o(P^4)$.

Block independently on the two copies. At every coarse center whose fine box for $Y$ stays within the smaller cube, the product of the corresponding two output readings at offset $h$ has expectation
$$
             E\{E(Y_{\rm center}\mid\text{smaller cube exterior})^2\}.
$$
Here the interior conditional expectations use the cylinder law. Each is at least $(EY)^2$ in mean square. In fact the **excess** is at least the square in (2), by the inclusion of the translated radius-$D$ exterior in the smaller cube exterior, projection monotonicity and stationarity. Use distances in the chosen local lift. The discarded centers have fraction $O_h(r/D)$. The two-copy estimate of HT143i §3 identifies the average with the square of the one-point Gaussian mean up to $o(1)$. The same argument on a single marginal identifies $EY$ with that mean up to $o(1)$. This proves (2). In particular the proof does not require a uniform mixing theorem for the full microscopic law.

## 3. Keep all earlier readings in the prediction

In the stationary reflected completion let $W=Y-EY$. By the proof of MS143i (3), for one sufficiently large fixed $k>2h$,
$$
 \langle[W],R_s^{(k-2h)r}(1-R_s^{kr})[W]\rangle\ge a_*>0,
              \qquad \|[W]\|\le1 .
$$
The stationary reflected vector is the conditional future mean on row zero multiplied by the Perron function. Thus its unit shift is the actual normalized transfer. The bound applies uniformly since $\beta r^4/s\to0$. Choose $C>0$ with $e^{-C(k-2h)}\le a_*/2$. The projection of $[W]$ on lattice energies $(0,C/r]$ has squared norm at least $a_*/2$.

Take at least $c_1(s/D)^3$ spatial copies $W_i$ on a periodic grid at pitch $4D$ (use $\lfloor s/(4D)\rfloor$ per coordinate). In any order set
$$
       p_i=E(W_i\mid W_1,\dots,W_{i-1}),\qquad A_i=W_i-p_i.
$$
All earlier observations lie in the translated exterior of (2). Hence $\|p_i\|_2=o(1)$ by projection, uniformly even in the number of observations. They are all on the same future side. The reflected norm is bounded by the raw norm. Each $[A_i]$ still has squared weight at least $a_*/8$ in that positive band for sufficiently large $\beta$.

Use the list $X=(W_i)$ and its reflected opposite list $Z$ with $d=\lceil B/2\rceil$ steps between the two reflection rows. Equivalently place the future words forward from row $d$ and the reflected words backward from row zero. Use the **same** prediction functions on the reflected list. The Markov property and HT143i §2 give $I(X;Z)\le G_{2d}(s)\le G_B(s)$. With $A_i'$ the opposite residual, $|A_i'|\le2$, we have
$$
 \frac{a_*}8 e^{-C d/r}
 \le \langle[A_i],R_s^d[A_i]\rangle
 = E[A_i A_i']
 \le 2\sqrt{2 I(W_i; Z\mid W_{<i})}.
$$
Indeed the expectation equals that of $A_i'$ times the change of the prediction of $W_i$ on adding $Z$ to its prefix. Use conditional Pinsker for $|W_i|\le1$ and Jensen. Square and sum over the list by the entropy chain rule. Since $2d\le B+1$, this proves (1) after adjusting $c$. This comparison uses no lower bound on the probability of a particular prefix.

## 4. Which rate estimates fail

Write $r=L^{\lfloor\beta/((\kappa+\eta)\log L)\rfloor}$ and use [FR62 (5)–(7)](force62.md) with its stated late-noise bound. Since $D_B=2G_B-G_{2B}\ge G_B$, the thermodynamic $h_\beta(B)$ there is at least $c D^{-3}e^{-CB/r}$ for all even $B\ge4$. In particular $g_\beta\le C/r$. At any fixed noise slope $a>0$, take $\beta$ sufficiently large that $C/r<24a$. For all sufficiently large even $B$ at this fixed coupling,
$$
            J_{s,B}\ge c_a B^{-1} D^{-3}e^{-CB/r}
                    \qquad\text{on every even }s\ge16D .            \tag{3}
$$
Indeed the tail in FR62 (7) is then at most half the lower on $D_B/s^3$, uniformly on these sides. So even a subsequence cannot have force rate $\gamma_\beta>C/r$. Similarly at each fixed coupling, $B\sim K_\beta\log s$ and $G_B\le s^{\delta_\beta+o(1)}$ on any unbounded set of sides require
$$
                    (3-\delta_\beta)/K_\beta\le C/r .
$$
The same holds for neutral log heat when $\delta_\beta\ge0$ by the additive $\log 8$ comparison. For the endpoint $j(0)$ **separately**, on [DE64 (1)](detect64.md)'s positive-spectrum detection input, any joint sequence of sides and periods tending to infinity has a local limit along a subsequence at this fixed coupling. That limit is a translation-invariant reflection-positive Wilson Gibbs law. MS143i (3) gives finite positive spectral weight below every $E>C'/r$, enlarging $C'$ if needed. DE64 excludes any endpoint rate above $C'/r$.

It follows that the scaled rate demands of force-rate, subcubic-heat and, on that extra input, endpoint-rate all fail on **every** sequence with $\liminf\beta/\log m>\kappa$. Choose $\eta$ strictly inside that margin, so $m/r\to0$. This includes the sign-gated motion. These are obstructions on those calibrations. The estimates at the critical slope, including on the ordered interacting hierarchy, remain open. In particular (1) is compatible with strict exponential decay at every fixed coupling.
