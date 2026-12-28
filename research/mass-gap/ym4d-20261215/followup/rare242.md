# RA242. Rare spacetime readings after a physical wait

28 December 2026 UTC. Use isotropic pure Wilson SU(2) in four dimensions with probability Haar and face cost $H_p=\beta(1-\operatorname{Tr}U_p/2)$ once. Take stationary time on each spatial cylinder with $8\mid s$, including both spatial half weights, integrated time links and division by the actual top eigenvalue. Then take space first at each cutoff, with [MT200](match200.md)'s reflection and cone inputs and [AP233](pins233.md)'s inheritance on jointly translation-ergodic components. Write $R$ for unit time transfer on the reflected completion, $P_+$ for projection off the time-fixed space, and $[f]$ for a future word. Use $\beta\asymp\log m$, $t=\lfloor um\rfloor$, $u>0$ fixed.

For any deterministic set of $1\le n\le\beta^{1/20}$ links in the future, with **arbitrary separations in space and time**, and every gauge-invariant $f$ of raw second norm at most one on that set,
$$
                  \|P_+R^t[f]\|\le C e^{-c\sqrt\beta}.             \tag{1}
$$
No bound on $f$, lower on the mass of its support, phase selection or control on a product expansion of $f$ is required. For globally centered $f$ the full bound is
$$
 \|R^t[f]\|^2\le C e^{-c\sqrt\beta}+
             C(n^{11}\log\beta/\lfloor\beta^{1/100}\rfloor)^{1/2}. \tag{2}
$$
The second term uses [SM241 (2)](match241.md) for the **original** reading and MT200 for the fixed projection. This tends to zero e.g. for $n\le\beta^{1/1200}$. The conclusions persist under all additional waits in absolute norm. No renormalization after the wait is included.

## 1. A common time average under a squared amplitude

Here use finite cylinders and [ST227 (2)](tilt227.md) in the stationary limit. For a real row amplitude $h$ with $\|h\|_2\le1$, put
$$
 D_h=E[h^2\log_+ h^2],\qquad d_h=\langle h,(I-P)h\rangle ,
$$
where $P$ is the Markov conjugate on stationary rows $X_j$. Take an arbitrary face $p$ anywhere on the infinite cylinder and $w\ge1$ an integer. Then for all $x\ge1$,
$$
 E[h(X_0)^2\,1_{H_p>x}]
 \le C\left(e^{-x/4}+\frac{D_h+1}{xw}+w d_h\right).              \tag{3}
$$
Let $N$ count exceedances on the $w$ translates of $p$ by $0,\ldots,w-1$ time units. For any $k$ specified positions the joint probability is at most $\exp[(C_0-x/2)k]$ by ST227. Expanding the product of $1+(e^{x/4}-1)1_{H>x}$ gives $\log E e^{xN/4}\le w e^{C_0-x/4}$. Relative entropy of the density $h^2/a$, $a=E h^2>0$, gives
$$
 E[h^2 N]/w\le (4/x)\left(a e^{C_0-x/4}+(D_h-a\log a)/w\right).
$$
The zero case is immediate. By stationarity the left side of (3) is unchanged if **both** the face and the amplitude are shifted by $i$. Use $h(X_i)^2\le 2h(X_0)^2+2(h(X_i)-h(X_0))^2$ and $E(h(X_i)-h(X_0))^2\le 2i d_h$ by the spectral theorem. Average over $i$. The $w$ tests share one density and pay its entropy once. They are dependent. For complex $h$ apply this to $|h|$, whose Dirichlet cost is no larger.

A consequence for the actual slowest direction is available even for full rows. Take a normalized simultaneous eigenvector of the spatial translations and $P$ with eigenvalue at least $1-1/m$. Such a choice is possible in every eigenspace near one at finite side. Its squared modulus is spatially invariant and $\|h\|_\infty\le 2\exp(C\beta s^3)$ by the one-step bound below. Average over all $s^3$ spatial translates as well. The same proof uses $s^3w$ distinct faces, with no extra motion error. Thus
$$
        E[|h(X_0)|^2\,1_{H_p>x}]
       \le C(e^{-x/4}+\beta/(xw)+w/m)                              \tag{4}
$$
uniformly even for faces at arbitrary future or past times. This is a marginal in the ordinary path law tilted at row zero. It need not bound a selected worst position.

## 2. Excluding large loops before truncating the input

Suppose a gauge-invariant future word $F$ of raw norm at most one reads $n$ links and vanishes unless some face from a specified list of size $J$ exceeds $x$. Let $\psi=E[F\mid X_0]$ and $h=P^{2t}\psi$. The Markov construction gives
$$
 \|R^t[F]\|^2=E[\overline F h(X_0)],\qquad
 d_h\le C/t,\qquad D_h\le C n\beta .
