# AC55. Separated products fit in one strip. A connected product can hide the whole light spectrum

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-axcrit55. Same-family working argument. No independent check. Input [68d80243](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/68d8024363fa2fbcffff56325a72e8c7a716a4b7), [handoff](sources54.md).

## 1. A bound on the normalized Wilson transfer

Use [MA54](match54.md), pure isotropic four-dimensional Wilson SU(2), probability Haar and half trace, volume first. At mesh $a>0$ work on the reflected space of that law, $R1=1$, with [MA53 (2)](match53.md) for time and first space in both orders. At $a=0$ use the common translation-continuous local system of MA54 §5, with the componentwise cone. No stationary cube, uniqueness, gap or convergence rate is assumed.

Take a fixed open strip $I$ of width $D$ in $x_1$, unlimited in time and the transverse directions. Take a product $F=F_1\cdots F_m$ of bounded local future readings of modulus at most one. Assume:

* All endpoints have a strictly positive time buffer. The $x_1$ intervals of the groups are ordered with strictly positive gaps. Each interval has length strictly less than $D$.
* Use fixed physical boxes, margins and $m$, uniformly as the mesh tends to zero. Each $F_i$ can itself be an arbitrary product inside its box.

There is a bounded family of independent translations in time and first space forming words $G$ from these factors, all strictly buffered and inside $I$, such that for every linear contraction $T$ out of the reflected space,
$$
 \boxed{\qquad
 \|T[F]\|\le C\left((\sup_G\|T[G]\|)^\gamma + e^{-c/a}\right).
 \qquad}                                                            \tag{1}
$$
The error is zero at $a=0$. The constants $C,c,\gamma>0$ depend only on the fixed geometry. At cutoff take only mesh translations and all sufficiently small $a$. One can use compact translation boxes in the continuum. In particular $T$ may include an arbitrarily long wait, a joint band projection and a square root of the loss. No lower bound on the overlap is used. A bound on **absolute** norms as in (1) does not survive arbitrary division by a small loss.

In the continuum the closed span $\mathcal S_I$ of all strictly buffered words strictly inside this one strip contains every such separated product. Use $T$ equal to the projection on its orthogonal complement. The space reduces the forward semigroup and all spatial translations. Indeed forward shifts preserve it, so their self-adjointness gives reduction. The single-group case pulls arbitrary spatial translates back inside, in either sign. Thus an exact band exclusion on this strip works on **all** separated products. Even a gain in [AW54 (4)](angular54.md) for all finite linear combinations in this one strip extends by continuity to their closed span, including arbitrary sums of separated products and arbitrary waits. This concerns future words. It gives no transfer from the time-zero inequality [SL54 (2)](slice54.md).

## 2. Interpolation from a mesh

Here and below a function on an axis at cutoff need agree with its analytic extension only at the mesh points. For a holomorphic function bounded by one on $|\Im z|<w$, suppose its modulus is at most $\epsilon\le1$ on mesh points of an interval of fixed length $h<w/100$. Use $k\ge2$ nodes near the equally spaced cell midpoints, with $k\le h/(8a)$. They belong to the interval and have spacing at least $h/(2k)$. For a real target in this or an adjacent interval of the same length the Lagrange evaluation weights have sum of moduli at most
$$
 \frac{(8k)^{k-1}}{(k-1)!}.
$$
Indeed distances are at most $2h$ and the denominator at node $j$ costs at least $(h/(2k))^{k-1}j!(k-1-j)!$, numbering from zero. The evaluation weights plus the target coefficient cost at most $A^k$ with $A=64$. On the circle of radius $w/2$ about the interval midpoint the Cauchy interpolation remainder is at most $2(6h/w)^k$. To see this integrate the Cauchy kernel times the ratio of the nodal polynomial at the target to its value on the circle and sum the residues.

Consequently the new bound is $A^k\epsilon+2(6h/w)^k$. Taking $k$ near the smaller of $\log(1/\epsilon)/(2\log A)$ and $h/(8a)$ gives $C(\epsilon^\alpha+e^{-c/a})$ for some $\alpha,c>0$. Use the trivial bound for small $k$, and an unlimited cap at $a=0$, taking limits for zero error. Any fixed finite chain works by composition, with deteriorating positive exponents. This propagates a bound from a fixed interval to any fixed compact real segment. The argument also applies to a recurrence with remainder $C e^{-c_1 k}+C e^{-c_2/a}$ and any fixed positive cap constant in $k\le\kappa/a$.

The holomorphic widths needed here follow from the actual normalized transfers. In physical units a principal tangential momentum satisfies $|p|\le4E$ on the positive-transfer part, since
$2\operatorname{arsinh}|\sin(ap/2)|\ge2\operatorname{arsinh}(1)a|p|/\pi$
by concavity. Thus when two groups have a fixed axial gap $g>0$, their raw pairing as a function of a relative tangential translation extends to $|\Im z|<g/16$, bounded by one. Reflect the first group to form the bra, leaving at least $g/2$ of free normal separation after placing the two groups in their halves. Use the transfer for that separation and the principal momentum for the tangential shift. Zero transfer is killed. Integer rounding works for sufficiently small $a$. The continuum uses precisely the same estimate. These pairings involve arbitrary products on the two sides, without any bound on a multiplication operator in reflected norm.

