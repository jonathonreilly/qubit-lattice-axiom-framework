# FL215. An exact sparse record at one physical time

26 December 2026 UTC. Working argument on the stationary pure isotropic four-dimensional Wilson SU(2) cylinder. [SW214](sewn214.md) compared a redraw given just the thin walls to the true heat. At fixed time its error can grow with the spatial volume. Here a random extra reading gives an exact factorization at every volume. The price is a test on **all** events of this enlarged record, even those of arbitrarily small probability. Its uniform lower bound remains open.

## 1. Split the private bridges

Use probability Haar, plaquette cost $\beta(1-\operatorname{Tr} U_p/2)$, both spatial half weights and all temporal integrations. Use the actual Perron transform $P$ with row law $\mu$. Fix $r\ge2$, $s\ge4(r+1)$ divisible by $r+1$, $\beta\ge2$, and $h$ a positive multiple of eight with
$$
 h\ge C\beta^2,\qquad h\exp(-Cr^6)\ge C .
$$
As in SW214 §1 choose a spatial grid translate $g$ independently, with any law. For each closed cube of mesh $r+1$ the private spatial edges have at least one strictly interior endpoint and the private temporal edges are based at strictly interior vertices. Record $g$ and all other edges $W$ on $[0,h]$, including spatial walls at both ends and temporal links with both endpoints inside. Take the centered strip of $n=h/4$ steps, symmetric under time reversal. A cell is good if its strip has some private completion, with both private end rows free, of action $\le A_0 n r^3$ including wall faces, with $A_0$ sufficiently large as in SW214 §2. The decision is wall measurable by compact minimization.

Write $X=X_0$, $Y=X_h$. At fixed $g,W$ their stationary joint density against private end Haar has the form
$$
        c(W,g)\,a(X)b(Y)\prod_i H_i(u_i,v_i).
$$
Here $u_i,v_i$ are the private spatial ends of cell $i$. Each $H_i$ is the whole interval's positive private path integral at these ends, assigning faces meeting private links to their unique cell. All purely wall factors are constant. Each Perron vector is on one side only. It may couple many cells there. No factorization of these vectors is needed.

Use the good-cell estimate of [SW214 §2](sewn214.md) as a working input. For all private end choices in that cell,
$$
 e^{-\varepsilon}\le
 \frac{H(u,v)H(u',v')}{H(u,v')H(u',v)}
 \le e^{\varepsilon},\qquad
 \varepsilon=C\exp[-ch\exp(-Cr^6)] .                              \tag{1}
$$
That argument uses [SV208b (4),(5)](survivor208b.md) with private strip pins and $n\ge\beta$. Its two terminal assignments compare the full bridge, so the end choices in (1) need no likelihood lower bound. Spatial half factors, if removed from $H$, cancel.

For good cells let $H_L,H_R$ be the two Haar marginals of $H$, $H_0$ its Haar integral, and set
$$
 R(u,v)=e^{-\varepsilon}H_L(u)H_R(v)/H_0.
$$
Integration of the two product inequalities in (1) over $u',v'$ gives $e^{-2\varepsilon}H\le R\le H$. On bad cells put $R=0$. Conditional on $g,W,X,Y$, independently flag cell $i$ with probability $1-R_i/H_i$ evaluated at its ends. On each flagged cell choose a fair independent side and record the side and that private endpoint. Let $Z$ include $g,W$, the flagged indices and these extra data. The auxiliary uniforms used to choose the flags are **not** retained.

Then
$$
                         X\perp Y\mid Z .                         \tag{2}
$$
Indeed at a specified flag pattern and choices of sides the joint density acquires a constant for the sides and the product of the flag and nonflag probabilities. The private kernels become $R_i$ on unflagged cells and $H_i-R_i$ on flagged ones. The former separate. After fixing each displayed endpoint the latter depend on at most one free end. Thus the density on the remaining variables factors into a left and a right function. This proves (2) by disintegration, almost everywhere, also when a residual vanishes on some pairs. Flag indices alone need not suffice. The claim uses the open law. Closing an extra path from $Y$ to $X$ could couple the ends.

For any $k$ prescribed distinct cell and interval pairs in nonoverlapping blocks (shared end rows allowed), conditional on the chosen grids,
$$
      \Pr(\text{all flagged})\le
        \big(2\varepsilon+e^{-cnr^3}\big)^k .                         \tag{3}
$$
Use fresh independent coins in each block. For any $j$ specified failures of goodness, the union of their strips' faces has $O(jnr^3)$ elements and action $\ge c A_0 jnr^3$ by bounded multiplicity. Different strips are disjoint. Apply [TM138 (1)](tails138.md) at $1/4$ and Markov to get $e^{-cnr^3j}$, increasing $A_0$ if needed. This holds on an ordinary periodic circle containing the blocks and in its stationary time limit at fixed side. Given the true paths, the flag probability is bounded by $2\varepsilon+1_{\rm bad}$ per cell. Expand the product to obtain (3). This is a joint inclusion bound, without any assertion of independence under the marginal law or conditioning on a selected rare event.