$$
For the first equality condition the reflected halves on the reflection row and use reversibility. The second follows by maximizing $(1-r)r^{4t}$ on $[0,1]$. For the third, $P\psi$ is prediction of $F$ from the preceding row. In a slab strictly containing the observations the two Perron factors are on the exterior. Retaining the temporal links with their original conditional law gives exactly the Wilson face factors inside. Given the full exterior of the $n$ links the conditional density relative to Haar lies between $e^{-12\beta n}$ and $e^{12\beta n}$ since at most $6n$ faces touch them. The same holds for their marginal. Conditional Cauchy therefore bounds the prediction by $e^{12\beta n}$ even before averaging down to the preceding row. This applies to a full row eigenfunction after one step, divided by its eigenvalue. Cauchy and (3) give
$$
 \|R^t[F]\|^4
     \le CJ\left(e^{-x/4}+\frac{1+n\beta}{x w}+\frac wt\right).    \tag{5}
$$
For any fixed parameters this passes to the spatial limit. Local reflected products converge first on continuous readings, then for all raw square-integrable local readings by the same finite-set density bounds and approximation in product Haar. Finite-set norms converge as well, allowing rescaling to unit norm before the limit.

Choose a spanning forest of the observed graph and put its links to identity by rooted gauge changes. Call the remaining $r\le n$ group variables $z$. Their values are based loop products, determined up to common conjugation in each component. If $r=0$ the reading is constant. Every fundamental loop has a filling by at most $C_1n^2$ faces counting repetitions, within the future. Compare each step with the coordinate paths from its root as in SM241 §2. These comparisons stay in the coordinate hull of the component. By bi-invariance the loop chord is at most the sum of the face chords, also for noncommuting factors. Take
$$
 x=\sqrt\beta,\quad w=\lfloor\sqrt t\rfloor,\quad
 B=C_1n^2\sqrt{2x/\beta},\quad
 G=\{\max_i |1-z_i|\le B\}.
$$
Then $f1_{G^c}$ satisfies (5) with $J\le C_1n^3$, hence its reflected norm is at most $C e^{-c\sqrt\beta}$. This uses the good set of the observable loops. A cutoff on the filling itself could enlarge the support.

## 3. Product approximation in the reflected norm

Let $F=f1_G$. The actual density of $z$ relative to product Haar has the lower bound
$$
                  p(z)\ge \tfrac12 e^{-C n^5 x}
                   \quad\text{on }G .                             \tag{6}
$$
To see this, keep every link except the $r$ nonforest links fixed. For these fixed data $z$ is a product of left and right Haar changes on the free links. Under the ordinary law, with probability at least $1/2$ for large $\beta$, every filling face and every face incident to a free link has action at most $x$, by ST227 and the union bound. On any exterior admitting such a completion, move from it to any $z\in G$. Each free link changes by at most $2B$. Each affected face then has action at most $\beta(\sqrt{2x/\beta}+8B)^2/2\le C n^4x$. There are at most $6n$ such faces. The conditional normalizer with only those faces in the density is at most one. Integrate over those exteriors. This proves (6).

Partition each copy of SU(2) by a maximal $\eta$-separated net and nearest-center cells, $\eta=e^{-\sqrt\beta}$. Each cell has diameter at most $2\eta$ and Haar mass at least $c\eta^3$ by the inscribed ball. Let $F_0$ be the conditional **Haar** average of $F$ on the product cells. It has at most $(C\eta^{-3})^r$ coefficients and by (6) and Cauchy every coefficient has modulus at most
$$
                 \sqrt2 e^{C n^5x}(C\eta^{-3})^{r/2}.
$$
Averaging avoids any assumed regularity of $F$.

On each cell the conditional density given all links except these free links has log oscillation at most $C\beta n\eta$ by the chord bound on the trace. Subtract its infimum on the cell when integrating $F-F_0$, whose Haar integral there vanishes. Also the conditional integral of $|F_0|$ is at most $e^{C\beta n\eta}$ times that of $|F|$ by the same comparison. Thus, for that exterior $\mathcal E$,
$$
        |E[F-F_0\mid\mathcal E]|
                  \le C\beta n\eta\, E[|F|\mid\mathcal E].
$$
This is still true on a cell crossing $\partial G$ since the zero extension was averaged. To enforce invariance average $F_0$ over the independent residual root conjugations. Equivalently repeat the cell argument on conjugated partitions and average, since $F$ itself is invariant. Denote this invariant approximation by $F_1$. Averaging down to the preceding row and using contraction gives an error in reflected norm after any positive integer wait of at most $C\beta n\eta$. This argument can first be made on the finite cylinders and passed to the limit as for (5). Each term of $F_1$ apart from its coefficient is a product of at most $n$ invariant marks bounded by one, one per connected component, each supported in a four-cube of radius at most $2n$. This step uses a common conjugation for all loops of one component.

On each translation-ergodic component, [SP203 §§1,3](sparse203.md) bounds the reflected norm of each such product after subtracting its component mean by
$$
 C n^C \exp[-c\log(t/(2n))/n].
