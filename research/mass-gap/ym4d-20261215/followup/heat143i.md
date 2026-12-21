# HT143i. A cubic lower bound on the ordinary Wilson log trace

21 December 2026 UTC. Working proof on [RB143i](blocking143i.md) and [GL143i](gaussian143i.md). It uses the separated correlation in [MS143i §1](signal143i.md), with a separate information estimate to count signals. Independent checks open. All statements use pure four-dimensional Wilson SU(2) with probability Haar and cost $\beta(1-\operatorname{ReTr}U_p/2)$ per positive face.

## 1. Statement

Use the full symmetric spatial transfer on the periodic cube of side $s$, with both half weights, temporal integration and vertex projection. Divide by its actual ordinary Perron root, writing $R_s$ for the result. Let $Z_B(s)=\operatorname{Tr}R_s^B$, $G_B(s)=\log Z_B(s)$. Use $P_0$ for the eight-flip neutral projection. For every fixed $\eta>0$ there is $c_\eta>0$ such that whenever $B$ is a sufficiently large integer and $\beta\ge(\kappa+\eta)\log B$, $\kappa=11/(3\pi^2)$,
$$
 \boxed{\quad G_B(s)\ \ge\ c_\eta\left(\frac{s-B}{B}\right)^3,\qquad
 \log\operatorname{Tr}P_0 R_s^B\ \ge\ G_B(s)-\log 8 ,
                    \qquad s\ge 2B .\quad}                           \tag{1}
$$
The same first inequality holds for the log of the complementary sum $D$ in [CR141 (1)–(2)](critic141.md) with its ordinary divisor. No bound on the speed at which $\beta$ may grow is needed. In particular the proof will not estimate the effect of an open boundary on a weak-coupling box of side only $B$ by its area times $\beta$.

## 2. An entropy bound on a long stationary cylinder

First work on arbitrarily large auxiliary spatial cubes, with infinite time. Write $\psi$ for the strictly positive Haar-unit Perron function. The stochastic transition is $R_s(x,y)\psi(y)/\psi(x)$ against Haar, invariant probability $\pi=\psi^2\,dx$. Conditional on spatial rows, fill the time links on each step independently with their Wilson conditional law. This gives the stationary Wilson cylinder. The relative density of rows at distance $d\ge1$ against independent $\pi$ is
$$
                  k_d(x,y)=R_s^d(x,y)/(\psi(x)\psi(y)).
$$
Hence their mutual information is at most $\log\int k_d^2\,d\pi\,d\pi=G_{2d}(s)$, by Jensen against the pair law and the symmetric Hilbert–Schmidt identity.

Take $j$ successive disjoint time slabs containing all spatial rows between their endpoints and the temporal links of their internal steps. Consecutive slabs have row gaps at least $d$. If $A$ denotes the odd slabs and $C$ the even ones, then
$$
                         I(A;C)\le(j-1)G_{2d}(s).                    \tag{2}
$$
Indeed the divergence of the full list against the product of all individual slab marginals is the sum of the informations with the preceding list. The Markov property reduces each to the preceding endpoint and the new first row. The log trace decreases with the gap. Grouping odd and even slabs, the divergence includes $I(A;C)$ plus two nonnegative within-group divergences. This bound uses the stationary path, without substituting its endpoint law for the thermal law on a short circle.

## 3. Entropy per coarse site cannot vanish

We prove
$$
        \liminf_{s\to\infty} B^3 s^{-3}G_B(s)\ \ge\ c_\eta
                                                                         \tag{3}
$$
uniformly for the indicated sufficiently large $B,\beta$. For this step it suffices to take $s$ through multiples of $2kr$ as specified below. Indeed the limit over all $s$ exists at each fixed $\beta,B$. The raw log partition divided by $s^3$ has a limit by spatial tiling, since only $O(Bs^2)$ faces change per tile and one can compare through common multiples. For the log Perron root per spatial site apply the same argument after dividing by the time length and taking the time limit. This also identifies their difference with the normalized pressure.

Otherwise take $B\to\infty$ and corresponding $\beta$ violating uniform positivity, choosing arbitrarily large $s$ with $B^3G_B(s)/s^3\to0$ and $\beta B^4/s\to0$. Use $r=L^{\lfloor\log_L B\rfloor}$ so $B/L<r\le B$. Choose a fixed integer $k>2c_0+L+6$ large enough that (1)–(2) of MS143i give a strictly positive lower on the covariance at lag $kr$. Take $s$ a multiple of $2kr$ and split its $s$-row piece into intervals of $2kr$ steps. In each interval mark the rows at offsets $\lfloor k/2\rfloor r$ and $(\lfloor k/2\rfloor+k)r$. Use slabs of radius $c_0r$ about them. These fit inside the piece, with consecutive gaps $d=(k-2c_0)r$ and $2d\ge B$. In (2), $j=s/(kr)$.

Tile each of **two** fine tori of side $rP$ by pieces of side $s$, choosing $P$ a multiple of $s$ and of the tile side in GL143i. First take as reference two independent arrays of independent stationary pieces, each with the last outgoing temporal links freshly Haar, assigning links by base. The log density of this reference against the two ordinary independent auxiliary Wilson tori is bounded above by $C\beta s^3$ per piece pair. In fact disintegrate the Gibbs law on each piece against its exterior. The interior faces are common to its conditional density and the joined action. Only spatial wraps, the time ends and the joins change. Each face costs at most $2\beta$. This bounds the conditional log ratio including both normalizers, uniformly in exteriors, hence also the mixture.