## 3. Moving a group in time while time supports overlap

Let $A_0,B$ be the earlier and later groups in **space**, separated by a fixed first-coordinate gap $g>0$. Vary the time shift $z$ of the entire right group, writing $v(z)=[A_0 U_0(z)B]$. Keep all words in a compact translation range with time buffer $b>0$. To propagate smallness of $\|Tv(z)\|$, let
$$
 u=v(z_*)-\sum_j l_j v(z_j)
$$
be the vector interpolation residual of §2. One cannot infer a holomorphic insertion of $B$ in the time representation from the overlapping time supports.

Instead form $K(r)=\langle u,V(r)u\rangle$, where $V(r)$ translates along first space. For real mesh $r$ in a fixed sufficiently far positive interval, the moved copy of $B$ in the ket is to the right of **all** other marks, with gap at least $g$. Indeed the bra is reflected in time only. For each fixed bra term the pairing extends holomorphically in the ket variable $z$ to width $w=g/16$ by the crossed bound. Thus
$$
 |K(r)|\le 2 A^k(6h/w)^k
$$
there. On the other hand the common time buffer gives an extension in $r$ to width $b/16$, bounded by $A^{2k}$ by expanding both factors. Propagate $K/A^{2k}$ back to zero by §2. For some fixed $\alpha,c_0>0$,
$$
 \|u\|^2\le C A^{2k}\big((6h/w)^{\alpha k}+e^{-c_0/a}\big).
$$
The continuation in $r$ uses its **own** intervals independent of $h,k$. Choose $h$ sufficiently small that $A^2(6h/w)^\alpha<1$, then $\kappa\le h/8$ so small that $2\kappa\log A<c_0/2$. The residual now has the exponential bound in the last sentence of §2 for $k\le\kappa/a$. Since $\|Tu\|\le\|u\|$, the same propagation from an interval to a compact segment holds for $\|Tv(z)\|$.

When the groups are instead ordered in **time** with positive gap, move the entire later group along first space. The ket is already isolated from all other marks along time. The bound for $K(0)$ follows directly from the first interpolation estimate, without propagation in $r$. The empty first group is allowed using the time buffer.

To finish (1), first choose open boxes of time shifts placing the factors in strict time order $1,\ldots,m$ with positive gaps. Use independent increments delaying successive suffixes $i,\ldots,m$ by large positive amounts for $i=2,\ldots,m$. Choose open boxes of first-space shifts fitting all the factors strictly inside $I$. These too admit a product of small intervals in suffix increments, including $i=1$, by invertibility of successive differencing. Use closed subintervals of positive length. With times still separated, propagate the spatial increments one at a time to zero. With the original spatial gaps thus restored, propagate the time increments to zero. Each step uses only compact ranges, and the nonnegative time increments preserve the original buffer. There are finitely many steps. This proves (1).

## 4. The uncovered case is real

Here is a **non-Wilson** counterexample to extending that reasoning to connected chains using only the continuum symmetries, positivity, cone and bounded local generation. One law has a simple vacuum and zero positive edge, yet every fixed-width strip, with unrestricted time, sees a positive edge. For each specified $D$ there is even a gapped law with identical raw strip data. The local system consists only of the observations described below and their bounded cylinder algebra, with supports including all inputs needed for each observation.

Start with an observable independent massive free scalar of mass one, using bounded functions of smearings in small boxes. Add for $n\ge1$ an independent Gaussian free scalar $\phi_n$ of mass $1/n$ in four Euclidean dimensions. The latter are hidden. Put $v\in\{-1,1\}^4$ and for every $(n,v)$ take independent unit-intensity Poisson point processes on spacetime in layers $i=0,\ldots,n$, with independent fair signs $\sigma$ at the points. All processes are independent of the fields. Join $x$ in layer $i$ to $y$ in layer $i+1$ if
$$
       |y-x-v|_\infty<1/10
$$
and each is the only candidate of the other between these two layers. Use just this one local test. The graph is a disjoint union of paths with at most one point per layer on each path. In every coordinate a complete path spans at least $0.9n$.

Reveal locations, the sign product on each matched edge, the final-layer signs, and at each initial point $x$ only the marked sign
$$
       \sigma_x\,\operatorname{sgn}(\phi_n(f_x)),
