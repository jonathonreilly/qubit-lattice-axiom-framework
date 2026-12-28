# EX236. The opposite bound on the lifetime of a Wilson assignment

28 December 2026 UTC. Use [RC214](copies214.md) and [LS236](synchronization236.md), with the latter's lists of $N\ge2$ independent stationary Wilson SU(2) histories. The four-dimensional action is isotropic with probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ once per face. Keep the actual Perron normalization, spatial half weights and the temporal links in the list experiment. Put $V=s^3$ on the even spatial torus, $s\ge6$, and $k=b-2\ge1$. There are $k$ transitions between the interior assignment rows. All probabilities of displays $B$ use the original law.

For a spatial link $e$ in rows $2,\ldots,b-1$ let $d_e$ be the maximum chord between two entries of its list. Put $\bar d=(3kV)^{-1}\sum_e d_e$. Then almost surely at every $\beta>0$,
$$
 \boxed{\qquad q_B\ \le\ \tanh(3\beta V\bar d)^k\
                     \le\ \tanh(6\beta V)^k .\qquad}                \tag{1}
$$
Here $q_B$ is the full RC214 posterior norm on the fixed label-difference subspace. The first bound improves the exponent on typical displays. For absolute constants $c,c'>0$,
$$
 \Pr\{\bar d>2-cN^{-4/3}\}\le6e^{-c' kV}.                           \tag{2}
$$
For $N=2$ one may use $64/(15\pi)+\epsilon$ in place of the threshold with right side $6e^{-c'\epsilon^2 kV}$ for $0<\epsilon\le1$.

## 1. The crossing

Condition on the current assignment row and all the lists. Compare the masses of two next assignment rows related by transposing labels 1 and 2. In the remaining histories, relabel those two copies after the cut, including all future temporal assignments and the unlisted final row. Every later weight, including the terminal Perron factors, is unchanged in the product over copies. So are the spatial face factors of the exchanged row. Keep the temporal assignments on the crossing itself fixed in both integrands. In each affected label a crossing plaquette changes only through one link on the next row. The real scalar part of the product changes by at most $d_e$ by isometry of left and right multiplication and inversion. Thus the ratio in either direction is at most
$$
                    \exp\left(2\beta\sum_{e\ {\rm next}}d_e\right)
$$
even after summing all crossing assignments and remaining paths. The estimate depends only on the display. A worst-case ratio argument using only the range of each face would give $e^{12\beta V}$.

Every test in the specified contrast space is odd under the transposition. Given its two-point orbit and the current row, the magnitude of its conditional mean is at most $\tanh(\beta\sum_{e\ {\rm next}}d_e)$ times its conditional root mean square by the odds bound. A one-point orbit gives zero. Apply conditional Cauchy and integrate. Each step preserves oddness by equivariance and the posterior row chain is Markov, so multiply the $k$ bounds. Concavity of $\log\tanh x$ for $x>0$ gives (1), with zero by continuity if needed. The oddness restriction is essential.

## 2. Typical displays, before choosing a signal

Split the spatial links by direction and parity of the starting coordinate in that direction, giving six matchings of $kV/2$ links each over the indicated times. Within one matching all entries of all its lists, before erasing labels, are independent Haar under the true unconditional law. Indeed apply independent vertex gauge rotations for each history. No two selected edges share a space-time vertex. This statement is made after averaging the lists. It does not assume independence of lists on different matchings or conditional independence of assigned temporal plaquettes.

For two independent Haar entries $U,W$, $|U-W|^2+|U+W|^2=4$. Thus $\Pr(|U-W|>2-t)\le C t^{3/2}$ for $0<t<1$ by the three-sphere cap about the antipode of $U$. Taking $t=c_1N^{-4/3}$, $c_1$ small, the union bound over pairs gives probability at most $1/4$ of a diameter larger than $2-t$. Within each matching the probability that more than half the lists exceed this threshold is at most $e^{-c' kV}$. For instance apply Markov at exponential parameter $\log3$ to the sum of the indicators, using $(3/2)/\sqrt3<1$ per trial. Off the union of the six exceptions the mean diameter is at most $2-t/2$. For $N=2$ the mean is
$$
 \frac4\pi\int_0^\pi \sin(\theta/2)\sin^2\theta\,d\theta
                 =\frac{64}{15\pi}.
$$
A variable in $[0,2]$ has centered log moment generating function bounded above by $r^2/2$, since its second derivative is the variance under a tilt and hence at most one. Apply this on each matching at $r=\epsilon$. This proves (2) and its refinement. The exceptional probability bounds apply before taking the operator norm, even for vectors chosen from the display.

## 3. Which scale survives?

At fixed sufficiently large $\beta$, $8\mid s$, fixed $0<\delta<9/8$ and $2\le N\le\beta^{9/8-\delta}$ as in [FS236 (1)](forest236.md), let $b$ grow from $s$ up to $\exp(c_\delta' V\log\beta)$ for small enough $c_\delta'>0$. Taking $w=s/2$ there gives $q_B\to1$ in probability, separately for every such sequence. In the other direction $\tanh(x)^k\le\exp(-k e^{-2x})$. Thus (1)–(2) give $q_B\to0$ in probability once
$$
   k\exp\{-6\beta V(2-cN^{-4/3})\}\longrightarrow\infty.
$$
For two histories one may instead use $64/(15\pi)+\epsilon$ inside the parentheses. This locates the logarithm of the passage length at order $V$ for fixed sufficiently large coupling parameter and the indicated widths, without a sharp coefficient or a pathwise monotonicity assumption. It costs $N$ independent passages to observe the diameter bound and no reconstruction of the assignments. It provides no comparable loss at fixed physical stride in the spatial-first limit.

**Decision.** The surviving auxiliary label can finally disappear at waits exponentially long in volume. Retire its use as evidence for the physical edge in either direction. The independent-row and hidden-rate controls of LS236 still distinguish the physical question. Attack [TG236 (4)](gram236.md) or the direct [TC236 (1)](circles236.md) fraction, and test [LF236 (7)](local236.md) with its derivative square. No physical gap, unselected vacuum simplicity or total interacting construction follows. Reused LS236's searches and RC214's exact conditional assignment law. [Finite checks](exchange236.py) test the two-orbit inequality, a wrong number of steps, the parity split and the diameter calculation. Same-family proof and criticism only.