$$
In detail, the logarithmic interval between scales $2n$ and $t$ is split at at most $4(n-1)$ positive coordinate gaps. The longest piece gives a separation ratio at least $(t/(2n))^{1/(4n+1)}$. The time split and the three diagonal splits in SP203 retain exponent $1/128$ on the inverse ratio, with polynomial size losses. This estimate uses those reflection inputs uniformly on the components. Integrated squared component-centered norms give the squared nonstatic norm, by subtraction of the joint invariant projection of MT200. For the whole expansion the log cost is at most $C n^5\sqrt\beta+C n\sqrt\beta$. At $n\le\beta^{1/20}$ this is $O(\beta^{3/4})$ against a saving at least $c\beta^{19/20}$. Together with (5) this proves (1). In particular no static estimate is multiplied by the large coefficient count.

## 4. Falsification and decision

If $f$ is a centered standardized rare event its raw second norm is one, irrespective of its probability. The usual total-variation error divided by this probability is unnecessary in (1). The result also excludes nonzero matching of these centered families in the buffered space of [SH229](shell229.md) in the range of (2) where the static bound vanishes. It gives no bound on a different vector obtained by dividing by a vanishing buffered norm.

For independent copies the row normalization is the product of the actual Perron divisors. The proof of (3) allows any common squared amplitude with its own entropy and motion cost on the product. A mark on each independent copy costs another factor $e^{C_0-x/2}$ in the joint exceedance bound. Copying an observed face twice gives only the one-face bound. Conditioning the output law on an event of probability $p$ can cost $1/p$ on a nonnegative read. For estimating $E[h^2 N/w]$ from independent exact trajectories with $|h|\le A$, the second moment is at most $A^2 E[h^2 N/w]$. A relative tolerance $\epsilon$ at failure probability $\zeta$ therefore needs at most $\lceil A^2/(\epsilon^2\zeta b)\rceil$ independent trajectories if the mean is at least $b>0$ and $h$ is available. The exponential bound on $A$ in §2 is not an efficient sampler.

A product of unobserved fair signs with time-step eigenvalues $e^{-1/(mi)}$, $1\le i\le L$, leaves every observed estimate unchanged. The worst squared ratio over $m$ steps is at least $e^{-2/L}$ after every wait. Taking all physical rates equal to one instead gives a gapped auxiliary factor. A frozen sign adds a zero sector. These controls change the model. They show why a uniform estimate on the observed subspaces cannot replace the full physical contraction. The massless Bose comparison still fails [GA30.5](activation30.md#limits-and-discrimination) by its order $(L/\log L)^3$ lower on log heat.

**Decision.** The normalization loss for sparse future readings is removed on the stated inputs. Stop testing individual sparse sets as candidate nontrivial fields. The next useful test concerns the **simultaneous span** over placements. Bound its positive-time Gram form relative to its true raw Gram, or produce a normalized extensive sum with nonzero separated limit. The single-support estimate does not pass through a badly conditioned sum. For the full edge retain [PB241](pin241.md). A lower on the entire complement, uniqueness in the unselected match, a nontrivial interacting construction and the general group problem remain open.

## 5. Source distinctions

At main de138ed5e845d9bce916d6c91d4e20b413fc55f6 file and open PR searches for Wilson rare normalized sparse, Wilson Gaussian cut Poincare and Wilson vacuum dispersed returned no match. A literature search on reflection positivity and Wilson rare observables found no matching bound in the returned summaries. Compared ST227, SP203, MT200, AP233 and SM241. Both round 59 arguments and checks remain present.

Reused [the OpenAI record](reading-openai.md) and read the [original build texts](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints). Euclidean intro.tex 54–127 separates a copied index from independent wires and tests direct sums. Arithmetic main.tex 2052–2140 uses repeated probes on one placement, including a common test for a finite list. Adelic main.tex 382–469 charges expected local losses against one height over compatible places. Simultaneous main.tex 920–1011 uses two computations before halving the off-diagonal coefficient. Dedekind main.tex 6043–6150 selects a minimizing clause after lowering and a maximizing facet before, then retains one characteristic-zero sector. Here (3) tests many placements under one entropy cost with an explicit displacement error. In §3 one must subtract the invariant part before paying the direct sum cost. No arithmetic height or divisibility hypothesis is available.

Separately [Levent Alpöge's outline](https://alpo.ge/remark.pdf) pp. 1, 3–4, items 8–10, 12, 14–16, describes multiplicity in iterated theta lifts, norm and level payments, and averaging using one Bessel period. The multiplicity in (3) is paid with the actual joint tail on distinct faces. For the distinct December Alpöge–Anonymous–Claude release see [the saved reading](reading-alpoge.md), [archive index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), read excerpts from lines 25–126 where present. M71675 requires separate arithmetic and metric controls, M56340 uses conditional inputs for a square-scale comparison, M62381 absorbs rounding and logarithms with exponent slack, M98999 splits a nonnegative tail and M13249 joins conditional steps. Here both cell error and coefficient cost must be controlled, and the tail is split under the squared amplitude. No archive comparison, Lean replay or number-theoretic conclusion is used. [Diagnostics](rare242.py) exercise the entropy, cell and late-wait steps. Same-family working arguments only.