Change the reference separately on each piece pair as follows. Draw $A$ in the first copy and $C$ in the second **jointly as on one stationary path**. Complete the two pieces independently given these respective observations by their original conditional laws. Each individual marginal is unchanged. The entropy paid per pair against the reference is exactly (2)'s left side by disintegration. By the pointwise log bound just proved, the entropy of the changed arrays against the two ordinary independent fine tori, divided by $P^4$, is at most
$$
 \frac{r^4}{s^4}\left[\frac{s}{kr}G_B(s)+C\beta s^3\right]=o(1).   \tag{4}
$$
Apply the **same** stopped kernels independently to the two copies. The entropy bound persists against the product of the two ordinary output laws by data processing.

Read $X$ of MS143i in the first output on first marked rows and $X$ in the second at lag $k$ coarse steps. Use every coarse spatial position except those within $(c_0+2)r$ fine units of spatial joins. The centers have density $1/(2k)+o(1)$ among all coarse sites. Each product has the expectation of the two pulled readings in one stationary path, since its fine neighborhoods are in the chosen slabs and the randomizations are independent. By MS143i §§1–2 and the stationary piece comparison, this expectation exceeds the product of the one-point Gaussian means by a fixed positive amount eventually. The positive lower can be tiny. It is uniform for the fixed $k,\eta$.

But (4) forces that average difference to vanish. Here are the minor extensions of GL143i (1) needed for this assertion. Use the bounded product reading on two copies with deterministic weights zero or one at its centers. In the upper bound (6) there, classify a paired tile as bad if either member is bad. The bad contribution is at most $2\exp(-d_{\rm clip} b t^2+q^4)$ with $d_{\rm clip}$ the positive linear clip coefficient. This is negligible against $J_q^2 e^{-q^4}$. Good tiles have independent Gaussian references and the lower normalizer is squared. The weighted sum in each tile still has Lipschitz constant $O(q^2)$ in the combined standard coordinates. The trace-norm estimate compares local covariances in **sum of absolute errors**, so deleting any subset of centers preserves its conclusion after division by total volume. Boundary terms still cost $o(P^4)$ at fixed $k$. The limiting Gaussian expectations factor across copies. Entropy duality in both signs now gives the stated vanishing, a contradiction. This proves (3). Small information in one spatial row would not suffice for (4) without the alternating list of slabs.

## 4. Return to finite sides

For clarity the passage back uses only crossed convexity, not a small-excess hypothesis. Let $F$ denote the raw ordinary partition or CR141's Pfaffian sum. Both have nonnegative power lists in every orientation, with top the ordinary root and at least one copy of it by [CR141 §1](critic141.md). Freeze two spectator lengths. Set $E(y)$ equal to the ordinary log top in time at remaining spatial length $y$, and $g(t;y)=\log F(t;y)-t E(y)$, omitting spectators. By symmetry and the positive lists the largest crossed log eigenvalue is $E(t)$. Thus for $Y\ge y>t$,
$$
 g(t;Y)-g(t;y)\le(Y-y)E(t)-t[E(Y)-E(y)]
       \le\frac{Y-y}{y-t}\,[yE(t)-tE(y)]
       \le\frac{Y-y}{y-t}\,g(t;y).
$$
The middle step is convexity of $E$, obtained as the long-time limit of the convex ordinary log partition divided by time. The last is the crossed top term. Enlarge all three sides from $s$ to $S$, incurring a factor at most $((S-B)/(s-B))^3$ on the log. Both lists include the neutral heat. That heat is at least $Z_B(S)/8$ since the other seven raw electric twists are strictly positive integrals. Divide by $S^3$ and take $S\to\infty$ in (3). This proves (1) on the original sides. The argument even works for $s>B$.

## 5. Consequences for the requested estimates

* On the [AP138](application138.md) moving coupling, [MS143i (6)](signal143i.md) supplies a fixed margin above $\kappa$ at every period $B=m^{1+o(1)}$. At $s=m^{12}$, $S=s/m$, $B/m\sim C_*\log S$ the neutral log heat is at least $c S^3/\log^3 S$. This violates the [TP142 (1)](tensor142.md) heat upper for **every** fixed $\delta<3$. At this period the full purity of [CQ111 (2)](calibrate111.md) is at most $1/Z_B(s)\le\exp(-c S^3/\log^3 S)$. The same bound with a fixed prefactor applies to neutral purity.
* For [TH142 (1)–(3)](pressure142.md), $v/m\sim\log^2 m$, the ordinary pressure difference obeys $P_m\ge c(m/v)^3\gtrsim\log^{-6}m$. Indeed $2G_v-G_{2v}\ge G_v$, and (3) gives the lower after space first. Thus the proposed exponential in $\log^2 m$ fails individually, without its other hypothesis. In [FR62 (7)](force62.md), the same inequality and the stated late tail give $\liminf_{s\to\infty}J_{s,B}\ge c_{\eta,a}B^{-4}$ for fixed $a>0$ at sufficiently large even $B$ in the range of (1).
* The last bound concerns a growing weak-coupling window. At fixed $\beta$ it cannot be continued to arbitrarily large $B$ by increasing $s$. The separate spectral argument there and the aspect-two tests are in the companion estimates. No lower on the gap or construction at the critical slope follows.
