# PL75. Independent noise on the true separating plane

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the supplied Wilson action. No framework axiom, empirical input, independent check or standing claim.

Fix a translation-invariant Wilson Gibbs law $\eta$ on the infinite four-dimensional lattice at finite $\beta$. Use all three spatial links assigned to each base. Let $D=[0,L)^3$, $V=L^3$, $L\ge 4$. Write $A,X,C$ for the records on $D$ at times $-j,0,j$, $j\ge1$. Let $Y$ be the observation of $X$ by one of the following channels, independent over the indicated units.

1. Heat for duration $t$ independently on each link, $b=\beta$.
2. Replace each link by independent Haar with probability $\epsilon=1-e^{-t}$, $b=e^{12\beta}-1$.
3. Replace the three links at each selected base together by independent Haar with probability $\epsilon=1-e^{-t}$ per base, $b=e^{36\beta}-1$.

For 2 and 3 first keep the replacements hidden. In the prediction lower bound below one can instead simply **erase** with the same independent mask and disclose the holes. This differs from [HR73 §5](refresh73.md), which has a different input field.

## 1. The finite estimate

For absolute constants $c_*,C_*$ and a finite constant $C_\beta$ independent of $L,j$ and of the state,
$$
 \boxed{ I(A;C\mid Y)\le C_\beta j L^2+C_*V b^2 t^2 . }           \tag{1}
$$
Take $bt\le c_*$ for heat. There is no duration restriction on hidden replacements. One can enlarge $A,C$ to include **all** the respective half strips within $D$ from the ends up to the cut, excluding the shared spatial links at the cut, with each temporal link assigned by its base. The estimate at zero noise then also bounds the error in treating the true finite records as conditionally independent at the cut.

To prove it, let $P$ be the law of the entire closed strip over $D$, from $-j$ through $j$, including time links at $-j,\ldots,j-1$. Put $\pi$ equal to the true marginal density of one end on this cube. Use normalized Haar references and entropy $H$ equal to negative divergence to that reference. Finite energies give finite positive bounds on the densities for each finite list. Let $T_L$ be the spatially periodic symmetric transfer with the spatial weights split equally, and $R=T_L/\|T_L\|$. Identify wrapping labels by base. Use the ordinary periodic-in-space Wilson strip weight with the same half end factors, divide by $\|T_L\|^{2j}$ and multiply by
$\sqrt{\pi(A)\pi(C)}$. Denote this **unnormalized** law by $Q_*$. Its total mass
$$
                     Z=\langle\sqrt\pi,R^{2j}\sqrt\pi\rangle
                          \in(0,1]
$$
uses the integrated time links and the unit $L^2$ norm of $\sqrt\pi$. Let $Q=Q_*/Z$. Under $Q$ the two halves are independent given $X$. The boundary factors use neither the middle links nor any link on the other half. No identification of $\sqrt\pi$ with an eigenfunction is needed. Compare [EA73](amplitude73.md) and [two-slab][two] (724), (740).

Here is the entropy cost. Write $e$ for the stationary expected sum of log weights per four-dimensional base, $h_4$ for the four-dimensional entropy density and $f$ for the bulk log partition function per site. Then
$$
 \begin{split}
 H(P)&\ge H(\pi)+2jV h_4,\\
 E_P\log Q_*&\ge -H(\pi)+2jV e-2j\log\|T_L\|-C_\beta j L^2,\\
 h_4+e&=f,\qquad |\log\|T_L\|-V f|\le C_\beta L^2 .
 \end{split}                                                       \tag{2}
$$
For the first line start at the left end and add a layer of time links and the next spatial row at each step. The conditional entropy of such a layer given any finite strip from the past is at least $Vh_4$. Indeed group the time links based at $u$ with spatial links at $u+1$ as cells. Use time order and lexicographic spatial order within each layer. Conditioning each cell on the entire preceding half lattice in this order only lowers the entropy. The latter single-cell conditional entropy equals $h_4$ by the chain rule on large cubes. Each summand is bounded below by that value, and away from the faces is bounded above by conditioning on any fixed finite portion of that past. Increase the portion using convergence of bounded conditional densities. The shifted grouping changes only a boundary of cells. All omitted or added entries have conditional entropies between $-C_\beta$ and zero by the finite Gibbs rule.