There are $(s/(r+1))^3$ cells and at most $3(r+1)r^2$ extra spatial links per flag. Thus the expected extra number of links divided by the number in one spatial row is $O(2\varepsilon+e^{-cnr^3})$. The walls themselves read an $O(1/r)$ fraction of the block. Sampling the flags still uses the private ends and integrated bridges. These are sizes of the retained data, with no claim of cheap sampling.

## 2. The oriented chain

Repeat the construction on consecutive $h$-blocks with independent grid choices of the same law. Write $\nu$ for the stationary record law. Define contractions
$$
 A f(x)=E[f(Z)\mid X=x],\qquad B v(z)=E[v(Y)\mid Z=z].
$$
They preserve constants and expectations. Use them also on the centered spaces. By (2) and the original row Markov property,
$$
        AB=P^h,\qquad Q=BA,\qquad Q^j=B P^{(j-1)h} A\quad(j\ge1),    \tag{4}
$$
where $Q$ is the stationary transition of the records. Indeed adjoining the start row to a record makes earlier observations irrelevant to its end row. By (2) the start row can then be dropped. Given the end row, the next block has the original forward law. This proves the Markov claim even with a spatial wall row shared at the join.

For $j\ge2$, $Q^j$ is trace class and $\operatorname{Tr}_c Q^j=\operatorname{Tr}_c P^{jh}$ by cyclicity in (4). The Wilson power is trace class by the bounded row kernel at fixed parameters and $h\ge2$. The trace is taken after removing one constant. Also $A Q^j B=P^{(j+1)h}$, giving
$$
 s_k(P_c^{(j+1)h})\le s_k((Q^j)_c)\le s_k(P_c^{(j-1)h})
$$
for every singular value (with $j\ge2$). A shared spatial reading can spoil a one-step singular-norm test on the oriented records.

## 3. One adjacent pair with orientation and gauge removed

Reverse the time order, invert temporal links and exchange the sides of the flagged readings. This gives a measure-preserving involution $J$ acting by pullback on record functions. The centered strip, Haar marginal construction of $R$ and fair side choices ensure reversal symmetry, hence $B=J A^*$. The construction also commutes with local vertex gauge transformations. Indeed the action is invariant, the private completions transform bijectively, and all integrations over private variables use Haar. This includes transformations at boundary vertices acting also on the recorded edges.

Use only functions of $Z$ invariant under both reversal and the entire block gauge group. Equivalently use the orbit $D$ of $Z$ under the two actions. Gauge averaging commutes with $J$ because reversal permutes the vertices. These compact group averages realize the invariant subspaces. Let $A_+$ be the restriction of $A$ to centered functions of $D$. Its outputs are gauge-invariant row functions. For a centered gauge-invariant row function $v$, $A^*v$ is already gauge invariant on the record, so
$$
 A_+ A_+^* v= A(I+J)A^*v/2=(AA^*+P^h)v/2 .
$$
Here $AA^*\ge P^h$ by $A(I-J)A^*\ge0$. Put $r_h=\|P_c^h\|$ on the full centered row space. Temporal gauge integration annihilates the noninvariant complement, so its restriction to invariant rows has the same norm. It follows that
$$
       r_h\le \|A_+^* A_+\|\le (1+r_h)/2 .                         \tag{5}
$$

Given the common row of adjacent blocks, the two orbits are independent with identical conditional law by reversal. Thus $A_+^* A_+$ is the positive centered pair operator for $(D_0,D_1)$. No Markov property of the orbit sequence is required. Define
$$
 \Phi=\inf_{0<p_C\le 1/2}
     \frac{\Pr(D_0\in C,D_1\notin C)}{p_C},
 \qquad p_C=\Pr(D_0\in C).
$$
The numerator is $E[u_C(X)(1-u_C(X))]$ where $u_C(x)=\Pr(D\in C\mid X=x)$. For all finite sizes above,
$$
             \boxed{\quad \Phi^2/2\le 1-r_h\le 4\Phi.\quad}          \tag{6}
$$

Here are details for general state spaces. For a real square-integrable $f$ write $\mathcal E(f)=E[(f(D_0)-f(D_1))^2]/2$. By (5) its infimum over variance-one functions, $\lambda$, lies in $[(1-r_h)/2,1-r_h]$. Testing indicators gives $\lambda\le2\Phi$. For $g\ge0$ supported on a set of mass at most half, integrate the cuts $\{g^2>t\}$ and apply Cauchy to get
$$
 2\Phi E g^2 \le E|g(D_0)^2-g(D_1)^2|
      \le \sqrt{8\mathcal E(g) E g^2}.
$$
Both cross-cut flows are equal by stationarity. The positive and negative parts of $f$ minus a median each meet this support condition. Their energies sum to at most $\mathcal E(f)$ and their squared norms sum to at least $\operatorname{Var}f$. This gives $\lambda\ge\Phi^2/2$, proving (6).

## 4. A test using just sampled paths and independent masks

