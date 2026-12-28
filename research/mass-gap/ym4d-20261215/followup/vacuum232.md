# VP232. A finite Wilson pressure test for the diameter of stationary phases

28 December 2026 UTC. Same-lineage working proof. Four-dimensional isotropic pure SU(2) Wilson with probability Haar, face cost $\beta(1-\operatorname{Tr}U_p/2)$, $0<\beta<\infty$. Sections 1–3 use only the ordinary finite specification. Section 4 uses [SH229 §§2–3](shell229.md), [MD230 §2](middle230.md) and [RA231 §5](rare231.md) on their own volume-first order. No independent check or empirical premise.

## 1. One statistic with no phase input

Write $B_r=[-r,r]^4$ with all internal links, $r\ge1$ integer, $\Lambda_N=\{1,\ldots,N\}^4$, $I_N$ the centers whose translated $B_{2r}$ fits inside, and $n_N=|I_N|=(N-4r)^4$. For a tangential link record $s$ on the cubical surface of radius $2r$, let $Q_s$ be the probability law of all links in $B_r$ from the Wilson interior of $B_{2r}$ with those boundary values. Integrate all internal links except the specified surface with all faces in the cube. The surface faces cancel from the ratio. Every square incident on a remaining link lies in the cube, so this is the actual interior specification.

On each of two independent fields in $\Lambda_N$ with **free** Wilson law $\nu_N$, average those predictions over all admissible centers, identifying the inner links by translation. Define
$$
 \widehat Q_i=n_N^{-1}\sum_{z\in I_N} Q_{s_z^{(i)}},\qquad
 F_N=\|\widehat Q_1-\widehat Q_2\|_{\rm TV},\qquad
 W_N(t)=\frac{\log E_{\nu_N^{\otimes2}}\exp(t n_N F_N)}{t n_N},\quad t>0. \tag{1}
$$
TV means supremum of probability differences over events, in $[0,1]$. Average first, then take the distance. Averaging distances instead retains pure sampling noise. Each surface gauge change extends to a change of integration variables equal to identity on $B_r$. Hence $Q_s$ and the tilt are invariant under the two full independent vertex gauge groups. The tilted law is auxiliary. Its source couples overlapping predictions and need not have transfer positivity.

Let $\mathcal G_\beta$ be all translation-invariant Wilson DLR laws on the infinite lattice. They exist by local subsequences of growing periodic tori, since the compact-spin specification is continuous. Write
$$
 d_\beta(r)=\sup_{\mu,\nu\in\mathcal G_\beta}
                       \|\mu|_{B_r}-\nu|_{B_r}\|_{\rm TV}.
$$
At **fixed** $\beta,r$, for any $t_N\downarrow0$ with $Nt_N\to\infty$,
$$
 \boxed{\quad\lim_{N\to\infty}W_N(t_N)=d_\beta(r).\quad}                 \tag{2}
$$
One can take $t_N=N^{-1/2}$. The finite lower bound below applies even if the parameters change with $N$.

## 2. Boundary price and an upper with a finite pin test

For $L\ge 8r+2$, use the conditional Wilson law in $\Lambda_L$ with any pins outside its internal links and all incident faces retained. Let $d^{\rm pin}_L$ be the supremum TV distance between the **mean** predictions $E_\xi\widehat Q$ at that size for two such pins. For $N\ge4L$,
$$
 \begin{split}
 d_\beta(r)-C\beta/(Nt)&\le W_N(t)\le1,\\
 W_N(t)&\le d^{\rm pin}_L+
 C\left(\frac rL+\frac LN+tL^4+e^{C\beta r^3}(L/N)^2\right).           \tag{3}
 \end{split}
$$
Here and below $C$ can increase. In particular a strict upper below one on just one finite (1), with the lower-bound error small enough, can bound the entire stationary diameter at that radius.

**Lower.** For each $\mu\in\mathcal G_\beta$, its restriction to the internal links of $\Lambda_N$ has density between $\exp(\pm C\beta N^3)$ against $\nu_N$. Conditional on all other links this follows from the count of incident squares crossing the boundary and their bounded costs, including normalization. Integrate over those pins. Under $\mu\otimes\nu$ for any two such laws, each averaged prediction has mean the corresponding inner marginal by DLR and translation invariance. Thus $EF_N$ dominates the marginal distance by convexity. Change the reference in (1) with the two boundary bills, then apply Jensen. There is no inverse mixture weight.

**Upper.** Write $P_t$ for the normalized tilt in (1). Nonnegativity of its relative entropy gives $W_N(t)\le E_{P_t}F_N$. Use $Q_*$ at the identity boundary as reference. Every $Q_s$ has density bounded by $A=\exp(C\beta r^3)$ against $Q_*$, by varying only boundary links and counting incident faces, including normalization. Put $p_i=d\widehat Q_i/dQ_*$. For $\gamma>0$ take the common test
$$
       u=\min(1,(p_1-p_2)_+/\gamma).