In the second line the expected sum of the two half logs is exactly $-H(\pi)$ by stationarity. The half spatial weights at the ends give in total $2j$ layers of every plaquette type. Only the spatial seams incur an error. For the third line, compare the Gibbs law on a large four-cube with free internal weights. The log density ratio is bounded by twice the sum of the oscillations of all boundary terms, hence by a constant times the surface. This gives $h_4+e=f$ by division. Free and periodic pressures have the same limit by the same estimate and tiling. For the bound at side $L$, tile a very large spatial torus by $L$-cubes and replace the crossing plaquettes by periodic ones in each cube. At time length $n$ the log error per cube is at most $C_\beta n L^2$. Take $n$ to infinity through even lengths, using $\lim n^{-1}\log\operatorname{Tr} T_L^n=\log\|T_L\|$ by symmetry and the Hilbert–Schmidt norm. Then increase the large spatial side. The bulk limit is the same in this order, since tiling in all four directions by any fixed large boxes gives a boundary per site tending to zero as those boxes increase.

Thus $D_{\rm KL}(P\Vert Q)=-H(P)-E_P\log Q_*+\log Z\le C_\beta jL^2$. This is where it matters that the mass of the comparison is bounded **above**. Smooth only the middle row of $P$, obtaining $P_t$. All incident plaquettes are present with full weights under $Q$. Use [NS75 (4)](noise75.md) relative to $Q$. For the base version of replacement, color the triples instead of links, with at most $55$ colors as each triple meets at most 18 plaquettes with at most three other bases each. Its conditional density has ratio at most $e^{36\beta}$ between extremes. The jump and coloring proof is otherwise identical. Hence
$$
             D_{\rm KL}(P_t\Vert Q)
                   \le C_\beta j L^2+C_* V b^2 t^2 .
$$
In the unperturbed reference the variable occupying the $Y$ slot separates the halves. Expand relative entropy first at that slot and then against the two conditional factors. Discarding the marginal and the two conditional divergences leaves (1). No conditioning on a complete exterior in the original law was discarded.

## 2. Remote information on the original field

Let $J(j)=\lim_L I(X;C)/V$, $s=\lim_j J(j)$, with the limits as in [two-slab][two] (721)–(723). Then
$$
 \boxed{ J(2j)-C_* b^2t^2
     \le \lim_{L\to\infty} V^{-1} I(Y;C) \le J(j). }              \tag{3}
$$
The same holds for $A$. Indeed $I(A;C)\le I(Y;C)+I(A;C\mid Y)$ by the chain rule. The other side is data processing. As for the clean rates, the three entropies have spatial limits by subadditivity and bounded single-site conditional costs. For marks use a fixed reference on the mask and product Haar on the surviving entries, or condition entropies on the independent mask. Filling holes with fresh Haar produces the hidden channel, proving the **same (3)** with erasures. We do not infer (1) for disclosed holes by this operation.

For heat use $r(t)$ of [two-slab][two] (895). At fixed $j$ the rate is unchanged on replacing $C$ by the full forward half-space beginning at $j$. Use (708) at $j$ and (723), whose tiling proof also applies with independent channel randomization. Alternatively the half-space only increases the information and the clean bound uses (708) and (723) on $X$. Thus
$$
 0\le s-r(t)=\int_0^t M(v)\,dv\le C_* \beta^2 t^2
                    \quad(\beta t\le c_*).                       \tag{4}
$$
Here the equality uses the force formula in that draft. The estimate (3) itself only uses the Wilson law and the spatial limits. It proves a quadratic bound uniform over the state, without a hypothesis on positive Hessian tails.

In the independent base experiment of (1073) write
$g(p)=\mathbb E_p^0 I(W;\mathcal C^t_{\mathcal P}\mid\mathcal P)$ for the one missing site's conditional information at revealed fraction $p$. Then
$$
  0\le\int_{1-\epsilon}^1 g(p)\,dp
      \le C_*(e^{36\beta}-1)^2[-\log(1-\epsilon)]^2
                  \quad(0\le\epsilon<1).                         \tag{5}
$$
Indeed use independent uniform site priorities. In the chain rule for $I(X;C)-I(Y;C)$ with marked erasure, average the increments for priorities $p>1-\epsilon$ only. Inside $D$ they are differences of conditional entropies of one triple given the earlier readings, without and with $C$. At fixed $j$ the averages converge on growing cubes to the versions with the full spatial lists, by sandwiching each entropy between finite-neighborhood and whole-list conditioning away from the rim. Then use (708) to condition on the forward half-space in the second term, and convergence for decreasing fields to pass to $j\to\infty$. The conditional densities are bounded above and below at fixed $\beta$, permitting bounded convergence also in $p$. This gives the left side as the limiting information loss and (3) gives (5).

The right sides in (4) and (5) have no positive constant or linear term, even if $s>0$. Neither estimate by itself controls a new increment with the same error at a partially observed cut. The two halves in the comparison $Q$ need no longer be independent at that cut. In particular a nonnegative integrand supported inside the noise interval still fits both endpoint bounds.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/cac8fc6829e6a8bf0dc9929aea9c0e37255af07a/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