$$
where $f_x$ is a translate of a nonzero nonnegative smooth radial bump of radius $1/20$. Use bounded tests of these data in small boxes. Edge observations include both search neighborhoods in their support. All generators may have uniformly bounded small diameter, by taking local boxes, and the common geometry may be scaled down. The independent copies for all $v$ are permuted under signed coordinate permutations. Translation continuity in raw $L^2$ follows first for local counts and marks by null boundary events and then by density. One can also use compact translation averages of these readings with shrinking radii to get generators with deterministic translation modulus. They recover the unsmoothed readings in raw norm with arbitrarily small support enlargement.

The underlying law is reflection positive about every coordinate and swap plane. The Poisson halves are independent and reflection-related, including permutation of the labels $v$. For strictly buffered words the reflected space embeds isometrically in the free-field completion by **averaging out** all Poisson data given the scalar fields. This follows by integrating the two halves separately. The embedding intertwines translations. For the Gaussian factors the normal covariance at tangential momentum $p$ is $e^{-|t|\omega}/(2\omega)$ with $\omega=\sqrt{|p|^2+m^2}$. Reflected Wick pairings give the positive one-particle measures and their symmetric powers, with summed energies and momenta, first on polynomials and then by density. Thus the cone and simplicity hold for the observed space too. The countable product uses the dense finite-factor algebra.

Inside any strip of width $D<0.9n$ no observed path can join an initial sign to a final one. Conditional on point locations and all scalar fields, flip the signs on the entire observed component of an initial point whenever its field sign is to be reversed. No other initial point and no observed final sign lies there. This probability-preserving bijection keeps all edge products and cancels the field-sign change. It works for every finite list of tests. Thus the averaged strip vectors see only the visible scalar and the finitely many $n\le D/0.9$. Their edge is bounded below by the smallest of these masses, including one. This gives a strict AW54 gain at every wait and for arbitrary superpositions **of such vectors**, by the massive cone. Changing all remaining masses to one gives a fully gapped law with the same raw data on each such strip separately, including arbitrary times. Correlations between arbitrary different strips are a different test.

For the full space choose tiny boxes centered at $x_0+i v$ for $0\le i\le n$, all strictly in the future, with exactly one point per box in its layer and no other candidates in the enlarged search regions. This event has positive probability by the Poisson law. Multiply its indicator, the initial mark, all edge products and the final sign. The resulting bounded word on the event is precisely the field sign. Its Poisson average integrates that sign over a nonzero positive measure of possible initial locations. The first Gaussian chaos of a centered normal sign is a positive multiple of the normal, by $\mathbb E|X|>0$. At $p=0$ the corresponding one-particle Laplace transform is strictly positive by the bump and positive location weights, hence stays nonzero nearby. Thus the support meets arbitrarily small neighborhoods of energy $1/n$ for every $n$. Tiny event probabilities do not affect this conclusion. The full edge is zero.

## 5. Source boundaries and next test

The [prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round55.md) was supplemented by default-branch searches for “Reeh Schlieder”, “Poisson sign” and “secret sharing”, plus open PR search for “Reeh Schlieder”, all empty. This gives no priority claim.

* Alexander Strohmaier and Edward Witten, [Theorem 5.1 and Remark 5.2, p. 28](https://arxiv.org/pdf/2302.02709#page=28), continue vanishing of matrix-element distributions by the analytic wavefront condition. No such point-field generation or analytic vector premise is assumed here.
* Shanlin Huang, Gengsheng Wang and Ming Wang, [§3.3, Lemma 3.11, (3.38)–(3.46), Corollary 3.13](https://arxiv.org/pdf/2411.11573#page=19), factor the zeros, control their number by Jensen and propagate smallness to study heat observability on very thin sets. Here intervals suffice. We rederive propagation by direct interpolation to keep the finite mesh error, applying it to the **squared residual** on a second axis.
* Alexander Holroyd, Robin Pemantle, Yuval Peres and Oded Schramm, [pp. 5–6](https://arxiv.org/pdf/0712.1867#page=5), match mutually closest pairs iteratively. Only a bounded local partial matching is wanted here. The path sign rule is the Benaloh–Rudich construction as presented by Ilan Komargodski, Moni Naor and Eylon Yogev, [§3, pp. 7–8](https://eccc.weizmann.ac.il/report/2016/023/revision/1/download#page=8). The component flip proves the required version directly.

**Next Wilson test.** For a fixed $D$, cut the first axis at regularly spaced planes with pitch below $D$. Try to approximate arbitrary matched words, after projection onto the open set $e^{-\ell E}\eta(\ell p_1)>1$ within [MW54 (3)](modulated54.md), by finite sums of products separately supported between the planes with small gaps. Send the gaps to zero **after** taking the matching limits for every fixed approximant. Exact exclusion on a single future strip would then suffice by (1). Both this approximation for connected gauge-invariant readings and that strip exclusion remain open. The time-zero gain has a different domain. No physical Wilson gap or simplicity follows.

[Finite diagnostic](axcrit55.py) · [output](AXCRIT55.txt). Tests of the interpolation and masking steps only.