$$
Then $F_N\le \gamma+(\widehat Q_1-\widehat Q_2)(u)$ by evaluating at each inner argument.

Tile the box by disjoint vertex cubes of side $L$, retaining those at least one step from the outer boundary and only centers with $B_{2r}$ wholly in one retained tile. The omitted fraction is $O(r/L+L/N)$. For each tile separately, freeze the internal links of that tile to identity in both replicas **only in the construction of $u$**. Call the resulting exterior test $u_0$. At most $CL^4$ of the $n_N$ predictions can change per replica. Hence
$$
        \|u-u_0\|_\infty\le CA(L/N)^4/\gamma .
$$
The same counting bounds the oscillation of the actual log tilt under all changes of those internal links by $CtL^4$, since every prediction has mass one. Given both exteriors, the untilted conditional law there is the product of the two pinned Wilson laws. Under the tilt its TV change is at most $\min(1,e^{CtL^4}-1)\le C'tL^4$. With $u_0$ fixed, the untilted expectation of the difference averaged over the retained centers of this tile is at most $d_L^{\rm pin}$. Sum the weighted estimates over tiles and take $\gamma=\sqrt A(L/N)^2$. This proves (3), with no independence asserted between different tiles of the tilted fields.

## 3. Recovering the stationary diameter

Always $d_\beta(r)\le d_L^{\rm pin}$ by disintegrating two stationary laws over the exterior of the tile and using the mean prediction identity. Conversely take pins approaching the finite supremum. Extend each pinned field by its exterior and translate its law back by a uniformly chosen admissible center of the tile. For each member of the pair the resulting inner marginal is exactly the corresponding mean prediction by the interior specification. Along any diverging subsequence one can take common weak limits, which are stationary because changing the center set by a fixed translate changes a vanishing fraction. Every fixed DLR test against continuous cylinders holds except on a vanishing boundary fraction. The conditional specification maps continuous local functions to continuous ones, so the limits are DLR by passage to the limit and bounded measurable extension.

The inner marginal convergence is in TV. Indeed $Q_s$ has jointly continuous density in $s$ and the inner argument against finite product Haar, by integrating strictly positive continuous weights on compact products. Its uniform bound and pointwise convergence of the densities averaged over the translated surface laws give the result by dominated convergence. Thus $d_L^{\rm pin}\to d_\beta(r)$. In (3) let $N$ grow at fixed $L,\beta,r$, then let $L$ grow. This proves (2). No convergence rate in this last passage is assumed.

**Alternative reference.** One can trade the free box for a separate finite experiment. Draw the exterior links incident on the box independently from Haar, then use the exact normalized pinned law. All estimates above hold with $C\log(2+\beta)/(Nt)$ in place of the boundary error. In fact the Haar probability that every one of at most $CN^3$ exterior links is within chord distance $(1+\beta)^{-1}$ of any prescribed pin is at least $\exp[-CN^3\log(2+\beta)]$ by the three-dimensional cap bound on the unit sphere in four dimensions. For such pins the two normalized interior densities compare within $\exp(\pm CN^3)$ by telescoping the incident plaquettes. This gives the domination needed for the lower. Away from the outer boundary the untilted interior conditional law is unchanged, as required for the upper. The two independent reference draws must each include its own pin normalization.

## 4. The unselected vacuum implication

Use the unselected stationary Wilson laws of SH229 at inverse spacing $m$, $\beta_m\asymp\log m$, and its all-family buffered completion with one free ultralimit $\omega$. Set $r=2\lceil Km\rceil$, $K$ a large fixed integer. An extra zero-energy vector orthogonal to the constant implies
$$
             \lim_\omega d_{\beta_m}(r)\ge1-C/K.                     \tag{4}
$$
In particular for any chosen $N_m\ge8r+2$, $t_m>0$ with $\beta_m/(N_m t_m)\to0$ at fixed $K$, the same lower holds for $\lim_\omega W_{N_m}(t_m)$ using just the first line of (3). Thus a fixed deficit from one on unbounded $K$ suffices for simplicity. No interchange in (2) is needed for that implication.

Indeed [RA231 (5)–(6)](rare231.md) gives on an $\omega$-large set a translation-invariant event $H$ of probability $0<q\le1/2$ and a decision $S$ on the accepted collar for which
$$
       P(G=1,H\triangle S)\le Cq/K,\qquad P(G=0,H)\le\eta q .