The same bounds (5)–(6) hold for a simpler observable. Choose any $\delta\in[\min(1,2\varepsilon),1]$. Independently of the path, draw iid Bernoulli candidates with parameter $\delta$ on the cells. Keep $g,W$, the candidate indices, and the indices of all cells where the **actual** full strip action exceeds $A_0nr^3$. On the union of these two lists retain both private spatial ends of the block. Take the gauge and reversal orbit of this enlarged record. The probability that $k$ specified pairs are in their respective unions is bounded by $(\delta+e^{-cnr^3})^k$, by the same face-union proof as (3). The real action test requires looking at the sampled strip, but no conditional bridge integration or witness search.

To prove the lower in (5), the oriented enlarged record can be randomly reduced to $Z$. Every bad cell is on the high-action list and is always flagged. On good cells use only candidates, flagging independently there with probability $(1-R_i/H_i)/\delta$. Then choose fresh fair sides on flagged cells. The reduction is well defined since the candidate endpoints are available. The decision of goodness and the kernel integrals needed for this **proof** are functions of the walls and displayed arguments. Conditional on the path this gives exactly the old flag law. The extra action readings of good cells play no role. The reduction respects both gauge and reversal. Averaging a test of $D$ under this reduction gives a test of the enlarged orbit with no larger norm and the same conditional mean given $X$. Thus the operator norm of $A_+$ cannot decrease.

For the upper in (5), on any such orbit the conditional expectation of $v(X)$ equals the conditional expectation of $(v(X)+v(Y))/2$ by reversal. For centered $v$ the latter has squared norm at most $(1+r_h)\|v\|^2/2$ by projection and the row correlation. Adjacent orbits are again conditionally iid given the join. This proves (6) for the simpler observation, without asserting (2) or (4) for it. The candidate list must stay distinguishable from the action list.

## 5. Physical test and adverse cases

Set $h\sim Tm$ for fixed $T>0$, rounding to multiples of eight. With $\beta\asymp\log m$ choose $r\asymp(c_0\log m)^{1/6}$ with $c_0$ sufficiently small so $Cr^6\le(\log m)/2$. The right side of (3) for one cell is $O(\exp(-c_T\sqrt m))$ uniformly in $s$. In §4 one can take $\delta=\exp(-m^{1/3})$ for all sufficiently large $m$, with the corresponding slower bound for reading a given cell. Take the spatial limit first along admissible sides, then refine. If the iterated lower limit of $\Phi$ is $\phi>0$, (6) and positivity give for each $t>0$
$$
 \limsup_{m\to\infty}\limsup_{s\to\infty}
       \|P_c^{\lceil tm\rceil}\|\le (1-\phi^2/2)^{t/T}.
$$
This covers every normalized state after arbitrary prior waits. Conversely strict contraction at time $T$ gives a positive lower limit by (6). The proof spends no volume-dependent error. It does not certify the required lower limit. The log heat criterion of [GA30](activation30.md) is a separate weaker test, with its own matching and vacuum requirements.

* Take iid rows and record both ends. The oriented chain of pairs copies one end exactly at the join, hence has centered norm one for nondegenerate rows. Here $r_h=0$, and unordered pairs have centered pair norm $1/2$ by (5) with $AA^*=I$. For a product of stationary two-state refresh chains of single-step ratio $e^{-a/m}$, $a>0$, the full centered $r_h=e^{-ah/m}$ independently of the number of coordinates. The adjacent cut test stays positive even as the fixed-time heat grows.
* Add a two-state refresh factor of single-step ratio $e^{-1/(m L^2)}$, $L=s/m$, with either state arbitrarily rare but of positive mass. Display both ends of this factor so (2) holds. Equation (6) forces $\Phi\to0$ as $L\to\infty$. Erasing it invalidates (2). The soft Bose cube in GA30 defeats even the log heat test by (4) for a chain with that trace and an exact separating record. These controls are outside Wilson theory.

**Next decision.** Bound the probability that the same event changes between adjacent independent grid choices, relative to its mass, on these gauge and reversal orbits. A bound for events above a fixed mass or without the extra readings is insufficient here. Reverse a proposed comparison if it also passes a persistent rare sign. No absolute upper, matching, vacuum simplicity or continuum gap is established.

**Comparison.** Sourav Chatterjee, [Spectral gap of nonreversible Markov chains](https://arxiv.org/pdf/2310.10876), v3, Theorems 1.5–1.6 pp. 5–6 and proofs §§3.4–3.5 pp. 18–20, considers a stationary finite-state chain, the singular gap of $I-Q$ and, for the path bound, directed paths on positive-flow edges. We use the symmetrization of stationary flows from §3.4, with exact equality on a cut here. The pair comparison (5) is specific to the two conditional maps. We proved the needed cut bound directly. Main-branch searches for “randomized separator”, “Nummelin”, “rank one bridge” and “disagreement percolation” returned no matches. The open-PR search for “Wilson wall transfer” yielded no such result in the returned material. [Finite diagnostic](flags215.py) tests the splitting, orientation and cut claims. Independent review remains open.