$$
Here $S\subset\{G=1\}$ and failure is assigned to the complement. The collar about the original radius $\lceil Km\rceil$ fits inside $B_r$ for large $m$. The second bound uses the relative failure estimate with $H$ in the remote exterior. For any finite box, translate local approximants to $1_H$ outside that box. Translation invariance preserves their errors, so $H$ is exterior measurable modulo null sets. Consequently both conditional laws on $H,H^c$ are stationary DLR with the **same** specification, including all incident plaquettes. Their product is a valid independent competitor in the lower comparison of §2. Their probabilities of $S$ differ by at least $1-(C/K+\eta)$ since $q\le1-q$. No success renormalization and no lower bound on $q$ are used. Take the ultralimit first, which removes $\eta$. This proves (4).

The diameter may include phases absent from the chosen law. Saturation alone does not prove degeneracy for that law. For a converse on a wider class suppose all stationary mixtures used below satisfy the reflection, cone and invariant projection inputs of [MT200](match200.md). If the limiting diameter is positive at a fixed physical radius, take pairs approaching it and mix them equally at each cutoff. For a distinguishing inner event of probability difference $b>0$, the raw invariant projection of its centered indicator in that mixture has norm at least $b/2$. Indeed every translation average has mean deviations $\pm b/2$ on the two laws, so its norm is at least $b/2$. Take the joint mean-ergodic limit. Gauge averaging the indicator preserves its expectations by DLR. Translate into the future and add a fixed positive physical buffer. MT200 (6a) then gives a nonconstant invariant in this mixture completion. Those additional inputs for arbitrary pairs are not inferred from a stationary cylinder limit.

## 5. Controls, sources and next test

Two conditional component laws with an observed static Bernoulli label have diameter one even as its mixture probability goes to zero. A single selected component can have a simple vacuum despite that diameter. A binary channel with symmetric readout error $\epsilon$ has output distance $1-2\epsilon$ for $\epsilon\le1/2$ independent of the prior. Taking two fresh reads from the same fair law gives disagreement $1/2$ although their laws have zero distance. For two independent uniform empirical histograms on $D$ letters from $n$ samples, the expected TV is at least $1-n/D$ by testing the first sample's support. Sending the cutoff first at inadequate sample size can therefore give a false positive. Raw empirical measures on a nonatomic space can even be mutually singular for every finite sample. The conditional predictions in (1) supply the smoothing in §3.

A stationary reversible two-state chain with nonzero flip and persistence $e^{-\mu/m}$ has only one stationary Markov law and also a unique infinite chain Gibbs law, by convergence of the two endpoint powers in a pinned bridge. This works for fixed $\mu>0$ and for $\mu=1/m$ at each cutoff. Both give zero fixed-cutoff diameter. The second has diverging physical relaxation time and shows why a uniform order-of-limits input is needed for (4). For a simple vacuum with positive energies down to zero, the scalar covariance $(1+|T|)^{-2}$ in SH229 §4 has mixing finite-dimensional Gaussian distributions since all cross covariances vanish at large translation. Its invariant sigma-field is trivial but there is no positive exponential rate. These controls test different steps and do not assume the Wilson cone hypotheses for a one-dimensional chain. [Finite checks](vacuum232.py) test the variational comparison, conditional prediction, rare label and lag calculations.

**Reading and search.** Hans Föllmer and Marianne Ort, [Large deviations and surface entropy for Markov fields](https://numdam.org/item/AST_1988__157-158__173_0.pdf), pp. 173–177, (1.2)–(1.3) and (2.7)–(2.9), use a change of stationary law for an empirical-field lower bound. Their surface refinement uses extra hypotheses including attractiveness. Adam Artymowicz, Michael Ragone and Samuel O. Scalet, [Slowdowns from Phase Coexistence for Quasi-local Quantum Gibbs Samplers](https://arxiv.org/pdf/2612.39095#page=24), §3.2 Lemma 3.3, (3.33)–(3.39), transfer a variance lower from a translation-invariant KMS mixture under local indistinguishability. The factor $p(1-p)$ there matters for a moving rare label. Here each conditioned law enters the change of measure separately, using the Wilson boundary comparison. Neither external theorem is invoked. Searched the active record, main and open PRs for Wilson empirical overlap pressure, Wilson phase replica pressure and Yang Mills Gibbs variation. No corresponding proof in the displayed search results. No priority or formal standing claimed.

**Next test.** At the actual logarithmic running, bound (1) away from one for some permitted sizes in (4), or bound the averaged pin diameter of §2 on just one larger size per cutoff. The finite lower price is explicit, while the upper in (3) still permits nearly disjoint stationary laws. No such strict Wilson estimate, nonstatic signal, total interacting match or physical gap has been obtained.

## 6. A common reference of subarea log cost for every pin

Here add the heat input and finite annulus estimates of [SH229 §1, (3a)–(3b)](shell229.md), at $\beta\ge2$, large $r$. There is a probability $P_*$ on $B_r$ such that
$$
     \sup_s\int\left(\frac{dQ_s}{dP_*}\right)^2dP_*
       \le B,\qquad B=\exp(C\beta r^{48/17}).                       \tag{5}
$$
In the last term of (3) one can therefore replace $e^{C\beta r^3}$ by $e^{C\beta r^{48/17}}$, leaving the actual statistic (1) unchanged. The reference is for analysis only. It need not be the marginal of a Wilson phase.

**Arbitrary outer laws.** Let $\rho$ be any probability on the surface $S_{2r}$, possibly atomic, and use the normalized Wilson interior for each sampled $s$. With $dx$ inner product Haar and $q_s=dQ_s/dx$, we first claim
$$
   \int\frac{\int q_s(x)^2\,d\rho(s)}{\int q_s(x)\,d\rho(s)}\,dx\le B. \tag{6}
$$
This is the squared Hilbert–Schmidt norm of conditional expectation from the inner record to $s$, in their own marginal second norms, including the constant. Set $b=\lfloor r^{14/17}\rfloor$, $j=\lfloor r/b\rfloor-1$, $R'=r+jb$. We leave at least $b$ layers before the fixed pins. The prediction factors through the tangential records on $S_r$ and $S_{R'}$, by the same square separation as in §1. The flanking conditional operators are contractions. The use of the strictly earlier surface avoids an assumption of a density on $\rho$.

The joint density on those two unpinned surfaces is the product of the $j$ integrated annulus kernels of SH229 (3b) between the radii, multiplied at the inner end by the integrated interior weight and at the outer end by the integrated remaining weight. Use half the surface action on each adjoining piece. For the outer weight integrate the remaining piece **divided by the full pinned partition function for that $s$** against $\rho(ds)$. This denominator is independent of the earlier surface argument. The log oscillation at either endpoint is $O(\beta r^3)$ by counting the touched plaquettes. The positive mixture preserves this bound. No regularity of the pins or stationarity is needed.

More explicitly normalize each of the $j$ kernels by the bulk factor $e^{-fV_i}$ in SH229 (3b). After scaling both endpoint weights to maximum one, the joint normalizer lies within $\exp(\pm C\beta r^3)$ by the free cube ratio estimate after (3b). That estimate applies to this shorter product too, with end radii $r,R'\le2r$ and telescoping volumes. The two marginal densities and reciprocals cost at most this order by varying their surface links. Hence conjugation to Haar costs at most $e^{C\beta r^3}$ in total exterior operator factors. For the prediction singular values $t_i\le1$ between these surfaces, the product estimate after SH229 (3b) gives
$$
 \log\sum_i t_i^2
 \le\log\sum_i t_i^{2/j}
 \le C\beta r^3/j+C\beta b r^2+C\log(1+\beta)r^3 b^{-3/14}
 \le C'\beta r^{48/17}.
$$
Indeed $j\asymp r^{3/17}$, $2+14/17=3-3/17=48/17$. This proves (6), including singular outer laws. It does not give a pointwise bound of that order on the two-surface likelihood.

**One reference.** Write $a_\rho(x)=(\int q_s(x)^2d\rho(s))^{1/2}$, $Z(\rho)=\int a_\rho\,dx$. By Cauchy using the probability density $\int q_s d\rho$, (6) gives $Z(\rho)^2\le B$. Choose a maximizer $\rho_*$ of $Z$ by compactness and continuity as in §3. All the densities $q_s$ are uniformly positive at these fixed parameters. Thus the right derivative at $\rho_*$ toward any point mass at $s$ is
$$
   \tfrac12\int\big(q_s^2/a_{\rho_*}-a_{\rho_*}\big)\,dx\le0.
$$
Taking $dP_*=a_{\rho_*}dx/Z(\rho_*)$ proves (5). This is the compact positive, order-two case of the Rényi center construction. Compare Barış Nakiboğlu, [The Rényi Capacity and Center](https://arxiv.org/pdf/1608.02424#page=14), Theorem 1 and its proof, which treats general probability families and uses approximation by finite subsets. The common reference here follows directly by differentiation. Main and open PR searches for Wilson Rényi center and Wilson capacity projection returned no matching proof in the displayed results.

**Clipping in second norm.** Recompute $p_i$ and the common test in §2 against $P_*$. The error $\gamma$ still follows by pointwise clipping and $P_*$ having mass one. Each prediction density has second norm at most $\sqrt B$. Replacing the tile links in the test changes either averaged density in second norm by at most $C\sqrt B(L/N)^4$ by triangle inequality. Clipping is $1/\gamma$-Lipschitz, so $\|u-u_0\|_{L^2(P_*)}\le C\sqrt B(L/N)^4/\gamma$. Evaluation against either actual prediction costs one further factor $\sqrt B$ by Cauchy. This estimate holds at every pair of configurations before averaging under the tilt. Taking $\gamma=\sqrt B(L/N)^2$ proves the stated improvement. Even this subarea log cost allows nearly disjoint phases.
